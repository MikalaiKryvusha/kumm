// The page of a DRAFT release as GitHub renders it: node testcases/tools/komp_draft_look.cjs <tag> <folder for the stills>
//   GitHub gives the finished HTML of the text to whoever may see the draft (application/vnd.github.html+json), gh asks for it with its own login.
//   every picture has come and has a size · each language has a multi-frame picture and a button with its own destination · both languages have the same number of points and pictures · every address answers, those that wait for the publication are named
//   stills of the page, one per screen, 1280 wide as a computer and 390 as a phone
// Exit 1 when something is missing. komp_page_look.cjs asks the same of a public page. [NOT-TESTED]
const fs = require('node:fs');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { chromium } = require('../../../KUIPS/node_modules/playwright');

const REPO = 'MikalaiKryvusha/krinik-oblivion-mod-pack';
const [tag, folder] = process.argv.slice(2);
if (!tag || !folder) { console.error('usage: komp_draft_look.cjs <tag> <folder>'); process.exit(2); }
const gh = (...args) => JSON.parse(execFileSync('gh', ['api', ...args], { encoding: 'utf8', maxBuffer: 1 << 28 }));
const bad = [];
const say = (ok, ...text) => { console.log(ok ? 'PASS' : 'FAIL', ...text); if (!ok) bad.push(text.join(' ')); };

// Inspect the bytes Chrome actually received. A file extension or a GIF header cannot prove motion.
async function animated(page, response) {
  if (!response) return false;
  const type = response.headers()['content-type']?.split(';')[0];
  if (!['image/gif', 'image/webp'].includes(type)) return false;
  const bytes = await response.body();
  if (type === 'image/webp' && (bytes.toString('ascii', 12, 16) !== 'VP8X' || !(bytes[20] & 2))) return false;
  return page.evaluate(async ({ type, encoded }) => {
    const data = Uint8Array.from(atob(encoded), c => c.charCodeAt(0));
    const decoder = new ImageDecoder({ type, data, preferAnimation: true });
    try {
      await decoder.tracks.ready;
      return decoder.tracks.selectedTrack.frameCount > 1;
    } finally { decoder.close(); }
  }, { type, encoded: bytes.toString('base64') });
}

