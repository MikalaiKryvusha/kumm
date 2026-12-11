const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { spawn } = require('node:child_process');
const { createHash } = require('node:crypto');
const { setTimeout: delay } = require('node:timers/promises');
const { chromium } = require('../../../KUIPS/node_modules/playwright');

const root = path.resolve(__dirname, '../..');
const exe = process.env.KOMP_STAND_EXE ?? path.resolve(root, '../KrinikOblivionModPack/launcher/bin/Debug/net10.0-windows/Komp.Launcher.exe');
const work = path.join(root, '.work/komp-native');
fs.mkdirSync(work, { recursive: true });
const run = fs.mkdtempSync(path.join(work, 'feed-'));
const sha = value => createHash('sha256').update(value).digest('hex');
const data = 'OblivionRemastered/Content/Dev/ObvData/Data';
const games = path.join(run, 'games');
function write(file, value) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, value);
}
function fixture(name, executable, deluxe = true) {
  const game = path.join(games, name);
  write(path.join(game, 'OblivionRemastered.exe'), 'bootstrap');
  write(path.join(game, 'OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe'), executable);
  write(path.join(game, data, 'Plugins.txt'), 'Oblivion.esm');
  if (deluxe) write(path.join(game, data, 'AltarDeluxe.esp'), 'deluxe');
  return game;
}
const first = fixture('First', 'first');
const second = fixture('Second', 'second');
const unknown = fixture('Unknown', 'unknown');
const standard = fixture('Missing Deluxe', 'first', false);
const invalid = path.join(run, 'invalid');
function snapshot() {
  return fs.readdirSync(games, { recursive: true, withFileTypes: true })
    .filter(item => item.isFile()).map(item => {
      const file = path.join(item.parentPath, item.name);
      return [file, sha(fs.readFileSync(file))];
    }).sort();
}
function release(version, key, launcher = false) {
  const tag = (launcher ? 'launcher-v' : 'v') + version;
  const name = launcher ? `KOMP-Launcher-${version}-win-x64.zip` : `KOMP-Pack-${version}.zip`;
  return { tag_name: tag, prerelease: false, draft: false,
    body: 'KOMP-Game: 1.512.105.0 237883 ' + sha(key),
    assets: [{ name, size: 77, digest: 'sha256:' + sha(name),
      browser_download_url: `https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download/${tag}/${name}` }] };
}
const listen = server => new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
const close = server => new Promise(resolve => server.close(resolve));

