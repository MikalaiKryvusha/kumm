// Combined private gallery. Rounds 5 and 6 remain live on their original
// loopback ports. This process is the only writer for the earlier rounds.
// [TESTED: 2026-12-26 · gallery and mobile HTTPS, testcases/reports/2026-12-26_komp050_gallery.md]
import {createServer} from 'node:http';
import {createHash} from 'node:crypto';
import {gzipSync} from 'node:zlib';
import {readFileSync,existsSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {tailnetOwner} from './tailnet_owner.mjs';
import {readRound,saveVote} from './icon_round.mjs';

const root=fileURLToPath(new URL('../',import.meta.url));
const args=process.argv.slice(2);
const arg=(name,def)=>args.includes(name)?args[args.indexOf(name)+1]:def;
const port=Number(arg('--port',50976)),local='127.0.0.1:'+port;
const remote=args.includes('--tailnet')?tailnetOwner(Number(arg('--https-port',50974))):null;
const dir=resolve(root,arg('--decisions','interviews/decisions'));
const rounds=[],art=new Map(),latest=new Map();
for(let n=1;n<=6;n++){
 const name='KrinikOblivionIcons'+(n===1?'':'_'+n);
 const out=resolve(dir,name+'.json');
 if(!existsSync(out))throw Error('Missing review '+n);
 const round=readRound(root,resolve(root,'reports',name+'.html'),out);
 if(n>=5)round.url='http://127.0.0.1:'+Number(arg('--round'+n,50969+n));
 rounds.push(round);
 for(const item of round.index){
  const previous=latest.get(item.key);
  if(n>1&&previous?.n!==item.n)throw Error('Unmatched card '+item.n);
  const history=previous?[...previous.history,previous.path]:[];
  latest.set(item.key,{...item,source:round.catalog,round:n,history});
  art.set(item.path,round.artwork.get(item.path))
 }
}
const index=[...latest.values()].sort((a,b)=>a.n-b.n);
if(index.length!==1011||index.some((item,n)=>item.n!==n+1))throw Error('Incomplete collection');
const catalog=createHash('sha256').update(rounds.map(r=>r.catalog).join('/')).digest('hex');
const page=Buffer.from(readFileSync(new URL('icon_review.html',import.meta.url),'utf8')
 .replace('__CATALOG__',catalog).replace('__ITEMS__',()=>JSON.stringify(index).replaceAll('<','\\u003c')));
const compressed=gzipSync(page);

// Keep even a pre-switch tab on the original revision protocol. Never
// fall back to writing a file when the corresponding writer is offline.
async function relay(round,row){
 const options={signal:AbortSignal.timeout(4500)};
 if(row)Object.assign(options,{method:'POST',headers:{origin:round.url,'content-type':'application/json'},body:JSON.stringify(row)});
 const res=await fetch(round.url+(row?'/decision':'/decisions'),options);
 const body=await res.json();
 if(!row&&(!res.ok||body.catalog!==round.catalog))throw Error('Wrong source for live round');
 return [res.status,body]
}
async function combined(){
 const states=await Promise.all(rounds.map(async r=>r.url?(await relay(r))[1]:r.saved));
 const choices={};
 for(const i of index){
  const vote=states[i.round-1].choices[i.key];
  if(!vote)continue;
  if(vote.sha!==i.sha||vote.n!==i.n||vote.pick&&!i.picks?.some(p=>p.k===vote.pick))throw Error('Artwork mismatch '+i.n);
  choices[i.key]=vote
 }
 return {catalog,total:index.length,choices}
}
const initial=await combined();
const server=createServer(async(req,res)=>{
 const send=(code,obj)=>{
  res.writeHead(code,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'});
  res.end(JSON.stringify(obj))
 };
 const here=req.headers.host===local&&!req.headers['x-forwarded-for'];
 const owner=remote&&req.headers.host===remote.host&&req.headers['tailscale-user-login']===remote.login;
 if(!here&&!owner)return send(403,{});
 const origin=here?'http://'+local:'https://'+remote.host;
 try{
  if(req.method==='GET'){
   if(req.url==='/'||req.url==='/icons.html'){
    const gzip=/\bgzip\b/i.test(req.headers['accept-encoding']||'');
    res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store',Vary:'Accept-Encoding',...(gzip?{'Content-Encoding':'gzip'}:{}),'Content-Security-Policy':"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"});
    return res.end(gzip?compressed:page)
   }
   if(req.url==='/all/decisions')return send(200,await combined());
   if(req.url==='/decisions')return send(...await relay(rounds[4]));
   if(req.url==='/favicon.ico'){res.writeHead(204);return res.end()}
   // A scrolling tile needs only its chosen WebP. The detail view fetches
   // the whole comparison, and the archive only opens on request.
   const thumb=req.url.match(/^(\/art\/[a-f0-9]{64}\/\d+)\/(\d+)\.webp$/);
   let bytes=art.get(thumb?thumb[1]:req.url);
   if(!bytes)return send(req.url.startsWith('/art/')?410:404,{});
   if(thumb){
    const {unique,slots}=JSON.parse(bytes);
    const image=unique[slots[Number(thumb[2])]];
    if(!image)return send(404,{});
    bytes=Buffer.from(image,'base64')
   }
   res.writeHead(200,{'Content-Type':thumb?'image/webp':'application/json','Content-Length':bytes.length,'Cache-Control':'private, max-age=86400, immutable','X-Content-Type-Options':'nosniff'});
   return res.end(bytes)
  }
  if(req.method!=='POST'||!['/decision','/all/decision'].includes(req.url)||req.headers.origin!==origin||req.headers['content-type']!=='application/json')return send(403,{});
  const chunks=[];let size=0;
  for await(const part of req){size+=part.length;if(size<=32768)chunks.push(part)}
  if(size>32768)return send(413,{});
  let row;
  try{row=JSON.parse(Buffer.concat(chunks).toString('utf8'))}catch{return send(400,{})}
  if(req.url==='/decision')return send(...await relay(rounds[4],row));
  const item=latest.get(row?.key);
  if(!item||row.catalog!==catalog||row.source!==item.source||row.sha!==item.sha)return send(410,{});
  const round=rounds[item.round-1];
  row.catalog=item.source;
  if(round.url)return send(...await relay(round,row));
  return saveVote(round,row,send)
 }catch(error){console.error('Gallery request failed',error.message);send(503,{})}
});
server.listen(port,'127.0.0.1',()=>console.log(local,index.length,'cards',Object.keys(initial.choices).length,'decisions',art.size,'source cards'));
