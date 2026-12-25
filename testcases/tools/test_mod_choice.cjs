// The page of the choice of mods, walked as the owner walks it, in a headless Chrome: node testcases/tools/test_mod_choice.cjs <folder for the stills>
//   C1 every card stands with its picture · C2 a click is in the file at once · C3 a comment is saved · C4 a reload keeps the answers
//   C5 a page of somebody else cannot write · C6 without the program the page says so and keeps the answers · C7 «Готово» ends the program with 0
// The answers go into <folder>/decision.json, the real decision is never touched.
const fs = require('node:fs');
const path = require('node:path');
const { spawn } = require('node:child_process');
const { chromium } = require('../../../KUIPS/node_modules/playwright');

const root = path.resolve(__dirname, '../..');
const folder = path.resolve(process.argv[2] || path.join(root, '.work/mods42/test'));
const out = path.join(folder, 'decision.json');
fs.mkdirSync(folder, { recursive: true });
if (fs.existsSync(out)) fs.unlinkSync(out);

const start = (port) => new Promise((ready, fail) => {
  const args = ['tools/mod_choice.mjs', 'interviews/assets/063/texts.json', 'interviews/assets/063/mods.json', '--out', out, '--no-open'];
  if (port) args.push('--port', String(port));
  const child = spawn(process.execPath, args, { cwd: root });
  child.ended = new Promise((r) => child.on('exit', r));
  child.stdout.on('data', (d) => { const m = /page (http\S+)/.exec(String(d)); if (m) ready({ child, url: m[1] }); });
  child.stderr.on('data', (d) => fail(new Error(String(d))));
});
const read = () => JSON.parse(fs.readFileSync(out, 'utf8'));
let bad = 0;
const say = (ok, ...text) => { console.log(ok ? 'PASS' : 'FAIL', ...text); if (!ok) bad += 1; };

(async () => {
  let { child, url } = await start();
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
    await page.goto(url);
    const cards = page.locator('article');
    const n = await cards.count();
    for (let i = 0; i < n; i += 4) await cards.nth(i).scrollIntoViewIfNeeded();
    await page.waitForFunction(() => [...document.images].every((i) => i.complete), null, { timeout: 40000 }).catch(() => {});
    const empty = await page.evaluate(() => [...document.images].filter((i) => !i.naturalWidth).map((i) => i.closest('article').dataset.id));
    say(n === 42 && !empty.length, 'C1', n, 'cards, pictures missing:', empty.join(', ') || 'none');

    const first = page.locator('article[data-id="4428"]'), sheep = page.locator('article[data-id="2357"]');
    await first.getByText('Хочу', { exact: true }).click();
    await sheep.getByText('Не хочу', { exact: true }).click();
    await page.waitForFunction(() => document.getElementById('state').textContent === 'Сохранено');
    await page.waitForTimeout(300);
    say(read().choices['4428'].choice === 'want' && read().choices['2357'].choice === 'no' && read().done === false, 'C2 both clicks are in the file');
    await sheep.locator('input[type=text]').fill('только если дешевле "1 мс" <b>');
    await page.locator('#all').fill('порядок подходит');
    await page.waitForTimeout(1200);
    say(read().choices['2357'].comment === 'только если дешевле "1 мс" <b>' && read().comment === 'порядок подходит', 'C3 the comments are in the file');

    await page.reload();
    say(await first.locator('input[value=want]').isChecked() && (await sheep.locator('input[type=text]').inputValue()).includes('<b>') && (await page.locator('#count').textContent()) === 'Хочу: 1 · Не хочу: 1 · Без ответа: 40', 'C4 a reload keeps them:', await page.locator('#count').textContent());

    const foreign = await fetch(url + 'save', { method: 'POST', headers: { origin: 'http://example.com' }, body: '{"choices":{}}' });
    say(foreign.status === 404 && read().choices['4428'].choice === 'want', 'C5 a foreign page is refused', foreign.status);

    await page.evaluate(() => window.scrollTo(0, 0));
    await page.screenshot({ path: path.join(folder, 'top_1080.jpg'), type: 'jpeg', quality: 85 });
    await page.locator('h2').nth(1).scrollIntoViewIfNeeded();
    await page.setViewportSize({ width: 3840, height: 2160 });
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(500);
    await page.screenshot({ path: path.join(folder, 'top_4k.jpg'), type: 'jpeg', quality: 85 });
    await page.setViewportSize({ width: 1920, height: 1080 });

    const port = new URL(url).port;
    child.kill(); await child.ended;
    await page.locator('article[data-id="732"]').getByText('Хочу', { exact: true }).click();
    await page.waitForFunction(() => document.getElementById('state').className === 'bad');
    say(await page.locator('#copy').isVisible() && await page.locator('article[data-id="732"] input[value=want]').isChecked(), 'C6 without the program:', await page.locator('#state').textContent());

    ({ child, url } = await start(port));
    await page.locator('#done').click();
    const code = await Promise.race([child.ended, new Promise((r) => setTimeout(() => r('still runs'), 8000))]);
    say(code === 0 && read().done === true && read().choices['732'].choice === 'want', 'C7 the end: exit', code, '· the click made without the program is saved too');
    say(/записаны/.test(await page.locator('#state').textContent()), 'C7 the page says:', await page.locator('#state').textContent());
  } finally { child.kill(); await browser.close(); }
  console.log(bad ? `RESULT ${bad} FAILED` : 'RESULT ALL PASS', '· stills in', folder);
  process.exit(bad ? 1 : 0);
})().catch((e) => { console.error('FAIL', e.message); process.exit(1); });
