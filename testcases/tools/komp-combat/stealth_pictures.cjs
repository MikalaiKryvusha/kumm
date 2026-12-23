// The charts of the page about stealth as pictures for the release notes and the guide, Russian and English apart.
//
//   node stealth_pictures.cjs <index.html of stealth_page.py> <out folder>
//
// Writes stealth_{worth,distance,blow,spell,facing,behind}_{ru,en}.webp, lossless, 1800 wide, on a card with its own background, so it reads on a light and on
// a dark page. The colors and the shape are those of the page Nikolai approved, 23 December 2026 14:41. With rat.json in the page the marks
// of the game come along. Playwright comes from KUIPS (KUIPS_ROOT), the browser is the installed one, no window opens.
'use strict'
const { createRequire } = require('node:module')
const { execFileSync } = require('node:child_process')
const fs = require('node:fs')
const path = require('node:path')
const { pathToFileURL } = require('node:url')

const [page, out] = process.argv.slice(2)
if (!page || !out) { console.error('stealth_pictures.cjs <index.html> <out folder>'); process.exit(2) }
const SHOTS = { worth: 'picture=worth', distance: 'picture=skills', blow: 'picture=blow', spell: 'picture=spell', facing: 'picture=bars&sight=1', behind: 'picture=bars&sight=0' }

async function main() {
  const { chromium } = createRequire(path.join(process.env.KUIPS_ROOT || 'D:/work/ai_sandbox/KUIPS', 'package.json'))('playwright')
  const exe = ['Google/Chrome/Application/chrome.exe'].map(p => path.join(process.env.ProgramFiles || '', p)).find(p => fs.existsSync(p))
  const browser = await chromium.launch({ executablePath: exe })
  fs.mkdirSync(out, { recursive: true })
  try {
    const tab = await browser.newPage({ viewport: { width: 940, height: 900 }, deviceScaleFactor: 2, colorScheme: 'light' })
    const errors = []
    tab.on('pageerror', e => errors.push(String(e)))
    for (const [name, query] of Object.entries(SHOTS))
      for (const lang of ['ru', 'en']) {
        await tab.goto(pathToFileURL(path.resolve(page)).href + '?theme=light&lang=' + lang + '&' + query)
        const card = tab.locator('.shown')
        // No word may leave the card or lie on another one of the same chart.
        const bad = await card.evaluate(root => {
          const edge = root.getBoundingClientRect(), texts = [...root.querySelectorAll('svg')].flatMap(svg => {
            const own = [...svg.querySelectorAll('text')].map(t => [t.textContent, t.getBoundingClientRect()])
            return own.filter(([, a], i) => a.left < edge.left || a.right > edge.right ||
              own.some(([, b], k) => k > i && a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 3 && b.top < a.bottom - 3)).map(([word]) => word)
          })
          if (document.documentElement.lang === 'en' && /[а-яё]/i.test(root.innerText.replace(root.querySelector('details')?.innerText || '', ''))) texts.push('a Russian word')
          return texts
        })
        if (bad.length || errors.length) throw new Error(name + ' ' + lang + ': ' + [...bad, ...errors].join(' | '))
        const png = path.join(out, `stealth_${name}_${lang}.png`), webp = png.replace(/png$/, 'webp')
        await card.screenshot({ path: png, omitBackground: true })
        execFileSync('magick', [png, '-define', 'webp:lossless=true', webp])
        fs.unlinkSync(png)
        console.log(webp, fs.statSync(webp).size, 'bytes')
      }
  } finally {
    await browser.close()
  }
}
main().catch(e => { console.error(e); process.exitCode = 1 })
