// node testcases/tools/komp-self-update.cjs <0.1.0 published EXE> <0.1.1 published EXE>
const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { spawn, execFileSync } = require('node:child_process');
const { createHash } = require('node:crypto');
const { setTimeout: delay } = require('node:timers/promises');
const { chromium } = require('../../../KUIPS/node_modules/playwright');

const name = 'KrinikOblivion_0.1.0.exe';
const nextName = 'KrinikOblivion_0.1.1.exe';
const asset = 'KOMP-Launcher-0.1.1-win-x64.zip';
const tag = 'launcher-v0.1.1';
const assetPath = '/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download/' + tag + '/' + asset;
const sha = bytes => createHash('sha256').update(bytes).digest('hex');
const hashFile = file => sha(fs.readFileSync(file));
const listen = server => new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
const close = server => new Promise(resolve => server.close(resolve));

async function until(description, read, timeout = 45000) {
  const end = Date.now() + timeout;
  do {
    const result = await read();
    if (result) return result;
    await delay(150);
  } while (Date.now() < end);
  throw new Error('Timed out waiting for ' + description);
}

function makeZip(run, label, bytes) {
  const folder = path.join(run, label);
  fs.mkdirSync(folder);
  fs.writeFileSync(path.join(folder, nextName), bytes);
  const target = path.join(run, label + '.zip');
  execFileSync(path.join(process.env.SystemRoot, 'System32/tar.exe'),
    ['-acf', target, '-C', folder, nextName], { windowsHide: true });
  const zip = fs.readFileSync(target);
  fs.unlinkSync(path.join(folder, nextName));
  fs.unlinkSync(target);
  return zip;
}

// Scope both lookup and cleanup to the executable copied into this individual case.
function ownedProcesses(directory, stop = false) {
  const query = "$ErrorActionPreference='Stop'\n" +
    "$prefix = [IO.Path]::GetFullPath($env:KOMP_CASE_APP).TrimEnd('\\') + '\\'\n" +
    "Get-CimInstance Win32_Process -Filter \"Name LIKE 'KrinikOblivion%'\" | Where-Object { " +
    "$_.ExecutablePath -and $_.ExecutablePath.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase) } | ForEach-Object { " +
    (stop ? "Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue" : "$_.ProcessId") + ' }';
  const output = execFileSync('powershell.exe', ['-NoProfile', '-NonInteractive', '-Command', query],
    { windowsHide: true, encoding: 'utf8', env: { ...process.env, KOMP_CASE_APP: directory } }).trim();
  return output ? output.split(/\s+/).map(Number) : [];
}

