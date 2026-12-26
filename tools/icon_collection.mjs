// Read-only aggregator on disk. Existing servers retain sole ownership of the votes.
// [TESTED: 2026-12-26 · phone collection and isolated writers, testcases/reports/2026-12-26_komp050_collection.md]
import {createServer} from 'node:http';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {gzipSync} from 'node:zlib';
import {tailnetOwner} from './tailnet_owner.mjs';
const args=process.argv.slice(2);
const arg=(name,def)=>args.includes(name)?args[args.indexOf(name)+1]:def;
const port=Number(arg('--port',50984)),local='127.0.0.1:'+port;
const remote=args.includes('--tailnet')?tailnetOwner(50974):null;
const manifest=arg('--installed','.work/coord11/installed_icons.json');
const ports=arg('--sources','50976,50978,50981,50982,50983').split(',').map(Number);
if(ports.length<2||new Set(ports).size!==ports.length||ports.includes(port))throw Error('Invalid source ports');
const sources=await Promise.all(ports.map(async(p,id)=>{
 const url='http://127.0.0.1:'+p;
 const page=await (await fetch(url+'/',{signal:AbortSignal.timeout(15000)})).text();
 const catalog=page.match(/const catalog='([a-f0-9]{64})'/)?.[1];
 const items=JSON.parse(page.split('<script id="data" type="application/json">')[1].split('</script>')[0]);
 if(!catalog||!items.length)throw Error('Missing source '+id);
 return {url,catalog,items,api:id?'':'/all'}
}));
const base=sources[0],byNumber=new Map(),route=new Map(),bundles=new Map();
for(const source of sources){
 const localNumbers=new Set();
 for(const card of source.items){
  if(localNumbers.has(card.n)||!Number.isSafeInteger(card.n)||!card.path.startsWith('/art/'))throw Error('Invalid card');
  localNumbers.add(card.n);
  const prev=byNumber.get(card.n);
  if(prev&&prev.original!==card.key)throw Error('Moved source '+card.n);
  const history=prev?[...prev.history,prev.path]:card.history||[];
  for(const path of [card.path,...(card.history||[])])bundles.set(path,source);
  const names=[...new Set([...card.names,...(prev?.names||[])])];
  const item={...card,original:card.key,round:card.round||sources.indexOf(source)+6,source:card.source||source.catalog,collection:true,history,names,
   refs:[...new Set([...card.refs,...(prev?.refs||[])])],group:prev?.group||card.group};
  // Two rounds may intentionally use the same old asset for different appearances.
  if(!prev&&route.has(card.key))item.key='review/'+card.n+'/'+card.key;
  else item.key=prev?.key||card.key;
  byNumber.set(card.n,item);route.set(item.key,{item,source})
 }
}
const items=[...byNumber.values()].sort((a,b)=>a.n-b.n);
if(items.length!==route.size||items.some((item,n)=>item.n!==n+1))throw Error('Incomplete collection');
const catalog=createHash('sha256').update(sources.map(s=>s.catalog).join('/')).digest('hex');
const html=Buffer.from(readFileSync(new URL('icon_review.html',import.meta.url),'utf8')
 .replace('__CATALOG__',catalog).replace('__ITEMS__',()=>JSON.stringify(items).replaceAll('<','\\u003c')));
const compressed=gzipSync(html);
async function request(source,path,data){
 const options={signal:AbortSignal.timeout(10000),redirect:'error'};
 if(data)Object.assign(options,{method:'POST',headers:{origin:source.url,'content-type':'application/json'},body:JSON.stringify(data)});
 return fetch(source.url+path,options)
}
async function collect(){
 const states=new Map(await Promise.all(sources.map(async s=>{
  const res=await request(s,s.api+'/decisions');
  const v=await res.json();
  if(!res.ok||v.catalog!==s.catalog||v.total!==s.items.length)throw Error('Source changed');
  return [s,v.choices]
 })));
 const installed=JSON.parse(readFileSync(manifest,'utf8'));
 const choices={};
 for(const [key,{item,source}] of route){
  const vote=states.get(source)[item.original];
  if(!vote)continue;
  if(vote.n!==item.n||vote.sha!==item.sha||(vote.pick&&!item.picks?.some(p=>p.k===vote.pick)))throw Error('Wrong vote for '+item.n);
  choices[key]=vote
 }
 return {catalog,choices,total:items.length,installed}
}
const initial=await collect();
createServer(async(req,res)=>{
 const send=(status,body,type='application/json',headers={})=>{
  res.writeHead(status,{'Content-Type':type,'Cache-Control':'private, no-store','X-Content-Type-Options':'nosniff',...headers});
  res.end(Buffer.isBuffer(body)?body:JSON.stringify(body))
 };
 const here=req.headers.host===local&&!req.headers['x-forwarded-for'];
 if(!here&&!(remote&&req.headers.host===remote.host&&req.headers['tailscale-user-login']===remote.login))return send(403,{});
 const origin=here?'http://'+local:'https://'+remote.host;
 const relay=async(s,path,row)=>{
  const r=await request(s,path,row);
  return send(r.status,await r.json())
 };
 try{
  if(req.method==='GET'){
   if(req.url==='/'||req.url==='/icons.html'){
    const zip=/\bgzip\b/i.test(req.headers['accept-encoding']||'');
    return send(200,zip?compressed:html,'text/html; charset=utf-8',{Vary:'Accept-Encoding',...(zip?{'Content-Encoding':'gzip'}:{}),'Content-Security-Policy':"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"})
   }
   if(req.url==='/collection/decisions')return send(200,await collect());
   if(['/all/decisions','/decisions'].includes(req.url))return await relay(base,req.url);
   if(req.url==='/favicon.ico')return res.writeHead(204).end();
   const m=req.url.match(/^(\/art\/[a-f0-9]{64}\/\d+)(?:\/(\d+)\.webp)?$/);
   const s=m&&bundles.get(m[1]);
   if(!s)return send(404,{});
   const response=await request(s,s===base?req.url:m[1]);
   if(!response.ok)return send(response.status,{});
   let raw=Buffer.from(await response.arrayBuffer());
   if(m[2]&&s!==base){
    const {unique,slots}=JSON.parse(raw);
    const data=unique[slots[Number(m[2])]];
    if(!data)return send(404,{});
    raw=Buffer.from(data,'base64')
   }
   return send(200,raw,m[2]?'image/webp':'application/json',{'Cache-Control':'private, max-age=86400, immutable'})
  }
  if(req.method!=='POST'||!['/collection/decision','/all/decision','/decision'].includes(req.url)||req.headers.origin!==origin||req.headers['content-type']!=='application/json')return send(403,{});
  let size=0;const chunks=[];
  for await(const part of req){size+=part.length;if(size<=32768)chunks.push(part)}
  if(size>32768)return send(413,{});
  let row;
  try{row=JSON.parse(Buffer.concat(chunks).toString('utf8'))}catch{return send(400,{})}
  if(req.url!=='/collection/decision')return await relay(base,req.url,row);
  const target=route.get(row?.key);
  if(!target||row.catalog!==catalog||row.source!==target.item.source||row.sha!==target.item.sha)return send(410,{});
  const {item,source}=target;
  return await relay(source,source.api+'/decision',{...row,key:item.original,catalog:source.catalog})
 }catch(e){console.error('Collection request failed',e.message);send(503,{})}
}).listen(port,'127.0.0.1',()=>console.log(port,items.length,'cards',Object.keys(initial.choices).length,'answers',bundles.size,'bundles'));
