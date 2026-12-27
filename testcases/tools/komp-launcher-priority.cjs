// Exercise only the next-launcher HTML mockups. No real downloads or game actions.
const {chromium}=require('../../../KUIPS/node_modules/playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'../../.work/launcher-next/design');
const output=path.resolve(__dirname,'../../.work/launcher-priority-preview');
const pageURL=pathToFileURL(path.join(root,'round-two.html')).href;
async function run(){
  fs.mkdirSync(output,{recursive:true});
  const browser=await chromium.launch();
  try{
    const p=await browser.newPage({viewport:{width:1280,height:720}});
    const errors=[];
    p.on('pageerror',err=>errors.push(err.message));
    p.setDefaultTimeout(4500);
    const open=(priority,lang,state='installed-updates')=>p.goto(pageURL+'?screen=stronghold&state='+state+'&priority='+priority+'&ui='+lang);
    const action=name=>p.locator('[data-action="'+name+'"]');
    const capture=async name=>{
      await p.evaluate(()=>document.fonts.ready);
      await p.screenshot({path:path.join(output,name+'.png')});
    };
    for(const mode of ['compact','notice'])for(const lang of ['ru','en']){
      await open(mode,lang);
      await p.waitForSelector('a.release-notes[href]');
      assert.equal(await action('pack-update').count(),0);
      assert.equal(await p.locator('.update-list button').count(),1);
      assert.equal(await p.locator('.release-notes').count(), mode==='notice'?2:1);
      if(mode==='notice'){
        const hint=p.locator('.update-requirement');
        assert.equal(await hint.innerText(),lang==='ru'?'Требуется обновление лаунчера':'Launcher update required');
        assert.ok((await hint.boundingBox()).height<39);
      }
      assert.equal(await action('play').isEnabled(),true);
      await capture(mode+'-'+lang);
      await action('play').click();
      await p.waitForSelector('#details[open]');
      await p.keyboard.press('Escape');
      await Promise.all([p.waitForURL(/state=pack-update/),action('launcher-update').click()]);
      assert.equal(await p.locator('.launcher-version span').innerText(),'0.4.1');
      assert.equal(await p.locator('.pack-version').innerText(),'0.4.0');
      assert.equal(await action('launcher-update').count(),0);
      assert.equal(await action('play').isEnabled(),true);
      assert.equal(await action('pack-update').innerText(),lang==='ru'?'Обновить сборку':'Update mod pack');
      await capture('after-'+lang);
      await Promise.all([p.waitForURL(/state=installed&/),action('pack-update').click()]);
      assert.equal(await p.locator('.pack-version').innerText(),'0.4.1');
      assert.equal(await p.locator('.update-list').count(),0);
      assert.equal(await action('play').isEnabled(),true);
      await capture('current-'+lang);
      console.log(mode,lang,'launcher -> pack -> current, Play OK');
    }
    await open('notice','ru','launcher-update');
    assert.equal(await p.locator('.pack-waiting').count(),0);
    assert.equal(await action('launcher-update').count(),1);
    await open('notice','ru');
    await p.locator('.language-picker > button').click();
    await p.locator('.language-options button[lang=en]').click();
    assert.equal(await p.locator('.update-requirement').innerText(),'Launcher update required');
    assert.deepEqual(errors,[]);
  } finally {await browser.close();}
}
run().catch(e=>{console.error(e);process.exitCode=1;});
