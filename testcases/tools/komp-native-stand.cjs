const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { spawn, execFileSync } = require('node:child_process');
const { createHash } = require('node:crypto');
const { createRequire } = require('node:module');
const net = require('node:net');
const { setTimeout: delay } = require('node:timers/promises');

const kumm = path.resolve(__dirname, '../..');
const exe = process.env.KOMP_STAND_EXE ?? path.resolve(kumm, '../KrinikOblivionModPack/launcher/bin/Debug/net10.0-windows/Komp.Launcher.exe');
const { chromium } = createRequire(path.resolve(kumm, '../KUIPS/package.json'))('playwright');
const archive = path.join(kumm, '.work/komp-native');
fs.mkdirSync(archive, { recursive: true });
const run = fs.mkdtempSync(path.join(archive, 'run-'));
const output = path.join(run, 'runtime');
const data = 'OblivionRemastered/Content/Dev/ObvData/Data';
const shipping = 'OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe';
const plugins = data + '/Plugins.txt';
const base = data + '/KompBase.esp';
const extra = data + '/KompFull.esp';
const voices = data + '/Oblivion - Voices1.bsa';
const text = data + '/RU.fixture';
const yes = fs.readFileSync(exe);
const no = Buffer.from('unsupported executable fixture');
const vanilla = 'Oblivion.esm\n';
const originalVoice = 'fixture-original-voice-archive';
const digest = value => createHash('sha256').update(value).digest('hex');

function write(file, value) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, value);
}

function json(file, data) {
  write(file, JSON.stringify(data, null, 2));
}

const payload = {
  'fixed-order': [plugins, 'Oblivion.esm\nKompBase.esp\n', vanilla],
  'full-order': [plugins, 'Oblivion.esm\nKompBase.esp\nKompFull.esp\n', vanilla],
  base: [base, 'fixture-baseline'],
  full: [extra, 'fixture-full'],
  text: [text, 'fixture-russian-text'],
  voice: [voices, 'fixture-default-russian-voice', originalVoice],
};
const artifacts = Object.fromEntries(Object.entries(payload).map(([id, [target, bytes, original]]) => [
  id, { path: target, source: id + '.fixture', size: Buffer.byteLength(bytes),
    sha256: digest(bytes), original: original ? digest(original) : null },
]));
const payloadRoot = path.join(run, 'payload');
for (const [id, [, bytes]] of Object.entries(payload))
  write(path.join(payloadRoot, artifacts[id].source), bytes);
const sourceZip = 'russian-text.zip';
const packed = path.join(payloadRoot, sourceZip);
execFileSync(path.join(process.env.SystemRoot, 'System32', 'tar.exe'),
  ['-acf', packed, '-C', payloadRoot, artifacts.text.source], { windowsHide: true });
artifacts.text.entry = artifacts.text.source;
fs.unlinkSync(path.join(payloadRoot, artifacts.text.source));
artifacts.text.source = sourceZip;
const archiveBytes = fs.readFileSync(packed);
const archives = { [sourceZip]: { title: 'Russian text fixture', size: archiveBytes.length, sha256: digest(archiveBytes),
  url: 'https://example.invalid/russian-text.zip' } };
const profiles = ['fixed', 'full'].flatMap(id => ['en', 'ru'].map(language => ({
  id, language, voice: language === 'ru' ? 'SynthVoiceRu' : 'original',
  artifacts: [id + '-order', 'base', ...(id === 'full' ? ['full'] : []), ...(language === 'ru' ? ['text', 'voice'] : [])],
  plugins: ['Oblivion.esm', 'KompBase.esp', ...(id === 'full' ? ['KompFull.esp'] : [])],
})));
const catalog = path.join(run, 'catalog.json');
json(catalog, { release: '0.1.0', executableSha256: digest(yes), gameVersion: '1.512.105.0',
  gameBuild: '237883', stockPlugins: ['Oblivion.esm'], archives, artifacts, profiles });

