const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { createHash, randomBytes } = require('node:crypto');
const { setTimeout: delay } = require('node:timers/promises');

module.exports = async function transfers({ run, games, first, windowTest, release, exe }) {
  const hash = data => createHash('sha256').update(data).digest('hex');
  const input = path.join(run, 'download-input');
  const payload = path.join(input, 'payload');
  fs.mkdirSync(payload, { recursive:true });
  const tar = path.join(process.env.SystemRoot, 'System32/tar.exe');
  const marker = randomBytes(1300000);
  const unchanged = randomBytes(1100000);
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
  catalog.artifacts.stable = {path:data+'Stable.esp', source:'stable.bin', size:unchanged.length, sha256:hash(unchanged)};
  catalog.profiles[0].artifacts.push('stable');
  fs.writeFileSync(path.join(payload,'stable.bin'), unchanged);
  fs.writeFileSync(path.join(input,'catalog.json'), JSON.stringify(catalog));
  const zipped = path.join(input,'pack.zip');
  execFileSync(tar,['-acf',zipped,'-C',input,'catalog.json','payload/base.bin','payload/stable.bin'],{windowsHide:true});
  const bytes = fs.readFileSync(zipped);
  const listing = release('2.0.0','first');
  listing.assets[0].size = bytes.length;
  listing.assets[0].digest = 'sha256:'+hash(bytes);
  const updatedCatalog = JSON.parse(JSON.stringify(catalog));
  updatedCatalog.release = '2.1.0';
  updatedCatalog.archives['vendor/author.zip'].downloadUrl = 'https://example.invalid/author.zip';
  const revised = randomBytes(2050000);
  updatedCatalog.artifacts.base.size = revised.length;
  updatedCatalog.artifacts.base.sha256 = hash(revised);
  fs.writeFileSync(path.join(payload,'base.bin'), revised);
  fs.writeFileSync(path.join(input,'catalog.json'), JSON.stringify(updatedCatalog));
  const newer = path.join(input,'new-pack.zip');
  execFileSync(tar,['-acf',newer,'-C',input,'catalog.json','payload/base.bin','payload/stable.bin'],{windowsHide:true});
  const newBytes = fs.readFileSync(newer);
  const newListing = release('2.1.0','first');
  newListing.assets[0].size = newBytes.length;
  newListing.assets[0].digest = 'sha256:'+hash(newBytes);
  const deltaInput = path.join(run, 'Krinik_Oblivion_2_1_0');
  const deltaOutput = path.join(run, 'release-files');
  fs.mkdirSync(deltaInput);
  fs.copyFileSync(path.join(input,'catalog.json'), path.join(deltaInput,'catalog.json'));
  fs.cpSync(payload, path.join(deltaInput,'payload'), {recursive:true});
  execFileSync('python', ['-I', path.resolve(__dirname,'../../../KrinikOblivionModPack/pack/make_manifest.py'),
    deltaInput, '--tag','v2.1.0','--version','2.1.0','--part-size','1500000','--out',deltaOutput]);
  const perFile = structuredClone(newListing);
  const deltaRequests = [];
  let interruptUnit = false;
  let corruptUnit = null;
  let corruptResponses = 0;
  for (const name of fs.readdirSync(deltaOutput)) {
    const bytes = fs.readFileSync(path.join(deltaOutput,name));
    perFile.assets.push({name, size:bytes.length, digest:'sha256:'+hash(bytes),
      browser_download_url:new URL(name, newListing.assets[0].browser_download_url).href});
  }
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
    if (latest === perFile) {
      const name = path.posix.basename(req.url);
      deltaRequests.push(name);
      if (perFile.assets.slice(1).some(a => a.name === name)) {
        if (interruptUnit && name.endsWith('.p1')) { interruptUnit = false; res.writeHead(503).end(); return; }
        const bytes = fs.readFileSync(path.join(deltaOutput,name));
        if (name === corruptUnit && corruptResponses > 0) { corruptResponses--; bytes[0] ^= 1; }
        res.end(bytes); return;
      }
    }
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
        const expanded = path.join(run,'same-release-with-full.json');
        fs.writeFileSync(expanded,JSON.stringify({...catalog, fixedBaseRecipe:old.recipeId,
          profiles:[...catalog.profiles,{...catalog.profiles[0],id:'full'}]}));
        await windowTest(label,{...options,catalog:expanded},async p=>{
          await p.locator('.stronghold[data-native-status="installed"]').waitFor();
          await p.locator('.stronghold [data-action="install"]').click();
          assert.ok(await p.getByRole('dialog').getByRole('radio',{name:/^Полная сборка/}).isEnabled());
        });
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
        latest = perFile;
        await windowTest(label,{...options,catalog:sameVersion},async p=>{
          await p.locator('.stronghold[data-native-status="installed"]').waitFor();
          await p.evaluate(() => {
            window.transferSamples = [];
            chrome.webview.addEventListener('message', ({data}) => {
              if (data.kind === 'transfer') window.transferSamples.push(data.value);
            });
          });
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
          const manifest = JSON.parse(fs.readFileSync(path.join(deltaOutput,'manifest.json')));
          const expected = ['manifest.json',manifest.groups[0].asset,
            ...manifest.files.find(e=>e.path==='payload/base.bin').parts.map(part=>part.asset)];
          const samples = await p.evaluate(() => window.transferSamples);
          const total = expected.slice(1).reduce((sum,name) => sum + fs.statSync(path.join(deltaOutput,name)).size,0);
          assert.ok(samples.length > 1 && samples.every(t => t.total === total));
          assert.ok(samples.every((t,i) => i === 0 || (t.elapsed >= samples[i-1].elapsed && t.done >= samples[i-1].done)));
          assert.equal(samples.at(-1).done,total);
          assert.deepEqual([...deltaRequests].sort(),expected.sort());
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
          assert.deepEqual(fs.readFileSync(path.join(first,data,'Stable.esp')),unchanged);
          assert.equal(deltaRequests.length,4);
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
    latest = perFile;
    const cachedLabel = 'manifest-with-local-zip';
    const cache = path.join(run, cachedLabel, 'Releases', hash(newBytes));
    fs.mkdirSync(cache, {recursive:true});
    fs.writeFileSync(path.join(cache, 'pack.zip'), newBytes);
    const beforeLocal = deltaRequests.length;
    await windowTest(cachedLabel, options, async p => {
      await p.getByRole('button',{name:'Скачать сборку'}).click();
      await p.getByRole('heading',{name:'Сборка скачана'}).waitFor();
      assert.equal(deltaRequests.length, beforeLocal, 'verified full ZIP in cache saves every network request');
    });
    const beforeFresh = deltaRequests.length;
    await windowTest('manifest-first-install', options, async p => {
      await p.getByRole('button',{name:'Скачать сборку'}).click();
      await p.getByRole('heading',{name:'Сборка скачана'}).waitFor();
      assert.deepEqual(deltaRequests.slice(beforeFresh).sort(), fs.readdirSync(deltaOutput).sort());
    });
    corruptUnit = fs.readdirSync(deltaOutput).find(name => name.endsWith('.p1'));
    for (const corruptions of [1, 2]) {
      corruptResponses = corruptions;
      const start = deltaRequests.length;
      await windowTest('manifest-corrupt-' + corruptions, options, async p => {
        await p.getByRole('button',{name:'Скачать сборку'}).click();
        await p.getByRole('heading',{name:corruptions === 1 ? 'Сборка скачана' : 'Загрузка остановлена'}).waitFor();
        const observed = deltaRequests.slice(start);
        assert.equal(observed.filter(name => name === corruptUnit).length, 2);
        const others = observed.filter(name => name !== corruptUnit);
        assert.equal(new Set(others).size, others.length);
      });
    }
    corruptUnit = null;
    interruptUnit = true;
    await windowTest('install-after-retry',{feed,applyRoot:games},async p => {
      await p.locator('[data-feed="available"]').waitFor();
      await p.locator('.stronghold [data-action="install"]').click();
      await p.getByRole('button',{name:'Продолжить загрузку'}).click();
      await p.getByRole('dialog').getByRole('button',{name:'Установить сборку',exact:true}).waitFor();
    });
    const portable = path.join(run, 'portable-launcher');
    if (fs.existsSync(path.join(path.dirname(exe),'Komp.Launcher.dll'))) {
      fs.cpSync(path.dirname(exe), portable, {recursive:true});
    } else {
      fs.mkdirSync(portable);
      fs.copyFileSync(exe,path.join(portable,path.basename(exe)));
    }
    fs.copyFileSync(newer, path.join(portable, 'KOMP-Pack-2.1.0.zip'));
    const vendor = path.join(portable, 'payload/vendor');
    fs.mkdirSync(vendor, {recursive:true});
    fs.copyFileSync(original, path.join(vendor,'author.zip'));
    const beforePortable = [...ranges, ...deltaRequests].length;
    await windowTest('zip-beside-launcher',{feed,applyRoot:games},async p => {
      await p.locator('[data-feed="available"]').waitFor();
      const primary = p.locator('.stronghold [data-action="install"]');
      const dialog = p.getByRole('dialog');
      await primary.click();
      await dialog.getByRole('button',{name:'Установить сборку',exact:true}).click();
      await p.locator('[data-native-status="installed"]').waitFor();
      assert.deepEqual(fs.readFileSync(path.join(first,data,'KompTest.esp')),revised);
      assert.equal(ranges.length + deltaRequests.length, beforePortable);
      await primary.click();
      await dialog.getByRole('button',{name:'Удалить сборку'}).click();
      await dialog.locator('form button[type="submit"]').click();
      await dialog.getByRole('button',{name:'Применить изменения'}).click();
      await dialog.getByRole('heading',{name:'Готово'}).waitFor();
    },path.join(portable,path.basename(exe)));
    fs.writeFileSync(path.join(run,'transfers.json'),JSON.stringify(ranges,null,2));
    fs.writeFileSync(path.join(run,'delta-requests.json'),JSON.stringify(deltaRequests,null,2));
    console.log('PASS release transfer, resume, import, ready to clean', run);
  } finally { server.closeAllConnections(); await new Promise(resolve=>server.close(resolve)); }
};
