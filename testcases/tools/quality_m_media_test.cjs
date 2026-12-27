// quality_m R7/R10. Local Git fixture, mocked gh and fully intercepted browser traffic.
// Run from KUMM, with TEMP/TMP pointing to a private scratch folder.
const {execFileSync, spawnSync} = require('node:child_process');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');

const root = fs.mkdtempSync(path.join(os.tmpdir(), 'quality_m_'));
const gate = path.resolve(__dirname, '../../tools/hooks/media-gate.mjs');
const failures = [];
function check(name, passed) {
  console.log(passed ? 'PASS' : 'FAIL', name);
  if (!passed) failures.push(name);
}

function commits() {
  const repo = path.join(root, 'git');
  fs.mkdirSync(repo);
  const git = (...args) => execFileSync('git', args, {cwd: repo, encoding: 'utf8'}).trim();
  git('init', '-q');
  git('config', 'user.name', 'test');
  git('config', 'user.email', 'test@example.invalid');
  git('config', 'commit.gpgsign', 'false');
  git('config', 'core.hooksPath', 'unused');
  fs.mkdirSync(path.join(repo, 'mods'));
  fs.writeFileSync(path.join(repo, 'mods/main.lua'), '1');
  git('add', 'mods/main.lua');
  git('commit', '-qm', 'feat: first', '-m', 'Media: wait, first run');
  const sha = git('rev-parse', '--short', 'HEAD');
  fs.writeFileSync(path.join(repo, 'mods/main.lua'), '2');
  git('add', 'mods/main.lua');
  fs.writeFileSync(path.join(repo, 'sample.webp'), 'test bytes');
  fs.writeFileSync(path.join(repo, 'empty.webp'), '');
  function trial(name, expected, ...lines) {
    fs.writeFileSync(path.join(repo, 'msg'), ['fix: visible', '', ...lines].join('\n'));
    const result = spawnSync(process.execPath, [gate, 'commit-msg', 'msg'], {cwd: repo, encoding: 'utf8'});
    check(name, expected ? result.status === 0 : result.status === 1 && result.stderr.includes('media-gate:'));
  }
  trial('file', true, 'Media: sample.webp');
  trial('missing', false, 'Media: missing.webp');
  trial('empty path', false, 'Media: ');
  trial('directory', false, 'Media: mods');
  trial('empty file', false, 'Media: empty.webp');
  trial('folder as payment', false, 'Media: sample.webp', 'Media-for: ' + sha + ' mods');
  trial('sha in prose', false, 'Media: wait, after ' + sha);
  trial('valid payment plus next debt', true, 'Media-for: ' + sha + ' sample.webp', 'Media: wait, second run');
  trial('reason', true, 'Media: none, pure numeric change');
}

// Two one-pixel frames with distinct palette values. The control stops after the first.
const header = '47494638396101000100800000000000ffffff21ff0b4e45545343415045322e300301000000';
const frame = '21f904000a0000002c0000000001000100000202';
const image = moving => Buffer.from(header + frame + '440100' + (moving ? frame + '4c0100' : '') + '3b', 'hex');
// Lossless 2x2 WebP made from red and green test frames with libwebp_anim.
const webp = Buffer.from('UklGRoQAAABXRUJQVlA4WAoAAAACAAAAAQAAAQAAQU5JTQYAAAD/////AABBTk1GKAAAAAAAAAAAAAEAAAEAAPQBAAJWUDhMDwAAAC8BQAAABxD9j/4HIqL/AQBBTk1GKAAAAAAAAAAAAAEAAAEAAPQBAABWUDhMDwAAAC8BQAAAB9D/iP4HIqL/AQA=', 'base64');

async function drafts() {
  const {chromium} = require(path.resolve('../KUIPS/node_modules/playwright'));
  const browser = await chromium.launch({channel: 'chrome', headless: true, args: ['--disable-background-networking']});
  const code = fs.readFileSync(path.join(__dirname, 'komp_draft_look.cjs'), 'utf8');
  const project = 'MikalaiKryvusha/krinik-oblivion-mod-pack';
  const base = 'https://github.com/' + project + '/blob/main/docs/releases/1.md#';
  const img = (alt, key) => '<img width="40" alt="' + alt + '" src="https://assets.invalid/' + key + '.gif">';
  try {
    for (const [mode, ok] of [['normal', true], ['webp', true], ['still', false], ['one_still', false],
                              ['missing_button', false], ['wrong_target', false]]) {
      const folder = path.join(root, mode);
      const html = ['Русский', 'English'].map((lang, index) =>
        mode === 'missing_button' && index ? '' : '<a href="' + base +
          (mode === 'wrong_target' ? 'english' : lang.toLowerCase()) + '">' + img(lang, 'badge') + '</a>').join('') +
        '<h2>Русский</h2><ul><li>RU</li></ul><p>' + img('ru', 'ru') + '</p>' +
        '<h2>English</h2><ul><li>EN</li></ul><p>' + img('en', 'en') + '</p>';
      async function newPage(options) {
        const page = await browser.newPage({...options, serviceWorkers: 'block'});
        await page.route('**/*', route => {
          const url = new URL(route.request().url());
          if (url.protocol === 'file:') return route.continue();
          if (url.hostname !== 'assets.invalid') return route.abort();
          const animated = mode !== 'still' && url.pathname !== '/badge.gif' &&
            !(mode === 'one_still' && url.pathname === '/en.gif');
          if (animated && mode === 'webp') return route.fulfill({contentType: 'image/webp', body: webp});
          return route.fulfill({contentType: 'image/gif', body: image(animated)});
        });
        return page;
      }
      const load = name => {
        if (name.includes('playwright')) return {chromium: {launch: async () => ({newPage, close: async () => {}})}};
        if (name === 'node:child_process') return {execFileSync: (program, argv) => {
          assert.equal(program, 'gh');
          return JSON.stringify(argv[1].includes('per_page') ? [{id: 1, tag_name: 'v1', draft: true}]
            : {body_html: html, name: 'local'});
        }};
        if (['node:fs', 'node:path'].includes(name)) return require(name);
        throw Error(name);
      };
      let exit;
      const messages = [];
      await vm.runInNewContext(code, {require: load, process: {argv: ['', '', 'v1', folder], exit: n => {exit = n;}},
        fetch: async () => ({status: 200}), URL, Buffer,
        console: {log: (...v) => messages.push(v.join(' ')), error: console.error}});
      check(mode, exit === (ok ? 0 : 1) && (ok || messages.some(m => m.startsWith('FAIL') &&
        m.includes(mode.includes('still') ? 'moving' : 'button'))));
      if (exit !== (ok ? 0 : 1)) console.log(messages.join('\n'));
    }
  } finally { await browser.close(); }
}

(async () => {
  try {
    commits();
    await drafts();
    assert.deepEqual(failures, []);
  } finally {
    fs.rmSync(root, {recursive: true, force: true});
  }
})().catch(err => {console.error(err); process.exitCode = 1;});