function game(root, executable = yes, installed = null, backup = true) {
  write(path.join(root, 'OblivionRemastered.exe'), executable);
  write(path.join(root, shipping), executable);
  write(path.join(root, plugins), vanilla);
  write(path.join(root, voices), originalVoice);
  write(path.join(root, data, 'External.esp'), 'foreign fixture');
  write(path.join(root, 'FixtureSaves', 'keep.ess'), 'save fixture');
  if (!installed) return root;
  const profile = profiles.find(p => p.id === installed && p.language === 'ru');
  const files = profile.artifacts.map(id => {
    const [target, bytes, original] = payload[id];
    write(path.join(root, target), bytes);
    if (original && (backup || target !== voices)) write(path.join(root, '.komp/originals', target), original);
    return { path: target, sha256: digest(bytes), original: original ? digest(original) : null };
  });
  json(path.join(root, '.komp/installation.json'), { profile: installed, language: 'ru', version: '0.1.0', files });
  return root;
}

const fixtures = path.join(run, 'games');
const steam = path.join(run, 'steam');
const library = path.join(fixtures, 'Steam библиотека');
const pendingLibrary = path.join(fixtures, 'Докачивается');
const known = game(path.join(library, 'steamapps/common/Игра на стенде'));
game(path.join(pendingLibrary, 'steamapps/common/Незаконченная игра'));
for (const [location, name, flags] of [[library, 'Игра на стенде', 4], [pendingLibrary, 'Незаконченная игра', 2]]) {
  write(path.join(location, 'steamapps/appmanifest_2623190.acf'),
    `"AppState" { "installdir" "${name}" "StateFlags" "${flags}" }`);
}
write(path.join(steam, 'config/libraryfolders.vdf'),
  `"libraryfolders" { "0" { "path" ${JSON.stringify(library)} } "1" ${JSON.stringify(pendingLibrary)} }`);
const invalid = path.join(fixtures, 'Папка без игры');
fs.mkdirSync(invalid, { recursive: true });
const unknown = game(path.join(fixtures, 'Неизвестный билд'), no);
const conflict = game(path.join(fixtures, 'Изменённый файл'));
write(path.join(conflict, plugins), 'unknown plugin order');
const directoryConflict = game(path.join(fixtures, 'Папка на месте файла'));
fs.mkdirSync(path.join(directoryConflict, base));
const missingStock = game(path.join(fixtures, 'Потерян штатный файл'));
fs.unlinkSync(path.join(missingStock, voices));
const full = game(path.join(fixtures, 'Полная сборка'), yes, 'full');
const broken = game(path.join(fixtures, 'Без резервной копии'), yes, 'full', false);
const malformed = game(path.join(fixtures, 'Повреждённая запись'), yes, 'full');
const malformedJournal = path.join(malformed, '.komp/installation.json');
const bad = JSON.parse(fs.readFileSync(malformedJournal, 'utf8'));
bad.files[0] = null;
json(malformedJournal, bad);
const lostPlugins = game(path.join(fixtures, 'Нет списка плагинов'), yes, 'full');
fs.unlinkSync(path.join(lostPlugins, plugins));
const fixed = game(path.join(fixtures, 'Пофикшенная ваниль'), yes, 'fixed');

const applyRoot = path.join(run, 'installation');
const fresh = game(path.join(applyRoot, 'Установка и удаление'));
const recovery = game(path.join(applyRoot, 'Прерванная установка'));
const recoveryMissing = game(path.join(applyRoot, 'Восстановление без копии'));
const recoveryCorrupt = game(path.join(applyRoot, 'Восстановление с испорченной копией'));
const damagedRecovery = game(path.join(applyRoot, 'Повреждённое восстановление'));
json(path.join(damagedRecovery, '.komp/transaction/undo.json'), [null]);
const missingHashes = game(path.join(applyRoot, 'Нет контрольных сумм восстановления'));
json(path.join(missingHashes, '.komp/transaction/undo.json'), [{ path: plugins }]);
const outside = game(path.join(run, 'Чужая папка'));

function assertStock(root) {
  assert.equal(fs.readFileSync(path.join(root, plugins), 'utf8'), vanilla);
  assert.equal(fs.readFileSync(path.join(root, voices), 'utf8'), originalVoice);
  assert.equal(fs.readFileSync(path.join(root, data, 'External.esp'), 'utf8'), 'foreign fixture');
  assert.equal(fs.readFileSync(path.join(root, 'FixtureSaves/keep.ess'), 'utf8'), 'save fixture');
  for (const relative of [base, extra, text, '.komp/installation.json', '.komp/transaction'])
    assert.equal(fs.existsSync(path.join(root, relative)), false, relative);
}

