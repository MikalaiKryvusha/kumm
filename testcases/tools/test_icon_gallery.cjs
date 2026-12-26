// [TESTED: 2026-12-26 · H-J, testcases/reports/2026-12-26_komp050_gallery.md]
// The browser never edits a live decision. Run with
// <url> <evidence directory> [isolated decisions directory, loopback only].
const {chromium}=require('D:/work/ai_sandbox/KUIPS/node_modules/playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const [url,work,copy]=process.argv.slice(2);
const disk=n=>JSON.parse(fs.readFileSync(path.join(copy||'interviews/decisions','KrinikOblivionIcons'+(n===1?'':'_'+n)+'.json'),'utf8'));
if(copy){
 assert.equal(url,'http://127.0.0.1:51107');
 assert.equal(fs.realpathSync(copy),fs.realpathSync('.work/coord11/testdata'))
}
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
  const errors=[];
  p.on('pageerror',err=>errors.push(err.message));
  if(!copy)await p.route('**/*',route=>route.request().method()==='GET'?route.continue():route.abort());
  const c=await p.context().newCDPSession(p);
  const photo=async name=>{
   const {data}=await c.send('Page.captureScreenshot',{format:'webp',quality:92});
   fs.writeFileSync(path.join(work,name+'.webp'),Buffer.from(data,'base64'))
  };
  await p.goto(url,{waitUntil:'domcontentloaded'});
  const ready=()=>p.waitForFunction(()=>window.document.querySelectorAll('article').length===1011);
  await ready();
  await p.locator('article img').first().evaluate(img=>img.decode());
  const rows=await p.evaluate(()=>items.map(i=>[i.n,i.key,i.source,i.sha,i.round,i.history.length,get(i)]));
  const rounds=Array.from({length:6},(_,i)=>disk(i+1));
  for(const [n,key,source,sha,round,history,value] of rows){
   const owner=rounds[round-1];
   assert.equal(owner.catalog,source);assert.equal(value.sha,sha);
   assert.deepEqual(value,owner.choices[key]);assert.equal(value.n,n)
  }
  assert.equal(new Set(rows.map(r=>r[1])).size,1011);
  assert.equal(rows.reduce((a,r)=>a+1+r[5],0),2336);
  assert.deepEqual(rows.map(r=>r[0]),Array.from({length:1011},(_,i)=>i+1));
  console.log('Round counts',rounds.map((_,n)=>rows.filter(r=>r[4]===n+1).length),'returned',rows.filter(r=>r[6].choice==='no').map(r=>r[0]));
  const fit=async()=>assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  for(const width of [360,430,768,1440,390]){await p.setViewportSize({width,height:844});await fit()}
  await photo('all');
  const detail=async n=>{
   await p.locator('#query').fill(String(n));
   const tile=p.locator('article[data-n="'+n+'"]');
   await tile.locator('img').evaluate(img=>img.decode());
   await tile.locator('button').click();
   await p.waitForFunction(()=>document.querySelector('#detail[open] .main')?.naturalWidth>0);
   assert.equal(await p.locator('#detail').getAttribute('data-n'),String(n));
   await fit()
  };
  for(const n of [1,1011,522,707]){
   await detail(n);
   if(n===522||n===707){
    await photo('card'+n);
    await p.locator('#detail .archive summary').click();
    await p.locator('.archive img').first().evaluate(i=>i.decode());
    await fit()
   }
   await p.locator('#detail .close').click()
  }
  const old=await (await p.request.get(url+'/decisions')).json();
  assert.deepEqual(old,rounds[4]);
  if(copy){
   for(const no of [2,3,4,5,6]){
    const [n,key,source,sha,,,,]=rows.find(r=>r[4]===no);
    const before=disk(no).choices[key];
    await detail(n);
    const comment='Проверка '+Date.now();
    await p.locator('#detail textarea').fill(comment);
    await p.waitForFunction(()=>!pending.size&&!busy);
    const after=disk(no).choices[key];
    assert.equal(after.comment,comment);
    assert.equal(after.revision,before.revision+1);
    const submit=(data,origin=url)=>p.request.post(url+'/all/decision',{headers:{origin},data});
    const data={catalog:await p.evaluate(()=>catalog),source,key,sha,choice:after.choice,pick:after.pick,comment,revision:before.revision};
    assert.equal((await submit(data)).status(),200);
    assert.equal((await submit({...data,comment:'old'})).status(),409);
    assert.equal((await submit({...data,source:'wrong'})).status(),410);
    assert.equal((await submit(data,'https://example.org')).status(),403);
    assert.deepEqual(disk(no).choices[key],after);
    for(let i=0;i<6;i++)if(i+1!==no)assert.deepEqual(disk(i+1),rounds[i]);
    rounds[no-1].choices[key]=after;rounds[no-1].at=disk(no).at;
    assert.deepEqual(disk(no),rounds[no-1]);
    await p.locator('#detail .close').click();
    console.log('PASS isolated revision, retry and refusal',no,n)
   }
   await p.reload();await p.waitForFunction(()=>ready===true);
   assert.equal(await p.locator('article').count(),1)
  }
  assert.deepEqual(errors,[]);
  console.log('PASS gallery, all answers, boundaries, history, earlier endpoint and phone view')
 }finally{await browser.close()}
})().catch(err=>{console.error(err.message.slice(0,800),err.stack?.split('\n').slice(-2));process.exitCode=1});
