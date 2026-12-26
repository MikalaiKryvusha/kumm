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
 srv=spawn(process.execPath,['tools/icon_review.mjs','--port',String(port),'--out',out,'--no-open'],{cwd:root,windowsHide:true,stdio:['ignore','pipe','inherit']});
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
 const ctx=await browser.newContext({viewport:{width:1540,height:1010},acceptDownloads:true});
 const p=await ctx.newPage(),errors=[];
 p.on('pageerror',err=>{errors.push(err.message);console.error(err.message)});
 const q=s=>p.locator(s);
 const saved=()=>p.waitForFunction(()=>document.querySelector('#saved').textContent.includes('Сохранено на диске'));
 const stored=()=>JSON.parse(fs.readFileSync(out,'utf8'));
 const list=()=>p.evaluate(()=>items.map(({key,sha,title,n})=>({key,sha,title,n})));
 let inflight=0,peak=0;const loaded=[];
 const art=r=>r.url().includes('/art/');
 p.on('request',r=>{if(art(r)){peak=Math.max(peak,++inflight);loaded.push(Number(r.url().split('/').at(-1)))}});
 for(const event of ['requestfinished','requestfailed'])p.on(event,r=>{if(art(r))inflight--});
 let failFirst=true;
 await p.route('**/art/**',async route=>{
  if(failFirst){failFirst=false;await route.abort();return}
  await route.continue()
 });
 const initialPage=await p.goto(url);await saved();
 assert(!(await initialPage.text()).includes('"image":"'),"image payload in the index");
 await q('article').first().locator('.retry-art').click();
 await p.waitForFunction(()=>document.querySelector('article .main').naturalWidth>0);
 assert.equal(loaded[0],0);assert(loaded.length<48);assert.equal(peak,1);
 console.log('PASS lazy loading, retry, peak',peak);
 const rows=await list();
 assert.equal(rows.length,1011);assert.equal(new Set(rows.map(i=>i.key)).size,1011);
 assert.equal(rows.filter(i=>!i.title).length,0);
 await p.waitForTimeout(300);
 await p.screenshot({path:base+'/first.png'});
 console.log('PASS inventory',rows.length);
 const one=q('article').first(), second=q('article').nth(1);
 await one.locator('.yes').click();await saved();
 assert.equal(stored().choices[rows[0].key].choice,'yes');
 await second.locator('.no').click();
 const comment='Наклонить на 5° — «тёмный» <b>текст</b>\nвторая строка';
 await second.locator('textarea').fill(comment);await saved();
 assert.equal(stored().choices[rows[1].key].comment,comment);
 await q('article').nth(2).locator('textarea').fill('Без решения');await saved();
 assert.equal(stored().choices[rows[2].key].choice,'');
 await p.reload();await saved();
 assert.equal(await second.locator('textarea').inputValue(),comment);
 assert.equal(await q('.filter[data-filter=todo] span').textContent(),'1'+String.fromCharCode(160)+'009');
 console.log('PASS votes, comment, reload');
 await q('[data-filter=no]').click();assert.equal(await q('article').count(),1);
 await one.locator('.no').click();await saved();assert(await q('#empty').isVisible());
 await q('#toast button').click();await saved();assert.equal(await q('article').count(),1);
 await q('[data-filter=all]').click();
 await q('#query').fill('монета');assert(await q('article[data-n="8"]').isVisible());
 await q('#query').fill('№ 0002');assert.equal(await q('article').count(),1);
 assert.equal(await one.locator('textarea').inputValue(),comment);
 await q('#query').fill('');
 await q('#groups [data-group=rings]').click();assert.equal(await q('article').count(),34);
 await one.locator('.art').click();
 assert(await q('#detail').isVisible());const initial=await q('#detail h3').textContent();
 await p.keyboard.press('ArrowRight');assert.notEqual(initial,await q('#detail h3').textContent());
 await q('#detail .yes').click();await q('#detail textarea').fill('из просмотра');await saved();await p.keyboard.press('Escape');
 await q('#groups [data-group=all]').click();
 await q('#top select').selectOption({index:21});assert.equal(await q('article').last().getAttribute('data-n'),'1011');
 await q('article').last().locator('.no').click();await saved();
 assert.equal(stored().choices[rows.at(-1).key].choice,'no');
 console.log('PASS filters, reset, undo, search, last page and dialog');
 const dl=p.waitForEvent('download');await q('#export').click();
 const file=await (await dl).path();
 const exported=JSON.parse(fs.readFileSync(file,'utf8'));assert.equal(exported.choices[rows[1].key].comment,comment);
 const entry=stored().choices[rows[0].key],catalog=stored().catalog;
 for(const [origin,key,choice,status] of [['https://example.org',rows[0].key,'yes',403],[url,'absent','yes',400],[url,rows[0].key,'bad',400]]){
  const res=await fetch(url+'/decision',{method:'POST',headers:{origin,'content-type':'application/json'},body:JSON.stringify({...entry,catalog,key,choice})});
  assert.equal(res.status,status)
 }
 console.log('PASS export and refused writes');
 await q('#top select').selectOption('1');
 const other=await ctx.newPage();await other.goto(url);await other.waitForSelector('article');
 await one.locator('.no').click();await saved();
 await other.locator('article').first().locator('textarea').fill('conflict');
 await other.waitForSelector('#compareVotes');
 assert.equal(stored().choices[rows[0].key].choice,'no');
 await other.locator('#compareVotes').click();
 await other.getByText('Выбрать справа',{exact:true}).click();
 await other.close();
 await stop();await one.locator('textarea').fill('после остановки');
 await p.waitForFunction(()=>document.querySelector('#saved').textContent.includes('подключения'));
 await start();await q('#notice button').first().click();await saved();
 assert.equal(stored().choices[rows[0].key].comment,'после остановки');
 console.log('PASS conflict and server restart');
 const pair=rows.find((i,n)=>n>10&&rows.some(j=>j.n!==i.n&&j.sha===i.sha));
 const twin=rows.find(j=>j.n!==pair.n&&j.sha===pair.sha);
 await q('#query').fill(String(pair.n));await one.locator('.yes').click();await saved();
 await q('#query').fill(String(twin.n));assert.equal(await one.locator('.yes').getAttribute('aria-pressed'),'false');
 await q('#query').fill('');
 for(const width of [3840,1920,1280,390]){
  await p.setViewportSize({width,height:width===390?844:1080});
  assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width);
 }
 await p.setViewportSize({width:1440,height:930});
 for(const n of [88,224,146]){
  await q('[data-size="'+n+'"]').click();assert.equal(await q('.art img').first().evaluate(x=>x.clientWidth),n)
 }
 await q('#per').selectOption('all');assert.equal(await q('article').count(),1011);
 // Directly validate the bytes of every bundle without making the visible page eager.
 const decoded=await p.evaluate(async()=>{
  let count=0;
  for(let i=0;i<items.length;i+=20)await Promise.all(items.slice(i,i+20).map(async row=>{
    const {unique,slots}=await (await fetch(row.path)).json();
    const img=new Image();img.src='data:image/webp;base64,'+unique[slots[0]];await img.decode();
    if(img.naturalWidth===row.size&&img.naturalHeight===row.size)count++
  }));
  return count
 });
 assert.equal(decoded,1011);console.log('PASS all decoded',decoded,'duplicate art independent, responsive sizes');
 const off=await browser.newPage();await off.goto(require('node:url').pathToFileURL(doc).href);await off.waitForSelector('article');
 await off.locator('article').first().locator('.yes').click();await off.reload();await off.waitForSelector('article');
 assert.equal(await off.locator('article').first().locator('.yes').getAttribute('aria-pressed'),'true');
 assert.deepEqual(errors,[]);console.log('PASS offline file, no page errors');
}
run().catch(e=>{console.error(e);process.exitCode=1}).finally(async()=>{if(browser)await browser.close();await stop()});