function interruptedFixture(root, previous) {
  const work = path.join(root, '.komp/transaction');
  json(path.join(work, 'undo.json'), [
    { path: plugins, before: digest(vanilla), after: artifacts['full-order'].sha256 },
    { path: base, before: null, after: artifacts.base.sha256 },
    { path: extra, before: null, after: artifacts.full.sha256 },
  ]);
  if (previous !== null) write(path.join(work, '0.previous'), previous);
  write(path.join(work, '2.new'), payload.full[1]);
  write(path.join(root, plugins), payload['full-order'][1]);
  write(path.join(root, base), payload.base[1]);
}

function snapshot(root) {
  return fs.readdirSync(root, { withFileTypes: true })
    .sort((a, b) => a.name.localeCompare(b.name))
    .map(entry => [entry.name, entry.isDirectory() ? snapshot(path.join(root, entry.name)) :
      digest(fs.readFileSync(path.join(root, entry.name)))]);
}

async function port() {
  const listener = net.createServer();
  await new Promise(resolve => listener.listen(0, '127.0.0.1', resolve));
  const selected = listener.address().port;
  await new Promise(resolve => listener.close(resolve));
  return selected;
}

async function exitCode(child, label) {
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => { child.kill(); reject(new Error(label + ' did not exit')); }, 5000);
    child.once('exit', code => { clearTimeout(timer); resolve(code); });
    child.once('error', error => { clearTimeout(timer); reject(error); });
  });
}