async function runCase(run, mode, oldExe, newExe, zip) {
  const dir = path.join(run, mode);
  const app = path.join(dir, 'application');
  const output = path.join(dir, 'state');
  const liveExe = path.join(app, name);
  fs.mkdirSync(app, { recursive: true });
  fs.mkdirSync(output);
  fs.copyFileSync(oldExe, liveExe);
  if (mode === 'occupied') fs.writeFileSync(path.join(app, nextName), 'keep my existing file');
  const payload = 'local pack payload';
  const catalog = { release: '2.0.0', executableSha256: sha('stand game'), gameVersion: '1.512.105.0',
    gameBuild: '237883', stockPlugins: [], artifacts: { mod: { path: 'OblivionRemastered/Content/Dev/ObvData/Data/Test.esp',
      source: 'Test.esp', size: Buffer.byteLength(payload), sha256: sha(payload) } },
    profiles: [{ id: 'fixed', language: 'en', artifacts: ['mod'], plugins: [] }] };
  const neighbors = { 'catalog.json': JSON.stringify(catalog), 'payload/Test.esp': payload,
    'archives/Author.zip': 'local author archive', 'player-notes.txt': 'keep my notes' };
  for (const [relative, content] of Object.entries(neighbors)) {
    const file = path.join(app, relative);
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, content);
  }
  const requests = [];
  const digest = mode === 'wrong-digest' ? sha('different ZIP') : sha(zip);
  const release = { tag_name: tag, prerelease: false, draft: false, body: '',
    assets: [{ name: asset, size: zip.length, digest: 'sha256:' + digest, browser_download_url: 'https://github.com' + assetPath }] };
  const server = http.createServer((req, res) => {
    const url = new URL(req.url, 'http://localhost');
    requests.push(url.pathname);
    if (url.pathname === '/releases') return res.end(JSON.stringify([release]));
    if (url.pathname !== assetPath) return res.writeHead(404).end();
    res.writeHead(200, { 'Content-Length': zip.length }).end(zip);
  });
  await listen(server);
  let browser, child;
  try {
    const spare = http.createServer();
    await listen(spare);
    const port = spare.address().port;
    await close(spare);
    const endpoint = 'http://127.0.0.1:' + port;
    const config = path.join(dir, 'stand.json');
    fs.writeFileSync(config, JSON.stringify({ output, port, feed: 'http://127.0.0.1:' + server.address().port + '/releases',
      folders: [], searchRoots: [], steamRoot: path.join(dir, 'empty-steam') }));
    child = spawn(liveExe, ['--stand', config], { cwd: app, windowsHide: true, stdio: 'ignore' });
    await new Promise((resolve, reject) => child.once('spawn', resolve).once('error', reject));
    async function visibleVersion(version) {
      if (!browser?.isConnected()) {
        try { browser = await chromium.connectOverCDP(endpoint, { timeout: 1000 }); }
        catch { return; }
      }
      for (const context of browser.contexts()) {
        for (const page of context.pages()) {
          if (!page.url().startsWith('https://komp.test/')) continue;
          const current = await page.locator('.stronghold[data-runtime] .launcher-version span')
            .textContent({ timeout: 300 }).catch(() => null);
          if (current === version) return page;
        }
      }
    }
    const original = await until('native 0.1.0 window', () => visibleVersion('0.1.0'));
    const update = original.getByRole('button', { name: 'Обновить лаунчер', exact: true });
    await update.click({ timeout: 12000 });
    if (mode === 'occupied') {
      await original.getByText('Файл новой версии уже существует:', {exact:false}).waitFor();
      assert.equal(fs.readFileSync(path.join(app,nextName),'utf8'),'keep my existing file');
      assert.equal(hashFile(liveExe),hashFile(oldExe));
      assert.ok(!requests.includes(assetPath));
      console.log('PASS occupied versioned filename preserved');
      return;
    }
    await until('launcher ZIP request', () => requests.includes(assetPath));
    if (mode === 'success') {
      const updated = await until('restarted native 0.1.1 window', () => visibleVersion('0.1.1'));
      await until('original process to exit', () => child.exitCode !== null);
      assert.equal(child.exitCode, 0);
      assert.ok(!fs.existsSync(liveExe));
      assert.equal(hashFile(path.join(app, nextName)), hashFile(newExe));
      const current = ownedProcesses(app);
      assert.equal(current.length, 1, 'one surviving launcher');
      assert.ok(!current.includes(child.pid), 'new process owns the visible window');
      assert.equal(await updated.locator('.stronghold[data-runtime] .pack-version').innerText(), catalog.release);
      await updated.locator('.update-notices[data-feed="empty"]').waitFor({ timeout: 12000 });
      assert.equal(await updated.getByRole('button', { name: 'Обновить лаунчер' }).count(), 0);
      assert.ok(requests.filter(url => url === '/releases').length >= 2, 'new process reused the stand feed');
    } else {
      const dialog = original.locator('dialog[open]');
      await dialog.waitFor({ timeout: 45000 });
      const reason = await dialog.innerText();
      const detail = mode === 'wrong-digest' ? /поврежд|контрольн|совпад|сумм/i : /не подтвердил запуск/i;
      assert.match(reason, detail, 'specific failure shown in the original window');
      assert.ok(!fs.existsSync(path.join(app, nextName)));
      assert.equal(hashFile(liveExe), hashFile(oldExe), 'old executable at original path');
      assert.equal(await visibleVersion('0.1.0'), original, 'original native window remains usable');
      assert.deepEqual(ownedProcesses(app), [child.pid], 'original launcher remains the sole running instance');
    }
    for (const [relative, content] of Object.entries(neighbors))
      assert.equal(fs.readFileSync(path.join(app, relative), 'utf8'), content);
    assert.ok(requests.every(url => url === '/releases' || url === assetPath), 'only launcher feed and asset requested');
    console.log('PASS', mode, 'PID', child.pid, 'HTTP', requests.join(', '));
  } finally {
    try { if (browser?.isConnected()) await browser.close(); }
    finally {
      try { ownedProcesses(app, true); }
      finally {
        if (child?.exitCode === null) child.kill();
        await close(server);
        for (const file of [liveExe, path.join(app, nextName)]) fs.rmSync(file, {force:true});
      }
    }
  }
}

async function main() {
  const args = process.argv.slice(2);
  assert.equal(args.length, 2, 'Usage: node komp-self-update.cjs <0.1.0 published EXE> <0.1.1 published EXE>');
  const [oldExe, newExe] = args.map(arg => fs.realpathSync(arg));
  assert.notEqual(hashFile(oldExe), hashFile(newExe), 'two distinct single-file builds required');
  const work = path.resolve(__dirname, '../../.work/komp-native');
  fs.mkdirSync(work, { recursive: true });
  const run = fs.mkdtempSync(path.join(work, 'self-update-'));
  console.log('Launcher self-update stand:', run);
  const valid = makeZip(run, 'candidate', fs.readFileSync(newExe));
  const invalid = makeZip(run, 'invalid', Buffer.from('This stand executable cannot start.'));
  const wrongVersion = makeZip(run, 'previous-version', fs.readFileSync(oldExe));
  await runCase(run, 'wrong-digest', oldExe, newExe, valid);
  await runCase(run, 'occupied', oldExe, newExe, valid);
  await runCase(run, 'bad-candidate', oldExe, newExe, invalid);
  await runCase(run, 'no-ready', oldExe, newExe, wrongVersion);
  await runCase(run, 'success', oldExe, newExe, valid);
}

main().catch(error => { console.error(error); process.exitCode = 1; });
