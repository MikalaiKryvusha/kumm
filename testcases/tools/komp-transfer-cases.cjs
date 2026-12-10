const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { createHash, randomBytes } = require('node:crypto');
const { setTimeout: delay } = require('node:timers/promises');

module.exports = async function transfers({ run, games, first, windowTest, release }) {
  const hash = data => createHash('sha256').update(data).digest('hex');
  const input = path.join(run, 'download-input');
  const payload = path.join(input, 'payload');
  fs.mkdirSync(payload, { recursive:true });
  const tar = path.join(process.env.SystemRoot, 'System32/tar.exe');
  const marker = randomBytes(1300000);
  const community = Buffer.from('archive from author');
  fs.writeFileSync(path.join(input,'Author.esp'), community);
  const original = path.join(input,'upstream.zip');
  execFileSync(tar,['-acf',original,'-C',input,'Author.esp'],{ windowsHide:true });
  const archive = fs.readFileSync(original);
  const data = 'OblivionRemastered/Content/Dev/ObvData/Data/';
  const catalog = { release:'2.0.0', executableSha256:hash('first'), gameVersion:'1.512.105.0', gameBuild:'237883',
    requiredFiles:[data+'AltarDeluxe.esp'], stockPlugins:['Oblivion.esm'],
    artifacts:{base:{path:data+'KompTest.esp',source:'base.bin',size:marker.length,sha256:hash(marker),original:null},
      author:{path:data+'Author.esp',source:'vendor/author.zip',entry:'Author.esp',size:community.length,sha256:hash(community),original:null}},
    profiles:[{id:'fixed',language:'en',artifacts:['base','author'],plugins:['Oblivion.esm']}],
    archives:{'vendor/author.zip':{title:'Патч автора',size:archive.length,sha256:hash(archive),url:'https://example.invalid/author'}} };
  fs.writeFileSync(path.join(payload,'base.bin'), marker);
  fs.writeFileSync(path.join(input,'catalog.json'), JSON.stringify(catalog));
  const zipped = path.join(input,'pack.zip');
  execFileSync(tar,['-acf',zipped,'-C',input,'catalog.json','payload/base.bin'],{windowsHide:true});
  const bytes = fs.readFileSync(zipped);
  const listing = release('2.0.0','first');
  listing.assets[0].size = bytes.length;
  listing.assets[0].digest = 'sha256:'+hash(bytes);
  const updatedCatalog = JSON.parse(JSON.stringify(catalog));
  updatedCatalog.release = '2.1.0';
  updatedCatalog.archives['vendor/author.zip'].downloadUrl = 'https://example.invalid/author.zip';
  const revised = Buffer.from('second version of the KOMP test file');
  updatedCatalog.artifacts.base.size = revised.length;
  updatedCatalog.artifacts.base.sha256 = hash(revised);
  fs.writeFileSync(path.join(payload,'base.bin'), revised);
  fs.writeFileSync(path.join(input,'catalog.json'), JSON.stringify(updatedCatalog));
  const newer = path.join(input,'new-pack.zip');
  execFileSync(tar,['-acf',newer,'-C',input,'catalog.json','payload/base.bin'],{windowsHide:true});
  const newBytes = fs.readFileSync(newer);
  const newListing = release('2.1.0','first');
  newListing.assets[0].size = newBytes.length;
  newListing.assets[0].digest = 'sha256:'+hash(newBytes);
  let latest = listing;
  let feedOffline = false;
  const ranges = [];
  let serve = 'cut';
  const server = http.createServer(async (req,res) => {
    if (req.url.startsWith('/releases?')) {
      if (feedOffline) {res.writeHead(503).end(); return;}
      res.end(JSON.stringify([latest])); return;
    }
    if (req.url === '/author.zip') { ranges.push(['author',0]); res.end(archive); return; }
    if (req.url.endsWith('/KOMP-Pack-2.1.0.zip')) { ranges.push(['update',0]); res.end(newBytes); return; }
    if (!req.url.endsWith('/KOMP-Pack-2.0.0.zip')) { res.writeHead(404).end(); return; }
    const offset = Number((/^bytes=(\d+)-$/.exec(req.headers.range ?? '') || [])[1] ?? 0);
    ranges.push([serve, offset]);
    if (serve === '416' && offset) { res.writeHead(416).end(); return; }
    const start = serve === '200' ? 0 : offset;
    const headers = { 'Content-Length':bytes.length-start };
    if (start) headers['Content-Range'] = `bytes ${start}-${bytes.length-1}/${bytes.length}`;
    res.writeHead(start ? 206 : 200, headers);
    if (serve === 'cut' || serve === 'pause') {
      res.write(bytes.subarray(start,start+65536));
      if (serve === 'cut') { await delay(400); res.destroy(); }
      return;
    }
    const content = Buffer.from(bytes.subarray(start));
    if (serve === 'corrupt') content[0] ^= 1;
    res.end(content);
  });
  await new Promise(resolve => server.listen(0,'127.0.0.1',resolve));
  const feed = 'http://127.0.0.1:'+server.address().port+'/releases';
  const wrong = path.join(input,'wrong.zip');
  fs.writeFileSync(wrong, Buffer.alloc(archive.length));
  const options = { feed, inspectPlans:true, applyRoot:games, importFiles:[wrong,original] };
  try {
    for (const behavior of ['206','200','416','corrupt','pause']) {
      serve = behavior === 'pause' ? 'pause' : 'cut';
      const startCount = ranges.length;
      await windowTest('transfer-'+behavior, options, async p => {
        await p.getByRole('button',{name:'Скачать сборку'}).click();
        await p.getByRole('progressbar').waitFor();
        if (behavior === 'pause') await p.keyboard.press('Escape');
        const resume = p.getByRole('button',{name:'Продолжить загрузку'});
        await resume.waitFor();
        serve = behavior === 'pause' ? '206' : behavior;
        await resume.click();
        if (behavior === 'corrupt') {
          await resume.waitFor();
          assert.ok(!fs.existsSync(path.join(run,'transfer-corrupt/Releases',hash(bytes),'catalog.json')));
          serve='206'; await resume.click();
        }
        await p.getByRole('heading',{name:'Сборка скачана'}).waitFor();
        await p.keyboard.press('Escape');
        assert.ok(ranges.slice(startCount).some(([,offset]) => offset>0) || behavior === 'pause');
        if (behavior==='416') assert.deepEqual(ranges.slice(-2).map(row=>row[1]),[65536,0]);
        assert.ok(!fs.existsSync(path.join(first,data,'KompTest.esp')));
        if (behavior !== '206') return;
        const dialog=p.getByRole('dialog');
        const install=p.locator('.stronghold [data-action="install"]');
        async function plan() {
          await install.click();
          await dialog.getByLabel('Язык сборки').selectOption('en');
          await dialog.locator('form button[type="submit"]').click();
          await dialog.getByRole('heading',{name:'План изменений'}).waitFor();
        }
        await plan();
        await dialog.getByRole('button',{name:'Выбрать архив'}).click();
        await dialog.getByRole('heading',{name:'Проверка установки'}).waitFor();
        await p.keyboard.press('Escape');
        await plan();
        await dialog.getByRole('button',{name:'Выбрать архив'}).click();
        await dialog.getByText('Архив проверен').waitFor();
        await dialog.getByRole('button',{name:'Применить изменения'}).click();
        await dialog.getByRole('heading',{name:'Готово'}).waitFor();
        assert.equal(hash(fs.readFileSync(path.join(first,data,'KompTest.esp'))),hash(marker));
        assert.deepEqual(fs.readFileSync(path.join(first,data,'Author.esp')),community);
        await p.keyboard.press('Escape');
      });
      if (behavior === '206') {
        const label = 'transfer-206';
        const journal = path.join(first,'.komp/installation.json');
        const old = JSON.parse(fs.readFileSync(journal));
        assert.equal(old.launch.entry,'OblivionRemastered.exe');
        assert.ok(old.files.every(f=>f.bytes>=0 && f.writeTime>0));
        const sameVersion = path.join(run,'other-2.0.0.json');
        fs.writeFileSync(sameVersion,JSON.stringify({...catalog, profiles:[{...catalog.profiles[0],id:'full'}]}));
        const originalPath=path.join(first,data,'Author.esp');
        const displaced=path.join(input,'temporarily-missing.esp');
        fs.renameSync(originalPath,displaced);
        try {
          await windowTest(label,{...options,catalog:sameVersion},async p=>{
            await p.locator('.stronghold[data-native-status="incomplete"]').waitFor();
          });
        } finally { fs.renameSync(displaced,originalPath); }
        latest = newListing;
        await windowTest(label,{...options,catalog:sameVersion},async p=>{
          await p.locator('.stronghold[data-native-status="installed"]').waitFor();
          await p.getByRole('button',{name:'Обновить сборку'}).click();
          const dialog=p.getByRole('dialog');
          await dialog.getByRole('heading',{name:'План изменений'}).waitFor();
          const plan=JSON.parse(fs.readFileSync(path.join(run,label,'last-plan.json')));
          assert.equal(plan.release,'2.1.0');
          assert.equal(plan.language,'en');
          assert.equal(plan.target,'fixed');
          assert.equal(plan.operations.find(o=>o.path.endsWith('/Author.esp')).kind,'keep');
          assert.deepEqual(plan.archives,{});
          assert.equal(JSON.parse(fs.readFileSync(journal)).version,'2.0.0');
        });
        const downloads = ranges.length;
        feedOffline = true;
        await windowTest(label,{...options,catalog:sameVersion},async p=>{
          await p.locator('[data-feed="downloaded"]').waitFor();
          await p.getByRole('button',{name:'Обновить сборку'}).click();
          const dialog=p.getByRole('dialog');
          await dialog.getByRole('button',{name:'Применить изменения'}).click();
          await dialog.getByRole('heading',{name:'Готово'}).waitFor();
          assert.equal(JSON.parse(fs.readFileSync(journal)).version,'2.1.0');
          assert.deepEqual(fs.readFileSync(path.join(first,data,'KompTest.esp')),revised);
          await p.keyboard.press('Escape');
          await p.locator('.stronghold [data-action="install"]').click();
          await dialog.getByRole('button',{name:'Удалить сборку'}).click();
          await dialog.locator('form button[type="submit"]').click();
          await dialog.getByRole('button',{name:'Применить изменения'}).click();
          await dialog.getByRole('heading',{name:'Готово'}).waitFor();
        });
        assert.equal(ranges.length, downloads);
        assert.ok(!fs.existsSync(originalPath));
        feedOffline = false;
        latest=listing;
      }
    }
    latest = newListing;
    const incompletePayload = path.join(run, 'missing-owned-payload.json');
    fs.writeFileSync(incompletePayload, JSON.stringify(updatedCatalog));
    for (const [label, config] of [['automatic', {}], ['replace-incomplete-payload',{catalog:incompletePayload}]]) {
    await windowTest(label,{feed,applyRoot:games,...config},async p=>{
      await p.locator('[data-feed="available"]').waitFor();
      const screen=p.locator('.stronghold');
      const dialog=p.getByRole('dialog');
      const primary=screen.locator('[data-action="install"]');
      await primary.click();
      await dialog.getByRole('button',{name:'Установить сборку',exact:true}).click();
      await screen.locator('.task-progress').waitFor();
      await p.locator('[data-native-status="installed"]').waitFor();
      assert.equal(await dialog.isVisible(),false);
      assert.ok(ranges.some(([request])=>request==='author'));
      assert.deepEqual(fs.readFileSync(path.join(first,data,'Author.esp')),community);
      await primary.click();
      await dialog.getByRole('button',{name:'Удалить сборку'}).click();
      await dialog.locator('form button[type="submit"]').click();
      await dialog.getByRole('button',{name:'Применить изменения'}).click();
      await dialog.getByRole('heading',{name:'Готово'}).waitFor();
    });
    }
    fs.writeFileSync(path.join(run,'transfers.json'),JSON.stringify(ranges,null,2));
    console.log('PASS release transfer, resume, import, ready to clean', run);
  } finally { server.closeAllConnections(); await new Promise(resolve=>server.close(resolve)); }
};
