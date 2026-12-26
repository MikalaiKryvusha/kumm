// Real browser checks for the local owner's page, always with an isolated review file.
// [TESTED: 2026-12-25, Chrome, testcases/reports/2026-12-25_komp050_icon_review.md] Cases in testcases/TC_komp050_icon_review.md.
const {chromium}=require('D:/work/ai_sandbox/KUIPS/node_modules/playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const {spawn}=require('node:child_process');
const net=require('node:net');
const {once}=require('node:events');
const root=path.resolve(__dirname,'../..');
const base=path.join(root,'.work/icon_review');
const out=path.join(base,'qa'+process.pid+'.json');
const doc=path.join(root,'reports/komp050_icon_review.html');
const delay=n=>new Promise(r=>setTimeout(r,n));
let srv,browser,port,url;
async function start(){
 srv=spawn(process.execPath,['tools/icon_review.mjs','--html','reports/KrinikOblivionIcons_5.html','--port',String(port),'--out',out,'--no-open'],{cwd:root,windowsHide:true,stdio:['ignore','pipe','inherit']});
 for(let n=0;n<100;n++){
  if(srv.exitCode!==null)throw Error('server quit');
  try{if((await fetch(url+'/decisions')).ok)return}catch{}
  await delay(100)
 }
 throw Error('server startup')
}
async function stop(){
 if(srv&&srv.exitCode===null){const p=once(srv,'exit');srv.kill();await p}
}
async function run(){
 fs.mkdirSync(base,{recursive:true});
 assert(!fs.existsSync(out));
 const tmp=net.createServer();tmp.listen(0,'127.0.0.1');await once(tmp,'listening');port=tmp.address().port;tmp.close();url='http://127.0.0.1:'+port;
 await start();
 browser=await chromium.launch({channel:'chrome',headless:true});
 const ctx=await browser.newContext({viewport:{width:390,height:844}});
 const p=await ctx.newPage();
 const saved=page=>page.waitForFunction(()=>ready&&!busy&&!pending.size&&!fail);
 const search=async(page,n)=>{
  await page.locator('#query').fill('№ '+n);
  await page.waitForFunction(n=>!!document.querySelector('article[data-n="'+n+'"] [data-pick]:enabled'),n);
 };
 const pick=(page,letter)=>page.locator('article [data-pick="'+letter+'"]').first().click();
 await p.goto(url);await saved(p);
 const titles=await p.evaluate(()=>Object.fromEntries(items.map(i=>[i.n,i.title])));
 assert.equal(titles[522],'Оловянная чашка');
 assert.equal(titles[766],'Оленина');
 assert.equal(titles[491],'Серебряный самородок');
 await search(p,522);
 assert.match(await p.locator('article .label').first().textContent(),/Керамическая чашка/);
 assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),390);
 console.log('PASS model captions with other uses');
 for(const [n,reload] of [[522,false],[491,true]]){
  await search(p,n);
  let hold,started;
  const gate=new Promise(r=>hold=r),sent=new Promise(r=>started=r);
  await p.route('**/decision',async route=>{
   const result=await route.fetch();
   assert.equal(result.status(),200);
   started();await gate;await route.abort().catch(()=>{});
  },{times:1});
  await pick(p,'А');await sent;await pick(p,'Б');
  if(reload)await p.reload();
  hold();
  await p.waitForFunction(()=>ready&&(!busy&&!pending.size||conflicts.size),null,{timeout:13000});
  assert.equal(await p.evaluate(()=>conflicts.size),0,'conflict after lost response '+n);
  const row=Object.values(JSON.parse(fs.readFileSync(out,'utf8')).choices).find(x=>x.n===n);
  assert.equal(row.pick,'Б');assert.equal(row.revision,2);
  console.log('PASS dropped reply',n,reload);
 }
 await search(p,522);
 let other=await (await browser.newContext()).newPage();
 await other.goto(url);await saved(other);await search(other,522);
 await pick(p,'А');await saved(p);
 await pick(other,'В');
 await other.waitForSelector('#compareVotes');
 const secondary=other.context();
 await other.close();
 other=await secondary.newPage();
 await other.goto(url);
 await other.waitForSelector('#compareVotes');
 await other.setViewportSize({width:390,height:844});
 await other.locator('#compareVotes').click();
 await other.waitForSelector('#resolve img');
 assert.equal(await other.locator('#resolve img').count(),2);
 assert.equal(await other.evaluate(()=>document.documentElement.scrollWidth),390);
 await other.getByText('Позже',{exact:true}).click();
 await other.locator('#compareVotes').click();
 const warning=await other.locator('#resolve').textContent();
 assert.match(warning,/вариант А/);assert.match(warning,/вариант В/);
 await other.getByText('Выбрать слева',{exact:true}).click();
 await saved(other);
 const disk=()=>Object.values(JSON.parse(fs.readFileSync(out,'utf8')).choices).find(x=>x.n===522);
 assert.equal(disk().pick,'В');
 await p.reload();await saved(p);await search(p,522);
 await p.locator('[data-filter="yes"]').click();
 await p.locator('article .no').first().click();await saved(p);
 await p.locator('#toast button').click();await saved(p);
 assert.equal(disk().pick,'В');
 console.log('PASS conflict with both letters and undo');
 // Reproduce the owner's matching refusal with a different comment after closing the tab.
 await p.locator('[data-filter="all"]').click();
 await search(p,522);
 await p.locator('article .no').first().click();
 await p.locator('article textarea').first().fill('Это керамическая чашка?');await saved(p);
 const draft={...disk(),comment:'На фото металл',revision:disk().revision-1};
 const key=rowsKey();
 function rowsKey(){return Object.keys(JSON.parse(fs.readFileSync(out,'utf8')).choices).find(k=>k.endsWith('t_iconmiddlepewtercup01.uasset'))}
 await p.evaluate(({key,draft})=>localStorage.setItem(ns+'edit/'+key,JSON.stringify(draft)),{key,draft});
 await p.close();
 const recovered=await ctx.newPage();await recovered.goto(url);await saved(recovered);
 assert.equal(disk().choice,'no');
 assert.equal(disk().comment,'Это керамическая чашка?\nНа фото металл');
 assert.equal(await recovered.locator('#notice').isVisible(),false);
 assert.equal(await recovered.locator('#compareVotes').isVisible(),false);
 await recovered.reload();await saved(recovered);
 assert.equal(disk().comment,'Это керамическая чашка?\nНа фото металл');
 console.log('PASS 522 recovered after tab close, both comments kept exactly once, no conflict banner');
}
run().catch(e=>{console.error(e);process.exitCode=1}).finally(async()=>{if(browser)await browser.close();await stop()});
