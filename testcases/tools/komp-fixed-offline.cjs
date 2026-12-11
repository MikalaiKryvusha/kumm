// Opt-in Windows acceptance on the private, isolated KOMP Deluxe installation.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const { spawn } = require('node:child_process');
const { createHash } = require('node:crypto');
const { setTimeout: delay } = require('node:timers/promises');
const { chromium } = require('../../../KUIPS/node_modules/playwright');

const work = path.resolve(__dirname, '../../.work/komp-real-010');
const product = process.env.KOMP_OFFLINE_HOME ? path.resolve(process.env.KOMP_OFFLINE_HOME) : path.join(work,'offline-player');
const catalog = JSON.parse(fs.readFileSync(path.join(product,'catalog.json')));
const stand = path.join(work,'real-stand');
const games = path.join(stand,'game-copies');
const game = path.join(games,'game-stock');
const journal = path.join(game,'.komp/installation.json');
const output = fs.mkdtempSync(path.join(stand,'offline-'));
const cfg = path.join(output,'stand.json');
const loadOrder = 'OblivionRemastered/Content/Dev/ObvData/Data/Plugins.txt';
const logs = [];
const launch = process.argv.includes('--play-ru') ? 'ru' : process.argv.includes('--play-en') ? 'en' : null;
async function digest(file) {
  const hash=createHash('sha256');
  for await (const chunk of fs.createReadStream(file)) hash.update(chunk);
  return hash.digest('hex');
}
async function run() {
  if (!launch) assert.ok(!fs.existsSync(journal),'The stand must start clean');
  assert.ok(!fs.existsSync(path.join(game,'.komp/transaction/undo.json')),'The stand needs recovery');
  const listener=http.createServer();
  await new Promise(resolve=>listener.listen(0,'127.0.0.1',resolve));
  const port=listener.address().port;
  await new Promise(resolve=>listener.close(resolve));
  // No catalog override, feed, supplied picker files or pre-populated download cache.
  fs.writeFileSync(cfg,JSON.stringify({port,output,applyRoot:games,folders:[],searchRoots:[game],steamRoot:path.join(output,'empty-steam'),
    gameUserDirectory: launch ? path.join(stand,'game-user') : undefined}));
  const versioned=fs.readdirSync(product).filter(n=>/^KrinikOblivion_\d+\.\d+\.\d+\.exe$/i.test(n));
  assert.ok(versioned.length<=1,'Ambiguous launcher versions in the extracted offline bundle');
  const child=spawn(path.join(product,versioned[0] ?? 'Komp.Launcher.exe'),['--stand',cfg],{windowsHide:true});
  let browser;
  try {
    const url='http://127.0.0.1:'+port;
    for(let i=0;!(await fetch(url+'/json/version').catch(()=>null))?.ok;i++){
      assert.ok(child.exitCode===null && i<120,'Windows launcher failed to open');await delay(250);
    }
    browser=await chromium.connectOverCDP(url);
    const page=browser.contexts()[0].pages()[0];
    page.setDefaultTimeout(180000);
    const screen=page.locator('.stronghold');
    const existed=fs.existsSync(journal);
    await page.locator(`.stronghold[data-native-status="${existed ? 'installed' : 'ready'}"]`).waitFor();
    const dialog=page.getByRole('dialog');
    const action=screen.locator('[data-action="install"]');
    const languages = launch ? [launch] : ['ru','en'];
    for(const language of languages){
      const start=Date.now();
      const updating=fs.existsSync(journal);
      await action.click();
      await dialog.getByLabel('Язык сборки').selectOption(language);
      await dialog.getByRole('radio',{name:/^Исправленная ваниль/}).check();
      await page.evaluate(()=>{
        window.acceptanceTrace=[];
        window.done=new Promise((resolve,reject)=>{
          function observe({data}){
            if(['working','install-progress','applied','error','plan'].includes(data.kind))
              window.acceptanceTrace.push({kind:data.kind,phase:data.phase,percent:data.percent,dialog:document.querySelector('dialog').open,
                visible:!!document.querySelector('.has-task .task-progress:not([hidden])')});
            if(data.kind==='error'||data.kind==='plan') {window.chrome.webview.removeEventListener('message',observe);reject(Error(data.message??'Unexpected additional confirmation'));}
            if(data.kind==='applied'){window.chrome.webview.removeEventListener('message',observe);resolve();}
          }
          window.chrome.webview.addEventListener('message',observe);
        });
        window.done.catch(()=>{});
      });
      await dialog.getByRole('button',{name:updating?'Применить':'Установить сборку',exact:true}).click();
      await screen.locator('.task-progress').waitFor();
      if (language === 'ru' && !launch) {
        await page.waitForFunction(() => {
          const meter=document.querySelector('.has-task .task-progress progress');
          return meter && meter.hasAttribute('value') && meter.value>0 && meter.value<100;
        });
        await require('./komp-capture.cjs')(page,output,'native-progress');
      }
      await page.evaluate(()=>window.done);
      const trace=await page.evaluate(()=>window.acceptanceTrace);
      const updates=trace.filter(x=>x.kind==='install-progress');
      assert.ok(updates.every(x=>!x.dialog && x.visible) && updates.some(x=>x.percent===100));
      assert.ok(new Set(updates.map(x=>x.percent)).size>=3);
      assert.equal(await dialog.isVisible(),false);
      const installed=JSON.parse(fs.readFileSync(journal));
      assert.deepEqual([installed.profile,installed.language,installed.launch.entry],['fixed',language,'OblivionRemastered.exe']);
      const profile=catalog.profiles.find(x=>x.id==='fixed' && x.language===language);
      assert.deepEqual(fs.readFileSync(path.join(game,loadOrder),'utf8').trim().split(/\r?\n/),profile.plugins);
      for(const file of installed.files) assert.equal(await digest(path.join(game,file.path)),file.sha256,file.path);
      logs.push({language,milliseconds:Date.now()-start,files:installed.files,trace});
      fs.writeFileSync(path.join(output,'result.json'),JSON.stringify(logs,null,2));
      console.log('ONE_CLICK',language,installed.files.length,'files',updates.length,'observations',output);
    }
    if (launch) {
      const logfile=path.join(game,'OblivionRemastered/Binaries/Win64/OblivionPerfFix.log');
      const before=fs.existsSync(logfile) ? fs.statSync(logfile).mtimeMs : 0;
      await screen.getByRole('button',{name:'Играть',exact:true}).click();
      for (let n=0;!fs.existsSync(logfile)||fs.statSync(logfile).mtimeMs===before;n++) {
        if(await dialog.isVisible()) throw new Error(await dialog.innerText());
        assert.ok(n<120,'No fresh game log after Play'); await delay(500);
      }
      console.log('PASS Play started the selected real executable',launch,output);
      return;
    }
    await action.click();
    await dialog.getByRole('button',{name:'Удалить сборку'}).click();
    await dialog.getByRole('button',{name:'Рассчитать план'}).click();
    await dialog.getByRole('button',{name:'Применить изменения'}).click();
    await page.locator('.stronghold[data-native-status="ready"]').waitFor();
    for(const item of Object.values(catalog.artifacts)){
      const file=path.join(game,item.path);
      if(item.original) assert.equal(await digest(file),item.original,item.path);
      else assert.ok(!fs.existsSync(file),item.path);
    }
    for(const generated of logs[0].files.filter(x=>!Object.values(catalog.artifacts).some(a=>a.path===x.path)))
      assert.ok(!fs.existsSync(path.join(game,generated.path)),generated.path);
    assert.ok(!fs.existsSync(journal));
    console.log('PASS offline RU, EN, restoration',output);
  } finally { if(browser) await browser.close(); if(child.exitCode===null) child.kill(); }
}
run().catch(e=>{console.error(output,e);process.exitCode=1;});