async function main() {
  const before = snapshot();
  const log = [];
  let mode = 'delayed';
  let unblock;
  const gate = new Promise(resolve => { unblock = resolve; });
  const server = http.createServer(async (req, res) => {
    const url = new URL(req.url, 'http://localhost');
    const page = Number(url.searchParams.get('page'));
    log.push({ mode, page });
    if (mode === 'dropped') { req.socket.destroy(); return; }
    if (mode === '500') { res.writeHead(500).end(); return; }
    if (mode === 'damaged') { res.end('[{}]'); return; }
    if (mode === 'empty') { res.end('[]'); return; }
    if (mode === 'delayed') await gate;
    const pages = [[release('3.0.0', 'different'), release('1.2.0', 'launcher', true),
        { ...release('7.0.0', 'broken'), assets: [] }, { ...release('8.0.0', 'broken', true), assets: [] }],
      [release('1.9.0', 'second'), release('0.2.0', 'first'), release('1.10.0', 'second'),
        { ...release('9.9.9', 'second'), prerelease: true }]];
    if (mode === 'reverse') pages.reverse().forEach(items => items.reverse());
    if (page === 1) res.setHeader('Link', `<http://127.0.0.1:${server.address().port}/releases?page=2>; rel="next"`);
    res.end(JSON.stringify(pages[page - 1]));
  });
  await listen(server);
  const feed = 'http://127.0.0.1:' + server.address().port + '/releases';

  async function windowTest(label, config, test, app = exe) {
    const spare = http.createServer();
    await listen(spare);
    const port = spare.address().port;
    await close(spare);
    const file = path.join(run, label + '.json');
    write(file, JSON.stringify({ port, output: path.join(run, label), feed, searchRoots: [first],
      folders: [], steamRoot: path.join(run, 'empty-steam'), ...config }));
    const child = spawn(app, ['--stand', file], { windowsHide: true });
    let browser;
    try {
      const endpoint = 'http://127.0.0.1:' + port;
      for (let n = 0; !(await fetch(endpoint + '/json/version').catch(() => null))?.ok; n++) {
        assert.ok(n < 100 && child.exitCode === null, 'WebView2 startup');
        await delay(200);
      }
      browser = await chromium.connectOverCDP(endpoint);
      const context = browser.contexts()[0];
      const page = context.pages()[0] ?? await context.waitForEvent('page');
      page.setDefaultTimeout(12000);
      await page.locator('.stronghold[data-runtime]').waitFor();
      await test(page);
    } finally {
      if (browser) await browser.close();
      if (child.exitCode === null) child.kill();
    }
  }
  const notice = (p, state) => p.locator(`.update-notices[data-feed="${state}"]`);
  try {
    await windowTest('cold', { folders: [second, first, unknown, standard, invalid] }, async p => {
      const choose = () => require('./komp-select-folder.cjs')(p);
      await p.locator('.stronghold[data-native-status="catalog-missing"]').waitFor();
      await choose();
      await p.waitForFunction(folder => document.querySelector('.install-status').title === folder, second);
      unblock();
      let n = notice(p, 'available');
      await n.waitFor();
      assert.match(await n.innerText(), /1\.10\.0/);
      assert.match(await n.innerText(), /1\.2\.0/);
      assert.deepEqual(log.map(item => item.page), [1, 2]);
      const logo = p.locator('.stronghold .brand-logo');
      assert.equal(await logo.evaluate(img => img.complete && img.naturalWidth), 1884);
      await require('./komp-capture.cjs')(p, run, 'first-launch');
      await choose();
      await p.waitForFunction(() => document.querySelector('.update-notices').innerText.includes('0.2.0'));
      for (const status of ['unsupported', 'deluxe-missing']) {
        await choose(); await notice(p, status).waitFor();
        assert.equal(await p.locator('[data-action="install"]').isEnabled(), false);
      }
      await choose(); await p.locator('.stronghold[data-native-status="invalid"]').waitFor();
    });
    mode = 'reverse';
    await windowTest('reordered', { searchRoots: [second] }, async p => {
      await notice(p, 'available').waitFor();
      assert.match(await notice(p, 'available').innerText(), /1\.10\.0/);
    });
    mode = '500';
    await windowTest('retry', {}, async p => {
      for (const [current, next] of [['offline','damaged'], ['invalid','dropped'], ['offline','empty']]) {
        await notice(p, current).waitFor();
        mode = next;
        await p.getByRole('button', {name:'Проверить ещё раз'}).click();
      }
      await notice(p, 'empty').waitFor();
    });
    mode = 'empty';
    await windowTest('no-game', { searchRoots: [] }, async p => {
      await p.locator('.stronghold[data-native-status="unselected"]').waitFor();
      await notice(p, 'empty').waitFor();
    });
    mode = 'dropped';
    const catalog = path.join(run, 'catalog.json');
    write(catalog, JSON.stringify({ release:'0.1.0', executableSha256:sha('first'), gameVersion:'1.512.105.0',
      gameBuild:'237883', stockPlugins:[], artifacts:{ a:{path:data+'/Test.esp', source:'a', sha256:sha('a'), size:1} },
      profiles:[{id:'fixed',language:'en',artifacts:['a'],plugins:[]}] }));
    await windowTest('offline-local', { catalog }, async p => {
      await notice(p, 'offline').waitFor();
      await p.locator('.stronghold[data-native-status="ready"]').waitFor();
      assert.equal(await p.locator('[data-action="install"]').isEnabled(), true);
    });
    const configured = JSON.parse(fs.readFileSync(catalog));
    configured.release = '1.0.0';
    write(catalog, JSON.stringify(configured));
    const installedRoot = path.join(run, 'installed-game-copy');
    fs.cpSync(first, installedRoot, {recursive:true});
    const target = data + '/Test.esp';
    write(path.join(installedRoot, target), 'a');
    write(path.join(installedRoot, '.komp/installation.json'), JSON.stringify({profile:'fixed', language:'en',
      version:'1.0.0', files:[{path:target, sha256:sha('a'), original:null}]}));
    mode = 'reverse';
    await windowTest('installed', {catalog, searchRoots:[installedRoot]}, async p => {
      await p.locator('.stronghold[data-native-status="installed"]').waitFor();
      await notice(p, 'current').waitFor();
      assert.doesNotMatch(await notice(p, 'current').innerText(), /Доступна новая версия сборки/);
      assert.match(await notice(p, 'current').innerText(), /Доступна новая версия лаунчера 1\.2\.0/);
    });
    if (process.env.KOMP_TRANSFER_CASES === '1')
      await require('./komp-transfer-cases.cjs')({run, games, first, windowTest, release, exe});
    // A cached predecessor may contain only its authenticated catalog. For a direct
    // Full -> Fixed downgrade the replacement bytes live in the current offline bundle.
    const downgradeArea = path.join(run,'downgrade-games');
    const downgradeGame = path.join(downgradeArea,'copy');
    fs.cpSync(first,downgradeGame,{recursive:true});
    const modesFile = data+'/Mode.esp';
    const versions = {release:'1.0.0',executableSha256:sha('first'),gameVersion:'1.512.105.0',gameBuild:'237883',
      stockPlugins:[], profiles:['fixed','full'].map(id=>({id,language:'en',artifacts:[id],plugins:[]})),
      artifacts:Object.fromEntries(['fixed','full'].map(id=>[id,{path:modesFile,source:id+'.bin',size:id.length,sha256:sha(id),original:null}]))};
    const former = JSON.stringify(versions), priorId = sha(former), label = 'previous-full-to-fixed';
    write(path.join(run,label,'Releases/catalogs',priorId,'catalog.json'),former);
    write(path.join(downgradeGame,modesFile),'full');
    write(path.join(downgradeGame,'.komp/installation.json'),JSON.stringify({profile:'full',language:'en',version:'1.0.0',
      recipeId:priorId,files:[{path:modesFile,sha256:sha('full'),original:null}]}));
    const nextRecipe = path.join(run,'downgrade-catalog.json'), nextBytes = JSON.stringify({...versions,previousRecipe:priorId});
    write(nextRecipe,nextBytes);write(path.join(run,'payload/fixed.bin'),'fixed');
    await windowTest(label,{catalog:nextRecipe,searchRoots:[downgradeGame],applyRoot:downgradeArea},async p=>{
      await p.locator('.stronghold[data-native-status="installed"]').waitFor();
      await p.locator('.stronghold [data-action="install"]').click();
      const dialog=p.getByRole('dialog');
      await dialog.getByRole('button',{name:'Удалить сборку'}).click();
      await dialog.locator('select[name="target"]').selectOption('fixed');
      await dialog.getByRole('button',{name:'Рассчитать план'}).click();
      await p.evaluate(()=>{window.downgraded=false;chrome.webview.addEventListener('message',({data})=>{
        if(data.kind==='applied' && data.target==='fixed')window.downgraded=true;
      });});
      await dialog.getByRole('button',{name:'Применить изменения'}).click();
      await p.waitForFunction(()=>window.downgraded);
      assert.equal(fs.readFileSync(path.join(downgradeGame,modesFile),'utf8'),'fixed');
      assert.equal(JSON.parse(fs.readFileSync(path.join(downgradeGame,'.komp/installation.json'))).recipeId,sha(nextBytes));
    });
    const privateArea = path.join(run, 'private-launch-test');
    const privateGame = path.join(privateArea,'game');
    fs.cpSync(first, privateGame, {recursive:true});
    const obse = 'OblivionRemastered/Binaries/Win64/obse64_loader.exe';
    const obseCatalog = path.join(run,'private-launch.json');
    const profile = {id:'full',language:'en',artifacts:['loader'],plugins:[],launch:'obse'};
    write(obseCatalog, JSON.stringify({...configured, profiles:[profile], artifacts:{
      loader:{path:obse,source:'loader',size:6,sha256:sha('loader')}
    }}));
    write(path.join(privateGame,obse),'loader');
    write(path.join(privateGame,'.komp/installation.json'), JSON.stringify({profile:'full',language:'en',
      version:configured.release,files:[{path:obse,sha256:sha('loader'),original:null}]}));
    const privateUser = path.join(run,'isolated-save-target');
    await windowTest('obse-private-saves',{catalog:obseCatalog,searchRoots:[privateGame],
      applyRoot:privateArea,gameUserDirectory:privateUser},async p=>{
      await p.locator('.stronghold[data-native-status="installed"]').waitFor();
      await p.getByRole('button',{name:'Играть',exact:true}).click();
      await p.getByRole('dialog').getByText(/OBSE64 0\.2\.2/).waitFor();
      assert.equal(fs.existsSync(privateUser), false);
    });
    assert.deepEqual(snapshot(), before);
    write(path.join(run, 'result.json'), JSON.stringify({log, verdict:'pass'}, null, 2));
    console.log('PASS release discovery, retries, offline local catalog and game hashes', run);
  } finally { unblock(); await close(server); }
}
main().catch(e => { console.error(e); process.exitCode = 1; });