(async () => {
  fs.mkdirSync(folder, { recursive: true });
  const found = gh(`repos/${REPO}/releases?per_page=100`).find((r) => r.tag_name === tag);
  say(!!found, `the release ${tag} is there,`, found && found.draft ? 'a draft' : 'public');
  const { body_html: html, name } = gh(`repos/${REPO}/releases/${found.id}`, '-H', 'Accept: application/vnd.github.html+json');
  const file = path.join(folder, 'draft.html');
  fs.writeFileSync(file, `<!doctype html><meta charset="utf-8"><title>${name}</title><style>body{font:16px/1.5 "Segoe UI",sans-serif;max-width:1012px;margin:0 auto;padding:16px;color:#1f2328}img{max-width:100%;height:auto}h2{border-bottom:1px solid #d1d9e0}blockquote{border-left:4px solid #d1d9e0;margin:0;padding:0 16px;color:#59636e}code{background:#eff1f3;padding:2px 5px;border-radius:6px;word-break:break-all}a{color:#0969da}</style><h1>${name}</h1><div class="markdown-body">${html}</div>`);
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  try {
    for (const [device, width] of [['computer', 1280], ['phone', 390]]) {
      const page = await browser.newPage({ viewport: { width, height: 1400 } });
      const images = new Map();
      if (device === 'computer') page.on('response', response => {
        let request = response.request();
        if (request.resourceType() !== 'image' || !response.ok()) return;
        while (request) {
          images.set(request.url(), response);
          request = request.redirectedFrom();
        }
      });
      await page.goto('file:///' + path.resolve(file).replaceAll('\\', '/'), { waitUntil: 'load', timeout: 120000 });
      await page.waitForFunction(() => [...document.querySelectorAll('.markdown-body img')].every((i) => i.complete), null, { timeout: 90000 }).catch(() => {});
      const seen = await page.evaluate(() => {
        const heads = [...document.querySelectorAll('.markdown-body h2')];
        const list = [...document.querySelectorAll('.markdown-body img')].map(i => ({
          alt: i.alt.slice(0, 60), w: i.naturalWidth, shown: Math.round(i.getBoundingClientRect().width),
          src: i.currentSrc, link: i.closest('a')?.href,
          section: heads.filter(h => h.compareDocumentPosition(i) & Node.DOCUMENT_POSITION_FOLLOWING).length - 1,
        }));
        const parts = heads.map((h) => { let points = 0, pictures = 0; for (let e = h.nextElementSibling ?? h.parentElement.nextElementSibling; e && !e.matches('h2') && !e.querySelector(':scope > h2'); e = e.nextElementSibling) { points += e.querySelectorAll('li').length; pictures += e.querySelectorAll('img').length; } return { title: h.textContent.trim(), points, pictures }; });
        return { list, parts, wide: document.documentElement.scrollWidth, links: [...new Set([...document.querySelectorAll('.markdown-body a[href]')].map((a) => a.href))] };
      });
      const empty = seen.list.filter((i) => !i.w || i.shown < 20);
      say(seen.list.length > 0 && !empty.length, device, `${seen.list.length} pictures, all have come`, empty.length ? JSON.stringify(empty) : '');
      say(seen.wide <= width + 1, device, `nothing is wider than the screen, ${seen.wide} of ${width}`);
      for (const language of ['Русский', 'English']) {
        const button = seen.list.find(i => i.section < 0 && i.alt === language);
        const wanted = `https://github.com/${REPO}/blob/main/docs/releases/${tag.slice(1)}.md#${language.toLowerCase()}`;
        say(button?.link && decodeURI(button.link) === wanted && seen.parts.some(p => p.title === language),
          device, 'language button', language, button?.link ?? 'missing');
      }
      if (device === 'computer') {
        const checked = new Map();
        for (const [section, part] of seen.parts.entries()) {
          let moving = false;
          for (const item of seen.list.filter(i => i.section === section)) {
            if (!checked.has(item.src)) checked.set(item.src, await animated(page, images.get(item.src)));
            if (checked.get(item.src)) { moving = true; break; }
          }
          say(moving, 'moving picture in', part.title);
        }
        const [one, two] = seen.parts;
        say(seen.parts.length === 2 && one.points === two.points && one.pictures === two.pictures, 'both languages hold the same', JSON.stringify(seen.parts));
        const waits = [`/blob/main/docs/releases/${tag.slice(1)}.md`, `_${tag.slice(1)}_guide.pdf`];      // both come to main with the publication
        const own = seen.links.filter((u) => u.startsWith('http') && !u.includes('camo.githubusercontent.com'));
        const answers = await Promise.all(own.map((u) => fetch(u, { method: 'HEAD', redirect: 'follow' }).then((r) => [u, r.status], (e) => [u, String(e)])));
        const dead = answers.filter(([u, s]) => s !== 200 && !waits.some((w) => u.includes(w)));
        say(!dead.length, `${own.length} addresses, all answer`, dead.length ? JSON.stringify(dead) : '');
        console.log('WAITS for the publication:', answers.filter(([u, s]) => s !== 200 && waits.some((w) => u.includes(w))).map(([u]) => decodeURIComponent(u)).join(' · ') || 'nothing');
      }
      const height = await page.evaluate(() => document.documentElement.scrollHeight);
      const step = device === 'phone' ? 2800 : 1800;
      for (let y = 0, n = 0; y < height; y += step, n++) {
        await page.screenshot({ path: path.join(folder, `${device}_${String(n).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 80, fullPage: true, clip: { x: 0, y, width, height: Math.min(step, height - y) } });
      }
      await page.close();
    }
  } finally {
    await browser.close();
  }
  console.log(bad.length ? 'RESULT FAILED ' + bad.length : 'RESULT ALL PASS');
  process.exit(bad.length ? 1 : 0);
})();
