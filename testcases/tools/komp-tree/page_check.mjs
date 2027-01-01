// The page of the places on a phone: every picture loads, both buttons turn, the circle closes.
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
const require = createRequire('file:///D:/work/ai_sandbox/KUMM/package.json');
const { chromium } = require(require.resolve('playwright', { paths: ['D:/work/ai_sandbox/RemoteLLM'] }));
const host = JSON.parse(execFileSync('tailscale', ['status', '--json'], { encoding: 'utf8', maxBuffer: 1 << 26 })).Self.DNSName.replace(/\.$/, '');
const browser = await chromium.launch({ channel: 'chrome' });
const tab = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
const bad = [];
tab.on('response', (r) => { if (r.status() >= 400) bad.push(r.url()); });
await tab.goto(`https://${host}:50991/mesto.html`, { waitUntil: 'networkidle' });
for (const box of await tab.locator('section').all()) {
  const said = async () => (await box.locator('.bar span').innerText()) + ' ' + await box.locator('img').evaluate(async (i) => { await i.decode(); return i.naturalWidth; });
  const first = await said(); const count = +(first.match(/из ([0-9]+)/) ?? [0, 1])[1], seen = [first];
  if (count > 1) {
    for (let i = 1; i < count; i++) { await box.locator('.bar button').last().click(); seen.push(await said()); }
    await box.locator('.bar button').last().click();
    const round = await said();
    await box.locator('.bar button').first().click();
    console.log((await box.locator('h2').innerText()), '|', seen.join(' / '), '| round', round === first, '| back', (await said()) === seen.at(-1));
  } else console.log((await box.locator('h2').innerText()), '|', first);
}
console.log('wide', await tab.evaluate(() => document.documentElement.scrollWidth), 'bad', bad.length);
await tab.screenshot({ path: 'D:/work/ai_sandbox/KUMM/.work/coord62/mesto_top.png' });
await browser.close();
