// Case S. Replay the existing index on five isolated writers and prove the two
// old cup keys cannot change one another. Live sources are used for GET only.
const {createServer}=require('node:http');
const {spawn}=require('node:child_process');
const {once}=require('node:events');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const servers=[];
let child;
async function main(){
 const {saveVote}=await import('../../tools/icon_round.mjs');
 const ports=[],rounds=[];
 const base=fs.mkdtempSync('.work/coord11/qa_');
 for(const [n,p] of [50976,50978,50981,50982,50983].entries()){
  const url='http://127.0.0.1:'+p;
  const html=await (await fetch(url)).text();
  const saved=await (await fetch(url+(n?'':'/all')+'/decisions')).json();
  const items=JSON.parse(html.split('<script id="data" type="application/json">')[1].split('</script>')[0]);
  const round={saved,catalog:saved.catalog,out:base+'/'+n+'.json',
    ids:new Map(items.map(({key,sha,title,n})=>[key,{sha,title,n}])),
    letters:new Map(items.map(i=>[i.key,(i.picks||[]).map(p=>p.k)]))};
  rounds.push({round,items});
  const server=createServer(async(req,res)=>{
    const send=(code,v)=>res.writeHead(code).end(JSON.stringify(v));
    if(req.url==='/')return res.end(html);
    if(req.method==='GET')return send(200,saved);
    if(req.headers.origin!=='http://127.0.0.1:'+server.address().port)return send(403,{});
    let data='';for await(const part of req)data+=part;
    saveVote(round,JSON.parse(data),send);
  });
  server.listen(0,'127.0.0.1');await once(server,'listening');servers.push(server);ports.push(server.address().port)
 }
 child=spawn(process.execPath,['tools/icon_collection.mjs','--port','51484','--sources',ports.join(',')],{windowsHide:true});
 await Promise.race([once(child.stdout,'data'),once(child,'exit').then(()=>{throw Error('server failed')})]);
 const site='http://127.0.0.1:51484';
 const html=await (await fetch(site)).text();
 const data=JSON.parse(html.split('<script id="data" type="application/json">')[1].split('</script>')[0]);
 const snapshot=async()=>await (await fetch(site+'/collection/decisions')).json();
 const old=await snapshot(),a=data[522],b=data[1014];
 assert.equal(a.original,b.original);assert.notEqual(a.key,b.key);
 async function post(item,text,source=item.source){
  const vote=old.choices[item.key]||{revision:0,choice:'',pick:''};
  return fetch(site+'/collection/decision',{method:'POST',headers:{origin:site,'content-type':'application/json'},
   body:JSON.stringify({...vote,catalog:old.catalog,key:item.key,source,sha:item.sha,choice:'yes',comment:text})})
 }
 assert.equal((await post(b,'independent')).status,200);
 assert.equal((await post(b,'independent')).status,200);
 assert.equal((await post(b,'stale')).status,409);
 assert.equal((await post(b,'wrong source',a.source)).status,410);
 const after=await snapshot();assert.equal(after.choices[b.key].comment,'independent');
 assert.deepEqual(after.choices[a.key],old.choices[a.key]);
 assert.equal((await post(a,'base only')).status,200);
 assert.deepEqual((await snapshot()).choices[b.key],after.choices[b.key]);
 assert.equal((await post(data[1025],'new urn')).status,200);
 assert.equal(rounds[4].round.saved.choices[data[1025].original].comment,'new urn');
 assert.notEqual(rounds[3].round.saved.choices[data[1025].original].comment,'new urn');
 console.log('PASS separate cup records, ack replay, stale revision, wrong source, round 10 and superseded vote');
}
main().catch(e=>{console.error(e.message.slice(0,200));process.exitCode=1}).finally(()=>{if(child)child.kill();for(const s of servers)s.close()});
