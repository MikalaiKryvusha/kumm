// Private comparison only. One server, no edit endpoint or directory listing.
// After the owner check, run the browser probe over the verified HTTPS URL.
import {createServer} from 'node:http';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';
import {gzipSync} from 'node:zlib';
import {tailnetOwner} from './tailnet_owner.mjs';

export const port=50976;
const bind='127.0.0.1';
export function serverFor(remote){
 const pages=new Map();
 for(const [route,file] of [['/','compare-lite.html'],['/pictures','compare.html']]){
  const raw=readFileSync(new URL('../.work/icon_review/'+file,import.meta.url));
  pages.set(route,{raw,gz:gzipSync(raw)})
 }
 return createServer((req,res)=>{
  res.setHeader('Cache-Control','private, no-store');
  res.setHeader('X-Content-Type-Options','nosniff');
  res.setHeader('Content-Security-Policy',"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; connect-src 'none'; frame-ancestors 'none'; form-action 'none'; base-uri 'none'");
  const local=req.headers.host===bind+':'+res.socket.localPort&&!req.headers['x-forwarded-for'];
  const owner=req.headers.host===remote.host&&req.headers['tailscale-user-login']===remote.login;
  if(!local&&!owner)return res.writeHead(403).end();
  if(req.method!=='GET')return res.writeHead(405).end();
  const page=pages.get(req.url);
  if(!page)return res.writeHead(404).end();
  const zip=/\bgzip\b/i.test(req.headers['accept-encoding']||'');
  const body=zip?page.gz:page.raw;
  res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Content-Length':body.length,
    Vary:'Accept-Encoding',...(zip?{'Content-Encoding':'gzip'}:{})});
  res.end(body)
 })
}

export function free(config){
 return !config.TCP?.[port]&&!Object.keys(config.Web||{}).some(s=>s.endsWith(':'+port))&&
  !Object.keys(config.AllowFunnel||{}).some(s=>s.endsWith(':'+port))
}

if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const ts=(...args)=>execFileSync('tailscale',args,{encoding:'utf8',windowsHide:true,timeout:15000});
 const remote=tailnetOwner(port);
 const server=serverFor(remote);
 server.listen(port,bind,()=>{
  try{
   if(!free(JSON.parse(ts('serve','status','--json'))))throw Error('Port already assigned, leave it unchanged');
   ts('serve','--bg','--https='+port,'http://'+bind+':'+port);
   console.log('Verify https://'+remote.host+'/ and /pictures')
  }catch(error){server.close();console.error(error.message);process.exitCode=1}
 })
}
