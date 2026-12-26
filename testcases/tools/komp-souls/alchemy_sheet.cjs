// One sheet about Alchemy without an end, two columns and two rows, Russian and English apart, for the notes, the guide and the README.
//
//   node alchemy_sheet.cjs <out folder>
//
// Writes alchemy_sheet_{ru,en}.webp, lossless. The curves are the law and the chain of KrinikOblivionHeroLeveling 0.1.0, plan 185: strength and
// time = those at 100 x log2(1 + Alchemy / 100), bottle n has the chance Alchemy / n from Alchemy 25 on, the first failure ends it. CHECKED holds
// what the game itself showed, testcases/reports/2026-12-25_komp_brew_rest.md, C5 and C7. A curve that misses one of them stops the run, so does a
// word that leaves its card or lies on another one. The sheet shows our curve alone, [OWNER] 26 December 2026 21:04 Minsk, plan 186, phase 4.
// Look of the sheet: magic_sheet.cjs beside it. [NOT-TESTED]
'use strict'
const { createRequire } = require('node:module')
const { execFileSync } = require('node:child_process')
const fs = require('node:fs')
const path = require('node:path')

const out = process.argv[2]
if (!out) { console.error('alchemy_sheet.cjs <out folder>'); process.exit(2) }

const law = a => Math.log2(1 + a / 100)
// The chance of at least `bottles` bottles out of one brew. Below 25 there is no perk and no second bottle.
const chance = (a, bottles) => { let p = 1; for (let n = 2; n <= bottles; n++) p *= a < 25 ? 0 : Math.min(1, a / n / 100); return p }
const mean = a => { let sum = 1; for (let n = 2; n < 60; n++) sum += chance(a, n); return sum }
// Invisibility lasted 201, 296 and 317 s at 60, 100 and 110. 60 brews on the way from 101 to 105 gave 109 bottles, the chain says 105.5.
const CHECKED = [[Math.round(296 * law(60)), 201], [Math.round(296 * law(100)), 296], [Math.round(296 * law(110)), 317],
  [Math.abs(60 * mean(103) - 109) < 6, true], [mean(24), 1], [Math.round(100 * chance(100, 2)), 50]]
for (const [made, seen] of CHECKED) if (made !== seen) throw new Error('the formula gives ' + made + ', the game showed ' + seen)

const ORANGE = '#eb6834', DARK = '#a83f14', LIGHT = '#f4a27f', INK = '#1a1a19', GREY = '#6b6a66', GRID = '#e4e3df'
const W = 470, H = 330, L = 58, R = 28, T = 84, B = 40, MAX = 400, CAP = 100, LEFT = 94
const WORDS = {
  ru: {
    title: 'Алхимия растёт без предела', lead: 'С каждым очком навыка зелья сильнее, действуют дольше, а бутылок из одной варки больше.',
    n: x => x.toLocaleString('ru-RU').replace(/\u00a0/g, ' '), cap: 'предел обычной игры',
    power: ['Сила и длительность зелья', 'Навык по горизонтали. За 100 % взято зелье на навыке 100.'],
    mean: ['Сколько бутылок выходит из варки', 'В среднем. Навык по горизонтали.'],
    more: ['Шанс получить ещё одну бутылку', 'В процентах. Навык по горизонтали.'], bottle: ['вторая', 'третья', 'четвёртая'],
    heal: ['Сколько здоровья вернёт одно зелье', 'Зелье восстановления здоровья, качество ступки 50.'], skill: 'навык', each: (p, s) => `${p} в секунду, ${s} с`,
  },
  en: {
    title: 'Alchemy grows without a limit', lead: 'Every point makes potions stronger and longer lasting, and one brew fills more bottles.',
    n: x => x.toLocaleString('en-US'), cap: 'limit of the original game',
    power: ['Strength and duration of a potion', 'Skill across. A potion brewed at skill 100 is 100%.'],
    mean: ['Bottles from one brew', 'On average. Skill across.'],
    more: ['Chance of one more bottle', 'In percent. Skill across.'], bottle: ['second', 'third', 'fourth'],
    heal: ['Health restored by one potion', 'A Restore Health potion, mortar of quality 50.'], skill: 'skill', each: (p, s) => `${p} a second for ${s} s`,
  },
}

const text = (x, y, s, more = '') => `<text x="${x}" y="${y}" ${more}>${s}</text>`
const head = ([title, note]) => text(16, 32, title, 'class="h"') + text(16, 58, note, 'class="n"')

