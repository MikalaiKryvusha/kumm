// Compare a complete export and simulated differences without touching the actual review.
const {chromium}=require('D:/work/ai_sandbox/KUIPS/node_modules/playwright');
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'../..');
const saved=fs.readFileSync(path.join(root,'interviews/decisions/KrinikOblivionIcons_5.json'),'utf8');
const {catalog,choices,total}=JSON.parse(saved);
const doc={catalog,choices,items:total,exportedAt:new Date().toISOString()};
(async()=>{
 const {serverFor,free}=await import('../../tools/icon_compare_server.mjs');
 assert(free({TCP:{8443:{},50974:{},50975:{}}}));
 for(const config of [{TCP:{50976:{}}},{Web:{'test:50976':{}}},{AllowFunnel:{'test:50976':true}}])assert(!free(config));
 const remote={host:'test.invalid:50976',login:'owner@example.invalid'};
 const server=serverFor(remote);
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
 server.unref();
 const url='http://127.0.0.1:'+server.address().port;
 const proxy=(headers,method='GET')=>new Promise((resolve,reject)=>{
  const req=require('node:http').request(url,{headers,method},res=>{res.resume();resolve(res.statusCode)});
  req.on('error',reject);req.end()
 });
 assert.equal(await proxy({host:remote.host}),403);
 assert.equal(await proxy({host:remote.host,'tailscale-user-login':'elsewhere'}),403);
 assert.equal(await proxy({host:remote.host,'tailscale-user-login':remote.login}),200);
 assert.equal(await proxy({'x-forwarded-for':'192.0.2.1'}),403);
 assert.equal(await proxy({},'POST'),405);
 assert.equal((await fetch(url+'/decisions')).status,404);
 const b=await chromium.launch({channel:'chrome',headless:true});
 try {
 for(const [lite,online] of [[true,false],[false,false],[true,true],[false,true]]){
  const p=await b.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
  const requests=[],errors=[];
  p.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});
  p.on('pageerror',e=>errors.push(e.message));
  const file=path.join(root,'.work/icon_review',lite?'compare-lite.html':'compare.html');
  await p.goto(online?url+(lite?'/':'/pictures'):require('node:url').pathToFileURL(file).href);
  const load=async data=>p.setInputFiles('#file',{name:'KrinikOblivionIcons.json',mimeType:'application/json',buffer:Buffer.from(typeof data==='string'?data:JSON.stringify(data))});
  const status=async text=>p.waitForFunction(t=>document.querySelector('#status').textContent.includes(t),text,{timeout:4000});
  await load(doc);await status('Все 267 решений совпали');
  await load(JSON.stringify(doc).slice(0,20000));await status('обрывается');
  await load({...doc,catalog:'other'});await status('другая подборка');
  const altered=structuredClone(doc);
  const item=n=>Object.values(altered.choices).find(x=>x.n===n);
  item(522).pick='А';item(522).comment='Чашка';
  item(971).comment='Нужна средняя яркость';
  item(5).revision=999;item(5).at='old';
  await load(altered);await status('Различий — 2');
  await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
  assert.equal(await p.locator('#diff article').count(),2);
  assert.equal(await p.locator('#diff img').count(),lite?0:4);
  assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),390);
  await p.locator('#diff article').first().locator('button').first().click();
  assert.ok(await p.locator('#reply').isHidden());
  await p.locator('#diff article').last().locator('button').last().click();
  const reply=await p.inputValue('#result');
  assert.match(reply,/522 — Вариант А · Чашка/);assert.match(reply,/971 — Заменить/);
  if(!lite)await p.screenshot({path:path.join(root,'.work/coord10/check_compare.png'),fullPage:true});
  await p.locator('#paste').evaluate((el,v)=>el.value=v,JSON.stringify(doc));
  await p.locator('#compare').evaluate(b=>b.click());await status('Все 267 решений совпали');
  assert.equal(await p.locator('#diff article').count(),0);
  assert.ok(await p.locator('#reply').isHidden());
  await p.locator('#browse summary').click();await p.fill('#search','590');
  await p.waitForSelector('#all article');assert.equal(await p.locator('#all article').count(),1);
  assert.deepEqual(errors,[]);assert.deepEqual(requests,online?[url+(lite?'/':'/pictures')]:[]);
  console.log('PASS',path.basename(file),fs.statSync(file).size,'267 equal, truncated, wrong page, 2 conflicts, retry, search, no upload',online?'server':'file');
  await p.close()
 }
 assert.equal(fs.readFileSync(path.join(root,'interviews/decisions/KrinikOblivionIcons_5.json'),'utf8'),saved);
 }finally{server.close();await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