async function main() {
  const before = snapshot(fixtures);
  const debug = await port();
  const config = path.join(run, 'stand.json');
  const multiple = process.env.KOMP_STAND_MULTI === '1';
  json(config, { catalog, port: debug, output, steamRoot: steam,
    applyRoot,
    dpiUnaware: process.env.KOMP_STAND_DPI_UNAWARE === '1',
    folders: [invalid, unknown, null, known, conflict, directoryConflict, missingStock, full, broken,
      malformed, lostPlugins, fixed, outside, fresh, recovery, recoveryMissing, recoveryCorrupt, damagedRecovery, missingHashes],
    searchRoots: multiple ? [full] : [] });
  const unsafe = path.join(run, 'unsafe-stand.json');
  json(unsafe, { catalog, port: debug, output: path.join(known, 'unsafe'),
    steamRoot: steam, folders: [], searchRoots: [] });
  const guard = spawn(exe, ['--stand', unsafe], { windowsHide: true, stdio: 'ignore' });
  assert.equal(await exitCode(guard, 'Stand output guard'), 1);
  assert.equal(fs.existsSync(path.join(known, 'unsafe')), false);
  const missingRuntime = path.join(run, 'runtime-failure.json');
  const missingOutput = path.join(run, 'runtime-failure');
  const emptyRuntime = path.join(run, 'empty-runtime');
  fs.mkdirSync(emptyRuntime);
  json(missingRuntime, { catalog, port: debug, output: missingOutput,
    runtimeDirectory: emptyRuntime, folders: [], searchRoots: [] });
  const absent = spawn(exe, ['--stand', missingRuntime], { windowsHide: true, stdio: 'ignore' });
  assert.equal(await exitCode(absent, 'Runtime failure probe'), 0);
  assert.ok(fs.statSync(path.join(missingOutput, 'startup-error.txt')).size > 0);
  console.log('PASS missing WebView2 runtime is diagnosed and the stand exits');

  const child = spawn(exe, ['--stand', config], { windowsHide: true, stdio: 'ignore' });
  let browser;
  try {
    const endpoint = `http://127.0.0.1:${debug}`;
    for (let count = 0; count <= 45; count++) {
      const ready = await fetch(endpoint + '/json/version').catch(() => null);
      if (ready?.ok) break;
      if (count === 45 || child.exitCode !== null) {
        const errorPath = path.join(output, 'startup-error.txt');
        throw new Error(fs.existsSync(errorPath) ? fs.readFileSync(errorPath, 'utf8') : 'WebView2 endpoint did not open');
      }
      await delay(350);
    }
    browser = await chromium.connectOverCDP(endpoint);
    const page = browser.contexts()[0]?.pages()[0];
    assert.ok(page, 'native WebView2 page');
    page.setDefaultTimeout(5000);
    const screen = page.locator('.stronghold');
    const select = screen.locator('[data-action="folder"]');
    const action = screen.locator('[data-action="install"]');
    const dialog = page.getByRole('dialog');
    const status = expected => page.locator(`.stronghold[data-native-status="${expected}"]`).waitFor();
    const capture = frame => page.evaluate(frameName => new Promise((resolve, reject) => {
      const bridge = window.chrome.webview;
      const timeout = setTimeout(() => reject(new Error('Native capture timed out')), 5000);
      bridge.addEventListener('message', function listener({ data }) {
        if (data.kind !== 'captured' || data.frame !== frameName) return;
        bridge.removeEventListener('message', listener);
        clearTimeout(timeout);
        resolve();
      });
      bridge.postMessage({ action: 'stand-capture', frame: frameName });
    }), frame);

    if (multiple) {
      const picker = page.getByRole('dialog', { name: 'Выберите копию игры' });
      await picker.waitFor();
      assert.equal(await picker.locator('.native-copies button').count(), 2);
      await picker.getByRole('button', { name: known, exact: true }).click();
    }
    await status('ready');
    assert.match(await screen.locator('.launcher-version').innerText(), /Лаунчер\s+0\.1\.0/);
    assert.equal(await screen.locator('.pack-version').innerText(), '0.1.0');
    assert.match(await screen.locator('.native-version').innerText(), /1\.512\.105\.0.*237883/);
    assert.equal(await screen.locator('.install-status').getAttribute('title'), known);
    await capture('native-home');
    console.log(`PASS automatic Steam search, exclusion of unfinished downloads, output guard${multiple ? ' and choice of two copies' : ''}`);

    await select.click(); await status('invalid'); assert.equal(await action.isEnabled(), false);
    await select.click(); await status('unsupported'); assert.equal(await action.isEnabled(), false);
    await select.click(); await status('unsupported');
    await select.click(); await status('ready');
    console.log('PASS folder picker action: invalid, unknown, cancelled, recognized');

    async function readPlan() {
      await page.getByRole('heading', { name: 'План изменений' }).waitFor();
      const plan = JSON.parse(fs.readFileSync(path.join(output, 'last-plan.json'), 'utf8'));
      await page.keyboard.press('Escape');
      return plan;
    }
    for (const profile of profiles) {
      await action.click();
      assert.equal(await page.evaluate(() => document.activeElement.getAttribute('aria-label')), 'Закрыть');
      await dialog.getByLabel('Язык текста').selectOption(profile.language);
      await dialog.getByRole('radio', { name: profile.id === 'fixed' ? /^Исправленная ваниль/ : /^Полная сборка/ }).check();
      if (profile.id === 'fixed' && profile.language === 'ru')
        await capture('native-install-dialog');
      await dialog.getByRole('button', { name: 'Рассчитать план' }).click();
      if (profile.language === 'ru')
        assert.match(await dialog.innerText(), /SynthVoiceRu/);
      const plan = await readPlan();
      assert.equal(plan.applicable, true);
      assert.equal(plan.target, profile.id);
      assert.equal(plan.language, profile.language);
      assert.deepEqual(plan.plugins, profile.plugins);
      const planned = profile.artifacts.map(id => artifacts[id]);
      assert.deepEqual(plan.operations.map(op => op.path).sort(), planned.map(item => item.path).sort());
      assert.equal(plan.downloadBytes, planned.reduce((size, item) => size + (item.entry ? archives[item.source].size : item.size), 0));
      assert.deepEqual(plan.archives, profile.language === 'ru' ? archives : {});
      assert.deepEqual(plan.foreignPlugins, ['External.esp']);
      assert.equal(plan.operations.find(item => item.path === plugins).kind, 'replace');
    }
    console.log('PASS four profile/locale choices and independent fixture expectations');

    await select.click(); await status('ready');
    await action.click();
    await dialog.getByRole('button', { name: 'Рассчитать план' }).click();
    const blocked = await readPlan();
    assert.equal(blocked.applicable, false);
    assert.equal(blocked.operations.find(op => op.path === plugins).kind, 'conflict');
    for (const blockedPath of [base, voices]) {
      await select.click(); await status('ready');
      await action.click();
      await dialog.getByLabel('Язык текста').selectOption('ru');
      await dialog.getByRole('button', { name: 'Рассчитать план' }).click();
      const plan = await readPlan();
      assert.equal(plan.applicable, false);
      assert.equal(plan.operations.find(op => op.path === blockedPath).kind, 'conflict');
    }
    console.log('PASS modified file, directory at destination, and missing expected original are blocked');

    async function removal(target) {
      await screen.getByRole('button', { name: 'Удалить сборку' }).click();
      await dialog.getByLabel('Состояние после удаления').selectOption(target);
      await dialog.getByRole('button', { name: 'Рассчитать план' }).click();
      return readPlan();
    }
    await select.click(); await status('installed');
    await action.click();
    await dialog.getByLabel('Язык текста').selectOption('en');
    await dialog.getByRole('radio', { name: /^Исправленная ваниль/ }).check();
    await dialog.getByRole('button', { name: 'Рассчитать план' }).click();
    assert.equal((await readPlan()).language, 'en');
    const downgrade = await removal('fixed');
    assert.equal(downgrade.applicable, true);
    assert.equal(downgrade.language, 'ru');
    assert.equal(downgrade.operations.find(op => op.path === base).kind, 'keep');
    assert.equal(downgrade.operations.find(op => op.path === extra).kind, 'remove');
    assert.deepEqual(downgrade.plugins, ['Oblivion.esm', 'KompBase.esp']);

    function checkClean(plan) {
      assert.equal(plan.applicable, true);
      assert.deepEqual(plan.plugins, ['Oblivion.esm']);
      assert.equal(plan.operations.find(op => op.path === plugins).kind, 'restore');
      assert.equal(plan.operations.find(op => op.path === voices).kind, 'restore');
      assert.equal(plan.operations.find(op => op.path === base).kind, 'remove');
    }
    checkClean(await removal('clean'));
    await select.click(); await status('installed');
    assert.equal((await removal('clean')).applicable, false);
    for (const brokenState of [malformed, lostPlugins]) {
      await select.click(); await status('incomplete');
      await page.waitForFunction(root => document.querySelector('.install-status').title === root, brokenState);
      assert.equal(await screen.locator('.install-status').getAttribute('title'), brokenState);
      assert.equal(await action.isEnabled(), false);
    }
    await select.click(); await status('installed');
    checkClean(await removal('clean'));
    console.log('PASS explicit configuration language, three removal transitions, and damaged installation records');

    assert.deepEqual(snapshot(fixtures), before);
    async function setup(profile, language) {
      await action.click();
      await dialog.getByLabel('Язык текста').selectOption(language);
      await dialog.getByRole('radio', { name: profile === 'fixed' ? /^Исправленная ваниль/ : /^Полная сборка/ }).check();
      await dialog.getByRole('button', { name: 'Рассчитать план' }).click();
      await page.getByRole('heading', { name: 'План изменений' }).waitFor();
    }

    async function apply(heading = 'Готово') {
      await dialog.getByRole('button', { name: 'Применить изменения' }).click();
      await page.getByRole('heading', { name: heading }).waitFor();
    }

    await select.click(); await status('ready');
    await setup('fixed', 'en');
    await apply('Проверка установки');
    assert.match(await dialog.innerText(), /только подготовленные копии/);
    await page.keyboard.press('Escape');
    assertStock(outside);
    assert.equal(fs.existsSync(path.join(outside, '.komp')), false);

    await select.click(); await status('ready');
    await setup('full', 'ru');
    const source = path.join(payloadRoot, artifacts.text.source);
    write(source, Buffer.alloc(archiveBytes.length, 0));
    await apply('Проверка установки');
    assert.match(await dialog.innerText(), /контрольная сумма/);
    assertStock(fresh);
    write(source, archiveBytes);
    await page.keyboard.press('Escape');

    await setup('full', 'ru');
    write(path.join(fresh, plugins), 'changed after confirmation');
    await apply('Проверка установки');
    assert.match(await dialog.innerText(), /изменились после расчёта/);
    assert.equal(fs.readFileSync(path.join(fresh, plugins), 'utf8'), 'changed after confirmation');
    write(path.join(fresh, plugins), vanilla);
    await page.keyboard.press('Escape');

    await setup('full', 'ru');
    await apply(); await status('installed');
    assert.match(await dialog.innerText(), /Выберите русский текст в настройках игры/);
    assert.equal(fs.readFileSync(path.join(fresh, plugins), 'utf8'), payload['full-order'][1]);
    assert.equal(fs.readFileSync(path.join(fresh, extra), 'utf8'), payload.full[1]);
    assert.equal(fs.readFileSync(path.join(fresh, voices), 'utf8'), payload.voice[1]);
    await page.keyboard.press('Escape');

    async function confirmRemoval(target) {
      await screen.getByRole('button', { name: 'Удалить сборку' }).click();
      await dialog.getByLabel('Состояние после удаления').selectOption(target);
      await dialog.getByRole('button', { name: 'Рассчитать план' }).click();
      await apply();
      await page.keyboard.press('Escape');
    }
    await confirmRemoval('fixed');
    assert.equal(fs.readFileSync(path.join(fresh, plugins), 'utf8'), payload['fixed-order'][1]);
    assert.equal(fs.existsSync(path.join(fresh, extra)), false);
    assert.equal(fs.readFileSync(path.join(fresh, text), 'utf8'), payload.text[1]);

    await setup('fixed', 'en');
    await apply(); await status('installed');
    assert.match(await dialog.innerText(), /выбран английский текст/);
    assert.equal(fs.readFileSync(path.join(fresh, voices), 'utf8'), originalVoice);
    assert.equal(fs.existsSync(path.join(fresh, text)), false);
    await page.keyboard.press('Escape');
    await confirmRemoval('clean'); await status('ready');
    assertStock(fresh);

    interruptedFixture(recovery, vanilla);
    await select.click(); await status('interrupted');
    await action.click();
    await page.getByRole('heading', { name: 'Готово' }).waitFor();
    assert.match(await dialog.innerText(), /Восстановлено состояние/);
    assertStock(recovery);
    await page.keyboard.press('Escape');
    for (const [fixture, original] of [[recoveryMissing, null], [recoveryCorrupt, 'corrupt backup']]) {
      interruptedFixture(fixture, original);
      await select.click(); await status('interrupted');
      await action.click();
      await page.getByRole('heading', { name: 'Проверка установки' }).waitFor();
      assert.match(await dialog.innerText(), /контрольная сумма/);
      assert.equal(fs.readFileSync(path.join(fixture, plugins), 'utf8'), payload['full-order'][1]);
      assert.equal(fs.existsSync(path.join(fixture, '.komp/transaction/undo.json')), true);
      await page.keyboard.press('Escape');
    }
    for (const [fixture, invalidJournal] of [[damagedRecovery, [null]], [missingHashes, [{ path: plugins }]]]) {
      await select.click(); await status('interrupted');
      await action.click();
      await page.getByRole('heading', { name: 'Проверка установки' }).waitFor();
      assert.match(await dialog.innerText(), /Запись о прерванной установке повреждена/);
      assert.equal(fs.readFileSync(path.join(fixture, plugins), 'utf8'), vanilla);
      assert.deepEqual(JSON.parse(fs.readFileSync(path.join(fixture, '.komp/transaction/undo.json'), 'utf8')), invalidJournal);
      await page.keyboard.press('Escape');
    }
    assert.deepEqual(snapshot(fixtures), before);
    console.log('PASS live apply, profile and language change, clean removal, stale and damaged input refusal, stand boundary and interrupted transaction recovery');
    const native = await screen.evaluate(node => ({ ...node.dataset, width: innerWidth, height: innerHeight, devicePixelRatio }));
    json(path.join(run, 'result.json'), { native, inspectedFixturesUnchanged: true });
    console.log('PASS fixture filesystem unchanged; native evidence:', run, JSON.stringify(native));
  } finally {
    if (browser) await browser.close().catch(() => {});
    if (child.exitCode === null) child.kill();
  }
}

main().catch(error => {
  console.error(run, error);
  process.exitCode = 1;
});
