// Local review of Full inventory artwork. No game installation, dependencies or external listeners.
// node tools/icon_review.mjs [--port 50968] [--out path] [--no-open]
// [TESTED: 2026-12-25, Chrome, testcases/reports/2026-12-25_komp050_icon_review.md] See testcases/TC_komp050_icon_review.md.
import {createServer} from 'node:http';
import {gzipSync} from 'node:zlib';
import {readFileSync} from 'node:fs';
import {readRound,saveVote} from './icon_round.mjs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {spawn} from 'node:child_process';
import {tailnetOwner} from './tailnet_owner.mjs';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const args=process.argv.slice(2);
const arg=(name,fallback)=>args.includes(name)?args[args.indexOf(name)+1]:fallback;
const port=Number(arg('--port',50968));
const dir=resolve(root,'interviews/decisions');
const out=resolve(arg('--out',resolve(dir,'komp050_icon_review.json')));
if(args.includes('--html')&&!args.includes('--out'))throw Error('Use an independent decision file for an alternate page');
const doc=resolve(arg('--html',resolve(root,'reports/komp050_icon_review.html')));
const round=readRound(root,doc,out);
const {catalog,index,artwork,ids,saved,heading}=round;
const template=readFileSync(new URL('icon_review.html',import.meta.url),'utf8');
const page=Buffer.from(template.replace(/<title>.*?<\/title>|<h1>.*?<\/h1>|^const sets=.*$/gm,line=>{
 const pattern=line.startsWith('<title>')?/<title>.*?<\/title>/:line.startsWith('<h1>')?/<h1>.*?<\/h1>/:/^const sets=.*$/m;
 return heading.find(value=>pattern.test(value))||line
}).replace('__CATALOG__',catalog).replace('__ITEMS__',()=>JSON.stringify(index).replaceAll('<','\\u003c')));
const compressed=gzipSync(page);
// The per-round writer is shared with the six-round phone gallery.
const bind='127.0.0.1';
const url='http://'+bind+':'+port;
const remote=args.includes('--tailnet')?tailnetOwner(port):null;
function openPage(){
 if(!args.includes('--no-open'))spawn('rundll32.exe',['url.dll,FileProtocolHandler',url+'/'],{detached:true,windowsHide:true,stdio:'ignore'}).unref()
}
const server=createServer((req,res)=>{
 const send=(code,obj)=>{
  res.writeHead(code,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'});
  res.end(JSON.stringify(obj))
 };
 const local=req.headers.host===bind+':'+port&&!req.headers['x-forwarded-for'];
 const owner=remote&&req.headers.host===remote.host&&req.headers['tailscale-user-login']===remote.login;
 if(!local&&!owner)return send(403,{});
 const origin=local?url:'https://'+remote.host;
 if(req.method==='GET'){
  if(req.url==='/'||req.url==='/icons.html'){
   const gzip=/(^|,)\s*gzip\s*(,|$)/i.test(req.headers['accept-encoding']||'');
   const body=gzip?compressed:page;
   res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Content-Length':body.length,'Cache-Control':'no-cache',Vary:'Accept-Encoding',...(gzip?{'Content-Encoding':'gzip'}:{}),'Content-Security-Policy':"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"});
   return res.end(body)
  }
  const art=artwork.get(req.url);
  if(art){
   res.writeHead(200,{'Content-Type':'application/json','Content-Length':art.length,'Cache-Control':'private, max-age=86400, immutable','X-Content-Type-Options':'nosniff'});
   return res.end(art)
  }
  if(req.url.startsWith('/art/'))return send(410,{});
  if(req.url==='/decisions')return send(200,saved);
  if(req.url==='/favicon.ico'){res.writeHead(204);return res.end()}
  return send(404,{})
 }
 if(req.method!=='POST'||req.url!=='/decision'||req.headers.origin!==origin||req.headers['content-type']!=='application/json')return send(403,{});
 const chunks=[];let size=0;
 req.on('data',part=>{size+=part.length;if(size<=32768)chunks.push(part)});
 req.on('end',()=>{
  if(size>32768)return send(413,{});
  let row;
  try{row=JSON.parse(Buffer.concat(chunks).toString('utf8'))}catch{return send(400,{})}
  saveVote(round,row,send)
 })
});
server.on('error',async e=>{
 if(e.code==='EADDRINUSE'&&!args.includes('--out')&&!args.includes('--no-open')){
  const r=await fetch(url+'/decisions',{signal:AbortSignal.timeout(2000)}).catch(()=>null);
  if(r?.ok&&(await r.json()).catalog===catalog){openPage();return}
 }
 console.error(e.message);process.exitCode=1
});
server.listen(port,bind,()=>{console.log(url+'/',ids.size,'icons, saved at',out);openPage()});
