// The page of a release as a stranger sees it, without a login: node testcases/tools/komp_page_look.cjs <address> <folder for the stills> [draft]
//   every picture has come and has a size · each language button leads to a heading of its own language · stills of the whole page, one per screen
//   With the address of docs/releases/<version>.md it reads the notes as GitHub renders them, with the address of a release the page of the release itself.
//   A draft is not seen without a login: its text is the file, so look at the file after the step merge.
// Exit 1 on the first thing that is missing. [NOT-TESTED]
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('../../../KUIPS/node_modules/playwright');

(async () => {
  const [address, folder] = process.argv.slice(2);
  if (!address || !folder) { console.error('usage: komp_page_look.cjs <address> <folder>'); process.exit(2); }
  fs.mkdirSync(folder, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const bad = [];
  const say = (ok, ...text) => { console.log(ok ? 'PASS' : 'FAIL', ...text); if (!ok) bad.push(text.join(' ')); };
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 1400 } });
    const answer = await page.goto(address, { waitUntil: 'domcontentloaded', timeout: 60000 });
    say(answer.ok(), 'the page answers', answer.status(), await page.title());
    await page.locator('.markdown-body').first().waitFor({ timeout: 30000 });
    // GitHub loads its pictures when they come near the screen.
    const height = await page.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < height; y += 900) { await page.evaluate((to) => window.scrollTo(0, to), y); await page.waitForTimeout(350); }
    await page.waitForFunction(() => [...document.querySelectorAll('.markdown-body img')].every((i) => i.complete), null, { timeout: 60000 }).catch(() => {});
    const pictures = await page.evaluate(() => [...document.querySelectorAll('.markdown-body img')].map((i) => ({ alt: i.alt.slice(0, 70), src: i.src.slice(-60), w: i.naturalWidth, h: i.naturalHeight, shown: i.getBoundingClientRect().width })));
    const empty = pictures.filter((i) => !i.w || i.shown < 20);
    say(pictures.length > 0 && !empty.length, `${pictures.length} pictures, all have come`, empty.length ? JSON.stringify(empty) : '');
    for (const [button, wanted] of [['Русский', /Русский/], ['English', /English/]]) {
      const link = page.locator('.markdown-body a', { has: page.locator(`img[alt="${button}"]`) }).first();
      const href = await link.getAttribute('href');
      const other = await browser.newPage({ viewport: { width: 1280, height: 900 } });
      const there = await other.goto(new URL(href, address).href, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await other.locator('.markdown-body h2').first().waitFor({ timeout: 30000 }).catch(() => {});
      // The heading the address names has to stand in the window. The pictures above it come later and push it away, and GitHub scrolls back behind the
      // last of them, at second five on a page of 85 pictures, 2 January 2027. So it is asked each second and has to stand there twice, 15 s at most.
      let seen = [], steady = 0, second = 0;
      for (; second < 15 && steady < 2; second += 1) {
        await other.waitForTimeout(1000);
        seen = await other.evaluate(() => [...document.querySelectorAll('.markdown-body img')].every((i) => i.complete)
          ? [...document.querySelectorAll('.markdown-body h2')].map((h) => ({ text: h.textContent.trim(), top: h.getBoundingClientRect().top })).filter((h) => h.top > -50 && h.top < 700).map((h) => h.text) : []);
        steady = seen.some((t) => wanted.test(t)) ? steady + 1 : 0;
      }
      say(there.ok() && steady === 2, `the button «${button}»`, there.status(), decodeURI(href).slice(-40), `second ${second}, headings in the window:`, seen.join(' · ') || 'none');
      await other.screenshot({ path: path.join(folder, `button_${button === 'English' ? 'en' : 'ru'}.jpg`), type: 'jpeg', quality: 80 });
      await other.close();
    }
    const box = await page.locator('.markdown-body').first().boundingBox();
    const top = await page.evaluate(() => window.scrollY);
    for (let y = Math.max(0, box.y + top), n = 1; y < box.y + top + box.height && n < 20; y += 1300, n += 1) {
      await page.evaluate((to) => window.scrollTo(0, to), y);
      await page.waitForTimeout(500);
      await page.screenshot({ path: path.join(folder, `screen_${String(n).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 80 });
    }
    console.log('stills in', folder);
  } finally { await browser.close(); }
  if (bad.length) process.exit(1);
})().catch((e) => { console.error('FAIL', e.message); process.exit(1); });
