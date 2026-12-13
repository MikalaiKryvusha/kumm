const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('../../../KUIPS/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({channel:'chrome',headless:true});
  try {
    const page=await browser.newPage({viewport:{width:1366,height:900}});
    const file=path.resolve(__dirname,'../../../OblivionRemastered/releases/0.4.0/comparison/plan96/compare.html');
    const errors=[];
    page.on('pageerror',e=>errors.push(String(e)));
    await page.goto(pathToFileURL(file).href);
    for(const id of ['back','front']) {
      await page.click('#'+id);
      await page.evaluate(()=>Promise.all(Array.from(document.images,i=>i.decode())));
      assert.equal(await page.locator('#a').getAttribute('src'),id==='back'?'guards-back-before.webp':'guards-before.webp');
    }
    for(const p of [100,0,50]) {
      await page.click('[data-p="'+p+'"]');
      assert.equal(await page.inputValue('#seam'),String(p));
    }
    for(const [n,soul,cost] of [[50,1600,3],[100,3200,0],[150,4800,0]]) {
      await page.locator('#int').fill(String(n));
      assert.equal(Number((await page.textContent('#soul')).replace(/\s/g,'')),soul);
      assert.equal(Number(await page.textContent('#spell')),cost);
    }
    for(const width of [1366,390]) {
      await page.setViewportSize({width,height:844});
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    }
    await page.goto(pathToFileURL(path.join(path.dirname(file),'lived.html')).href);
    const places=await page.locator('#scenes button').all();
    assert(places.length>=5);
    for(const place of places) {
      await place.click();
      await page.evaluate(()=>Promise.all(Array.from(document.images,i=>i.decode())));
      const key=await place.getAttribute('data-key');
      assert((await page.locator('#a').getAttribute('src')).endsWith(key+'-before.webp'));
      assert((await page.locator('#b').getAttribute('src')).endsWith(key+'-after.webp'));
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    }
    console.log("Lived In pairs",places.length);
    await page.goto(pathToFileURL(path.join(path.dirname(file),'sheep.html')).href);
    const modes=await page.locator('#variants button').all();
    const shots=await page.locator('#view button').all();
    assert.equal(modes.length,3); assert.equal(shots.length,4);
    const urls=new Set();
    for(const mode of modes){
      await mode.click();
      for(const shot of shots){
        await shot.click();
        await page.evaluate(()=>document.querySelector('#photo').decode());
        urls.add(await page.getAttribute('#photo','src'));
      }
    }
    assert.equal(urls.size,12);
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    assert.deepEqual(errors,[]);
    console.log("OK images, controls, 3 magic samples, desktop and mobile");
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
