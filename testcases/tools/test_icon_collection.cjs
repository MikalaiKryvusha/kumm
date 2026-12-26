// Case S. Exercise the full list and all active images without writing to a live writer.
const {chromium}=require('D:/work/ai_sandbox/KUIPS/node_modules/playwright');
const fs=require('node:fs'),assert=require('node:assert/strict');
const url=process.argv[2],out=process.argv[3];
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try{
  const p=await browser.newPage({viewport:{width:390,height:875},isMobile:true,hasTouch:true});
  const errors=[];p.on('pageerror',e=>errors.push(e.message));
  await p.route('**/*',r=>r.request().method()==='GET'?r.continue():r.abort());
  await p.goto(url,{waitUntil:'domcontentloaded'});
  await p.waitForFunction(()=>document.querySelectorAll('article').length===1038);
  const report=await p.evaluate(()=>({
   total:items.length,keys:new Set(items.map(i=>i.key)).size,
   ordered:items.every((i,n)=>i.n===n+1),decisions:items.filter(i=>get(i).choice).length,
   counts:Object.fromEntries([...document.querySelectorAll('[data-filter]')].map(b=>[b.dataset.filter,b.textContent])),
   selected:items.filter(i=>[523,1015,1026,1027].includes(i.n)).map(i=>[i.n,i.key,get(i).choice]),
   width:document.documentElement.scrollWidth
  }));
  console.log(report);assert(report.ordered&&report.keys===1038&&report.width===390);
  assert.notEqual(report.selected[0][1],report.selected[1][1]);
  const rows=await p.evaluate(()=>items.map(i=>[i.n,i.original,i.source,i.sha,get(i)]));
  const file=p.waitForEvent('download');
  await p.locator('#export').click();
  const exported=JSON.parse(fs.readFileSync(await (await file).path(),'utf8'));
  assert.equal(exported.items,1038);
  assert.equal(Object.keys(exported.choices).length,report.decisions);
  await p.reload({waitUntil:'domcontentloaded'});
  await p.waitForFunction(()=>document.querySelectorAll('article').length===1038);
  assert.deepEqual(await p.evaluate(()=>items.map(i=>[i.n,i.original,i.source,i.sha,get(i)])),rows);
  const votes=new Map();
  for(let n=1;n<=12;n++){
   const path='interviews/decisions/KrinikOblivionIcons'+(n>1?'_'+n:'')+'.json';
   if(fs.existsSync(path)){const x=JSON.parse(fs.readFileSync(path));votes.set(x.catalog,x.choices)}
  }
  for(const [n,key,source,sha,v] of rows){
   const saved=votes.get(source)?.[key];
   if(!saved){assert.equal(v.choice,'');continue}
   assert.equal(saved.sha,sha);assert.equal(saved.n,n);assert.deepEqual(saved,v)
  }
  await p.locator('article img').first().evaluate(i=>i.decode());
  const c=await p.context().newCDPSession(p);
  async function photo(s){
   const {data}=await c.send('Page.captureScreenshot',{format:'webp',quality:94});
   fs.writeFileSync(out+s+'.webp',Buffer.from(data,'base64'))
  }
  await p.waitForTimeout(1400);await photo('all');
  for(const f of ['todo','installed','waiting','fresh','all']){
   await p.locator('[data-filter='+f+']').click();
   console.log(f,await p.locator('article').count());
   if(f==='todo'&&await p.locator('article').count()){
    await p.locator('article img').first().evaluate(i=>i.decode());await photo('todo')
   }
  }
  for(const n of [1,523,839,1012,1013,1015,1019,1020,1026,1027,1038]){
   await p.locator('#query').fill(String(n));
   await p.locator('article .art').click();
   await p.waitForFunction(()=>document.querySelector('#detail .main')?.naturalWidth>0);
   if(n===1026){
    await photo('urn');
    await p.locator('#detail .archive summary').click();await p.locator('.archive img').first().evaluate(i=>i.decode())
   }
   await p.locator('#detail .close').click()
  }
  assert.deepEqual(errors,[]);
  console.log('PASS full collection, source votes, two cup identities, new reference pair and history')
 }finally{await browser.close()}
})().catch(e=>{console.error(e.message.slice(0,320),e.stack.split('\n').at(-1));process.exitCode=1});
