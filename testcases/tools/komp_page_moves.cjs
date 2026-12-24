// komp_page_moves.cjs <address> <out folder> <name> [<name> ...]: a public page without a login. Is every named picture loaded, and does it move between two moments?
'use strict'
const { createRequire } = require('node:module')
const crypto = require('node:crypto')
const fs = require('node:fs')
const path = require('node:path')
const { chromium } = createRequire('D:/work/ai_sandbox/KUIPS/package.json')('playwright')
const [url, out, ...names] = process.argv.slice(2)

;(async () => {
  fs.mkdirSync(out, { recursive: true })
  const browser = await chromium.launch({ executablePath: process.env.ProgramFiles + '/Google/Chrome/Application/chrome.exe' })
  try {
    const tab = await browser.newPage({ viewport: { width: 1280, height: 1000 } })
    await tab.goto(url, { waitUntil: 'load', timeout: 45000 })
    for (const name of names) {
      const img = tab.locator(`img[src*="${name}"], img[data-canonical-src*="${name}"]`).first()
      await img.scrollIntoViewIfNeeded({ timeout: 20000 })
      await tab.waitForFunction(e => e.complete && e.naturalWidth > 0, await img.elementHandle(), { timeout: 30000 })
      const seen = []
      for (let i = 0; i < 3; i++) {
        const shot = await img.screenshot({ path: path.join(out, `${name}_${i}.png`) })
        seen.push(crypto.createHash('md5').update(shot).digest('hex').slice(0, 6))
        await tab.waitForTimeout(1500)
      }
      console.log(name, await img.evaluate(e => [e.naturalWidth, e.naturalHeight, e.clientWidth]), new Set(seen).size > 1 ? 'moves' : 'stands')
    }
    const broken = await tab.evaluate(() => [...document.images].filter(i => i.complete && !i.naturalWidth).map(i => i.src))
    console.log('broken pictures', broken.length, broken)
  } finally { await browser.close() }
})().catch(e => { console.error(e.message); process.exitCode = 1 })