// series: [color, function, name, where the name stands, shift to the right, shift down]
function chart(w, words, [yMax, yStep], series, cap) {
  const x = v => L + v / MAX * (W - L - R), y = v => H - B - v / yMax * (H - B - T)
  let s = head(words)
  for (let v = 0; v <= yMax; v += yStep) s += `<line x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}" stroke="${GRID}"/>` + text(L - 10, y(v) + 5, w.n(v), 'class="t" text-anchor="end"')
  for (let v = 0; v <= MAX; v += 100) s += text(x(v), H - B + 24, w.n(v), 'class="t" text-anchor="middle"')
  if (cap) s += `<line x1="${x(CAP)}" x2="${x(CAP)}" y1="${y(0)}" y2="${T}" stroke="${GREY}" stroke-width="1.4" stroke-dasharray="5 5"/>` + text(x(CAP) + 8, T + 12, w.cap, 'class="c"')
  for (const [color, f, name, at, right, down] of series) {
    const points = Array.from({ length: 401 }, (_, i) => i / 400 * MAX).map(v => x(v).toFixed(1) + ',' + y(f(v)).toFixed(1))
    s += `<polyline points="${points.join(' ')}" fill="none" stroke="${color}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>`
    s += `<circle cx="${x(at)}" cy="${y(f(at))}" r="4.6" fill="${color}" stroke="#fff" stroke-width="2"/>` + text(x(at) + right, y(f(at)) + down, name, `class="v" text-anchor="${right < 0 ? 'end' : 'start'}"`)
  }
  return s
}

// Restore Health out of the same herbs with a mortar of 50: 16 points a second for 34 s at 100, plan 185, table of the talk. The bar is the product
// of the two rounded numbers a player reads on the potion.
function heal(w) {
  const skills = [50, 100, 200, 400], total = a => Math.round(16 * law(a)) * Math.round(34 * law(a)), room = W - LEFT - 74
  return head(w.heal) + skills.map((a, i) => {
    const y = 82 + i * 60, long = total(a) / total(400) * room
    return text(LEFT - 12, y + 20, w.skill + ' ' + a, 'class="t" text-anchor="end"') + `<path d="M${LEFT} ${y}h${long - 4}a4 4 0 0 1 4 4v20a4 4 0 0 1 -4 4h${4 - long}z" fill="${ORANGE}"/>` +
      text(LEFT + long + 8, y + 20, w.n(total(a)), 'class="b"') + text(LEFT, y + 45, w.each(Math.round(16 * law(a)), Math.round(34 * law(a))), 'class="s"')
  }).join('')
}

async function main() {
  const { chromium } = createRequire(path.join(process.env.KUIPS_ROOT || 'D:/work/ai_sandbox/KUIPS', 'package.json'))('playwright')
  const browser = await chromium.launch({ executablePath: path.join(process.env.ProgramFiles, 'Google/Chrome/Application/chrome.exe') })
  fs.mkdirSync(out, { recursive: true })
  try {
    const tab = await browser.newPage({ viewport: { width: 1060, height: 900 }, deviceScaleFactor: 2, colorScheme: 'light' })
    for (const lang of ['ru', 'en']) {
      const w = WORDS[lang], tenth = v => v.toLocaleString(lang === 'ru' ? 'ru-RU' : 'en-US', { maximumFractionDigits: 1 })
      const percent = lang === 'ru' ? ' %' : '%'
      const cards = [
        chart(w, w.power, [250, 50], [[ORANGE, a => 100 * law(a), Math.round(100 * law(MAX)) + percent, MAX, -10, -12]], true),
        chart(w, w.mean, [6, 1], [[ORANGE, mean, tenth(mean(MAX)), MAX, -12, 2]], true),
        chart(w, w.more, [100, 25], [[LIGHT, a => 100 * chance(a, 2), w.bottle[0], 120, -10, -6], [ORANGE, a => 100 * chance(a, 3), w.bottle[1], 200, 12, 14], [DARK, a => 100 * chance(a, 4), w.bottle[2], 250, 12, 14]]),
        heal(w)]
      await tab.setContent(`<style>body{margin:0;font-family:'Segoe UI',sans-serif}
        #s{width:1000px;padding:22px 20px 20px;background:#f6f6f4;border-radius:14px} h1{font-size:24px;margin:0 0 8px 4px;color:${INK}}
        p{margin:0 0 14px 4px;font-size:16px;color:${GREY}}
        div div{display:grid;grid-template-columns:1fr 1fr;gap:14px} svg{display:block;width:100%;background:#fff;border:1px solid #e9e8e4;border-radius:12px;box-sizing:border-box}
        .h{font-size:17px;font-weight:600;fill:${INK}} .n,.s{font-size:14px;fill:${GREY}} .t{font-size:14px;fill:${GREY}} .c{font-size:13px;fill:${GREY}}
        .v{font-size:14px;font-weight:600;fill:${INK};paint-order:stroke;stroke:#fff;stroke-width:5px} .b{font-size:16px;font-weight:600;fill:${INK}}</style>
        <div id="s"><h1>${w.title}</h1><p>${w.lead}</p><div>${cards.map(c => `<svg viewBox="0 0 ${W} ${H}">${c}</svg>`).join('')}</div></div>`)
      const bad = await tab.evaluate(() => [...document.querySelectorAll('svg')].flatMap(root => {
        const edge = root.getBoundingClientRect(), own = [...root.querySelectorAll('text')].map(t => [t.textContent, t.getBoundingClientRect()])
        return own.filter(([, a], i) => a.left < edge.left + 4 || a.right > edge.right - 4 || a.bottom > edge.bottom ||
          own.some(([, b], k) => k > i && a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 3 && b.top < a.bottom - 3)).map(([word]) => word)
      }))
      if (bad.length) throw new Error(lang + ': ' + bad.join(' | '))
      const png = path.join(out, `alchemy_sheet_${lang}.png`), webp = png.replace(/png$/, 'webp')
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
