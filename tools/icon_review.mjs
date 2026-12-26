// Local review of Full inventory artwork. No game installation, dependencies or external listeners.
// node tools/icon_review.mjs [--port 50968] [--out path] [--no-open]
// [TESTED: 2026-12-25, Chrome, testcases/reports/2026-12-25_komp050_icon_review.md] See testcases/TC_komp050_icon_review.md.
import {createServer} from 'node:http';
import {gzipSync} from 'node:zlib';
import {readFileSync,existsSync,mkdirSync,renameSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {execFileSync,spawn} from 'node:child_process';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const args=process.argv.slice(2);
const arg=(name,fallback)=>args.includes(name)?args[args.indexOf(name)+1]:fallback;
const port=Number(arg('--port',50968));
const dir=resolve(root,'interviews/decisions');
const out=resolve(arg('--out',resolve(dir,'komp050_icon_review.json')));
if(args.includes('--html')&&!args.includes('--out'))throw Error('Use an independent decision file for an alternate page');
const doc=resolve(arg('--html',resolve(root,'reports/komp050_icon_review.html')));
const snapshot=readFileSync(doc,'utf8');
const catalog=snapshot.match(/const catalog='([a-f0-9]{64})'/)?.[1];
if(!catalog)throw Error('Missing build ID');
const data='<script id="data" type="application/json">';
const pos=snapshot.indexOf(data)+data.length;
const inventory=JSON.parse(snapshot.slice(pos,snapshot.indexOf('</script>',pos)));
// Keep the self-contained file for offline use. One private, cacheable bundle per
// item keeps its comparisons together and sends identical shots only once.
const artwork=new Map();
const index=inventory.map(({image,old,arm,picks,...meta},n)=>{
 const path='/art/'+catalog+'/'+n;
 const shots=[image,old,arm,...(picks||[]).map(p=>p.image)];
 const unique=[...new Set(shots.filter(Boolean))];
 artwork.set(path,Buffer.from(JSON.stringify({unique,slots:shots.map(s=>unique.indexOf(s))})));
 return {...meta,path,old:!!old,arm:!!arm,picks:picks?.map(({image,...p})=>p)}
});
const template=readFileSync(new URL('icon_review.html',import.meta.url),'utf8');
const page=Buffer.from(template.replace(/<title>.*?<\/title>|<h1>.*?<\/h1>|^const sets=.*$/gm,line=>{
 const pattern=line.startsWith('<title>')?/<title>.*?<\/title>/:line.startsWith('<h1>')?/<h1>.*?<\/h1>/:/^const sets=.*$/m;
 return snapshot.match(pattern)?.[0]||line
}).replace('__CATALOG__',catalog).replace('__ITEMS__',()=>JSON.stringify(index).replaceAll('<','\\u003c')));
const compressed=gzipSync(page);
const ids=new Map(inventory.map(({key,sha,title,n})=>[key,{sha,title,n}]));
// A thing in doubt is shown in several shots, the letter of the one he takes is kept beside his choice.
const letters=new Map(inventory.map(({key,picks})=>[key,(picks||[]).map(p=>p.k)]));
if(!ids.size||ids.size!==inventory.length)throw Error('Missing or duplicated icon');
const saved=existsSync(out)?JSON.parse(readFileSync(out,'utf8')):{
 document:'KrinikOblivionIcons',catalog,by:'Николай',total:ids.size,choices:{}
};
if(saved.catalog!==catalog||!saved.choices||Object.keys(saved.choices).some(k=>ids.get(k)?.sha!==saved.choices[k].sha))
 throw Error('A different review already exists. Keep it and start the new review under another file name.');
mkdirSync(dirname(out),{recursive:true});
const bind='127.0.0.1';
const url='http://'+bind+':'+port;
// Optional owner review over Tailscale Serve. Only trust its identity on loopback.
// Read the device owner once, never log it or store it with the decisions.
function tailnetOwner(){
 // Tailscale numeric IDs can exceed Number.MAX_SAFE_INTEGER. Match the exact digits of the User map key.
 const status=JSON.parse(execFileSync('tailscale',['status','--json'],{encoding:'utf8',windowsHide:true}),
  (k,v,ctx)=>k==='UserID'&&typeof v==='number'?ctx.source:v);
 const login=status.User?.[status.Self.UserID]?.LoginName;
 const host=status.Self.DNSName?.replace(/\.$/,'');
 if(!login||!host||!status.Self.Online)throw Error('Missing Tailscale owner or host');
 return {login,host:host+':'+port}
}
const remote=args.includes('--tailnet')?tailnetOwner():null;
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
  if(row?.catalog&&row.catalog!==catalog)return send(410,{});        // a tab of an earlier page on this port, it must not retry for ever
  const item=ids.get(row?.key);
  if(!item||row.catalog!==catalog||row.sha!==item.sha||!['yes','no',''].includes(row.choice)||typeof row.comment!=='string'||row.comment.length>4000||!Number.isSafeInteger(row.revision))return send(400,{});
  const pick=row.pick||'';
  if(pick&&(row.choice!=='yes'||!letters.get(row.key).includes(pick)))return send(400,{});
  const old=saved.choices[row.key]||{revision:0,choice:'',comment:''};
  // A retry after a lost response must not apply the same change twice.
  if(old.choice===row.choice&&old.comment===row.comment&&(old.pick||'')===pick)return send(200,{revision:old.revision});
  if(row.revision!==old.revision)return send(409,{conflict:old});
  const at=new Date().toISOString();
  const next={...item,choice:row.choice,comment:row.comment,...(pick?{pick}:{}),revision:old.revision+1,at};
  const image={...saved,at,choices:{...saved.choices,[row.key]:next}};
  try{
   writeFileSync(out+'.tmp',JSON.stringify(image,null,1)+'\n',{encoding:'utf8',flush:true});
   renameSync(out+'.tmp',out);
   Object.assign(saved,image);send(200,{revision:next.revision})
  }catch(error){console.error('Cannot save',error.code);send(503,{})}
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
