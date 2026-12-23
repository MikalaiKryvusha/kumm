// All charts of stealth on one sheet, two columns and three rows, Russian and English apart, for the notes, the guide and the README.
//
//   node stealth_sheet.cjs <index.html of stealth_page.py> <out folder>
//
// Writes stealth_sheet_{ru,en}.webp, lossless. The charts are the small cards of the page (?small), so the numbers have one source with
// stealth_pictures.cjs. A word that leaves its card or lies on another one stops the run.
'use strict'
const { createRequire } = require('node:module')
const { execFileSync } = require('node:child_process')
const fs = require('node:fs')
const path = require('node:path')
const { pathToFileURL } = require('node:url')

const [page, out] = process.argv.slice(2)
if (!page || !out) { console.error('stealth_sheet.cjs <index.html> <out folder>'); process.exit(2) }
const CELLS = ['picture=worth', 'picture=skills', 'picture=blow', 'picture=spell', 'picture=bars&sight=1', 'picture=bars&sight=0']
const WORDS = {
  ru: ['Скрытность: обычная игра и KrinikOblivionStealth', 'обычная игра', 'с модом'],
  en: ['Stealth: the original game and KrinikOblivionStealth', 'original game', 'with the mod'],
}

async function main() {
  const { chromium } = createRequire(path.join(process.env.KUIPS_ROOT || 'D:/work/ai_sandbox/KUIPS', 'package.json'))('playwright')
  const browser = await chromium.launch({ executablePath: path.join(process.env.ProgramFiles, 'Google/Chrome/Application/chrome.exe') })
  try {
    const tab = await browser.newPage({ viewport: { width: 1060, height: 900 }, deviceScaleFactor: 2, colorScheme: 'light' })
    for (const lang of ['ru', 'en']) {
      const shots = []
      let colors
      for (const query of CELLS) {
        await tab.goto(pathToFileURL(path.resolve(page)).href + '?theme=light&small&lang=' + lang + '&' + query)
        const card = tab.locator('.shown')
        const bad = await card.evaluate(root => {
          const edge = root.getBoundingClientRect(), own = [...root.querySelectorAll('svg text')].map(t => [t.textContent, t.getBoundingClientRect()])
          return own.filter(([, a], i) => a.left < edge.left || a.right > edge.right ||
            own.some(([, b], k) => k > i && a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 3 && b.top < a.bottom - 3)).map(([word]) => word)
        })
        if (bad.length) throw new Error(query + ' ' + lang + ': ' + bad.join(' | '))
        colors = await card.evaluate(root => ['--game', '--mod', '--text-primary', '--text-secondary'].map(n => getComputedStyle(root).getPropertyValue(n).trim()))
        if (colors.some(c => !c)) throw new Error('a color of the page has no value: ' + colors)
        shots.push((await card.screenshot({ omitBackground: true })).toString('base64'))
      }
      const [title, game, mod] = WORDS[lang], [blue, orange, ink, grey] = colors
      const line = (color, word) => `<span><i style="background:${color}"></i>${word}</span>`
      await tab.setContent(`<style>body{margin:0;font-family:'Segoe UI',sans-serif}
        #s{width:1000px;padding:22px 20px 20px;background:#f6f6f4;border-radius:14px} h1{font-size:24px;margin:0 0 8px 4px;color:${ink}}
        p{margin:0 0 14px 4px;font-size:16px;color:${grey};display:flex;gap:26px} i{display:inline-block;width:22px;height:4px;border-radius:2px;margin-right:8px;vertical-align:4px}
        div div{display:grid;grid-template-columns:1fr 1fr;gap:14px} img{width:100%;display:block}</style>
        <div id="s"><h1>${title}</h1><p>${line(blue, game)}${line(orange, mod)}</p><div>${shots.map(s => `<img src="data:image/png;base64,${s}">`).join('')}</div></div>`)
      await tab.evaluate(() => Promise.all([...document.images].map(i => i.decode())))
      const png = path.join(out, `stealth_sheet_${lang}.png`), webp = png.replace(/png$/, 'webp')
      await tab.locator('#s').screenshot({ path: png, omitBackground: true })
      execFileSync('magick', [png, '-define', 'webp:lossless=true', webp])
      fs.unlinkSync(png)
      console.log(webp, fs.statSync(webp).size, 'bytes')
    }
  } finally {
    await browser.close()
  }
}
main().catch(e => { console.error(e); process.exitCode = 1 })
