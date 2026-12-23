// One sheet about the two altars and the soul gems, two columns and two rows, Russian and English apart, for the notes, the guide and the README.
//
//   node magic_sheet.cjs <out folder>
//
// Writes magic_sheet_{ru,en}.webp, lossless. The curves are the formulas of KrinikOblivionMagicAltars 0.3.0 (counted, feeAt) and
// KrinikOblivionSmartSoulGems 0.5.0 (grandLimit, partOf). The points of CHECKED are what the game itself showed, reports a3, t1 and t2 of
// 23 December 2026 and the wear of the same day. A curve that misses one of them stops the run, so does a word that leaves its card or
// lies on another one. Look of the sheet: komp-combat/stealth_sheet.cjs.
'use strict'
const { createRequire } = require('node:module')
const { execFileSync } = require('node:child_process')
const fs = require('node:fs')
const path = require('node:path')

const out = process.argv[2]
if (!out) { console.error('magic_sheet.cjs <out folder>'); process.exit(2) }

// The curve is drawn before the rounding of the game, the points are compared after it.
const smooth = i => { const m = Math.max(i, 1); return 2 * (m <= 100 ? m : 100 + 50 * Math.log(1 + (m - 100) / 50)) }
const spell = i => Math.floor(smooth(i) + 0.5)
const fee = (game, i) => { const lack = Math.min(1, Math.max(0, (100 - i) / 50)); return 10 + Math.floor((game - 10) * lack * lack + 0.5) }
const enchant = (charge, i) => { const away = 50 * Math.log(1 + Math.abs(i - 100) / 50); return Math.floor(400 * (i < 100 ? 100 - away : 100 + away) / 50 + 0.5) * charge / 1600 }
const CHECKED = [[spell(30), 60], [spell(50), 100], [spell(100), 200], [spell(120), 234], [spell(150), 269], [fee(6100, 50), 6100], [fee(6100, 100), 10],
  [enchant(1600, 100), 800], [enchant(1200, 100), 600], [enchant(800, 100), 400], [enchant(300, 100), 150], [enchant(150, 100), 75],
  [enchant(1600, 50), 523], [Math.round(enchant(150, 50)), 49], [enchant(1600, 150), 1077]]
for (const [made, seen] of CHECKED) if (made !== seen) throw new Error('the formula gives ' + made + ', the game showed ' + seen)

const BLUE = '#2a78d6', ORANGE = '#eb6834', DARK = '#a83f14', LIGHT = '#f4a27f', INK = '#1a1a19', GREY = '#6b6a66', GRID = '#e4e3df'
const W = 470, H = 330, L = 58, R = 28, T = 84, B = 40
const WORDS = {
  ru: {
    title: 'Алтари и камни душ', game: 'обычная игра', mod: 'с модами Криника', n: x => x.toLocaleString('ru-RU').replace(/\u00a0/g, ' '),
    enchant: ['Сколько чар вмещает вещь', 'Заряд камня по горизонтали. Интеллект 50, 100 и 150.'], mind: i => 'инт. ' + i,
    spell: ['Предел силы заклинания', 'Интеллект по горизонтали, сила эффекта по вертикали.'],
    fee: ['Цена работы на алтаре', 'Работа за 1 000 золотых. Интеллект по горизонтали.'],
    wear: ['Как изнашивается камень душ', 'Великий камень отдаёт оружию 329 единиц заряда.'], before: 'до', after: 'после', charge: 'заряд', room: 'сколько вмещает', gold: v => v + ' зол.',
  },
  en: {
    title: 'The altars and the soul gems', game: 'original game', mod: 'with Krinik’s mods', n: x => x.toLocaleString('en-US'),
    enchant: ['How much an item can hold', 'Charge of the gem across. Intelligence 50, 100 and 150.'], mind: i => 'Int. ' + i,
    spell: ['The strongest spell you can make', 'Intelligence across, magnitude of the effect up.'],
    fee: ['The fee at the altar', 'Work worth 1,000 gold. Intelligence across.'],
    wear: ['How a soul gem wears down', 'A grand gem gives a weapon 329 points of charge.'], before: 'before', after: 'after', charge: 'charge', room: 'capacity', gold: v => v + ' gold',
  },
}

const text = (x, y, s, more = '') => `<text x="${x}" y="${y}" ${more}>${s}</text>`
const head = ([title, note]) => text(16, 32, title, `class="h"`) + text(16, 58, note, 'class="n"')

// series: [color, function, name at the end or ''], a name stands where its line ends, above or below it by `lift`
function chart(w, words, [xMax, xStep], [yMax, yStep], series) {
  const x = v => L + v / xMax * (W - L - R), y = v => H - B - v / yMax * (H - B - T)
  let s = head(words)
  for (let v = 0; v <= yMax; v += yStep) s += `<line x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}" stroke="${GRID}"/>` + text(L - 10, y(v) + 5, w.n(v), 'class="t" text-anchor="end"')
  for (let v = 0; v <= xMax; v += xStep) s += text(x(v), H - B + 24, w.n(v), 'class="t" text-anchor="middle"')
  for (const [color, f, name, at, lift] of series) {
    const points = Array.from({ length: 241 }, (_, i) => i / 240 * xMax).map(v => x(v).toFixed(1) + ',' + y(f(v)).toFixed(1))
    s += `<polyline points="${points.join(' ')}" fill="none" stroke="${color}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>`
    if (name) s += `<circle cx="${x(at)}" cy="${y(f(at))}" r="4.6" fill="${color}" stroke="#fff" stroke-width="2"/>` + text(x(at) - 8, y(f(at)) + lift, name, 'class="v" text-anchor="end"')
  }
  return s
}

// Two gems, before and after: the light bar is what the gem can hold, the dark one what lies in it.
function wear(w) {
  const x = v => 78 + v / 1600 * (W - 78 - 24)
  let s = head(w.wear)
  const row = (y, name, charge, room) => text(66, y + 22, name, 'class="v" text-anchor="end"') +
    `<rect x="${x(0)}" y="${y}" width="${x(room) - x(0)}" height="32" rx="4" fill="${LIGHT}"/><rect x="${x(0)}" y="${y}" width="${x(charge) - x(0)}" height="32" rx="4" fill="${DARK}"/>` +
    text(x(0), y + 54, charge + ' / ' + room, 'class="b"')
  s += row(92, w.before, 450, 1600) + row(174, w.after, 450 - 329, 1600 - 329)
  const key = (at, color, word) => `<rect x="${at}" y="${H - 48}" width="16" height="16" rx="3" fill="${color}"/>` + text(at + 24, H - 35, word, 'class="t"')
  return s + key(x(0), DARK, w.charge) + key(x(0) + 110, LIGHT, w.room)
}

async function main() {
  const { chromium } = createRequire(path.join(process.env.KUIPS_ROOT || 'D:/work/ai_sandbox/KUIPS', 'package.json'))('playwright')
  const browser = await chromium.launch({ executablePath: path.join(process.env.ProgramFiles, 'Google/Chrome/Application/chrome.exe') })
  fs.mkdirSync(out, { recursive: true })
  try {
    const tab = await browser.newPage({ viewport: { width: 1060, height: 900 }, deviceScaleFactor: 2, colorScheme: 'light' })
    for (const lang of ['ru', 'en']) {
      const w = WORDS[lang]
      const cards = [
        chart(w, w.enchant, [1600, 400], [1200, 200], [[LIGHT, c => enchant(c, 50), w.mind(50), 1600, 28], [ORANGE, c => enchant(c, 100), w.mind(100), 1600, 30], [DARK, c => enchant(c, 150), w.mind(150), 1600, -12]]),
        chart(w, w.spell, [300, 50], [400, 100], [[BLUE, () => 100, '100', 300, -12], [ORANGE, smooth, w.n(spell(300)), 300, -12]]),
        chart(w, w.fee, [150, 50], [1000, 250], [[BLUE, () => 1000, '', 0, 0], [ORANGE, i => fee(1000, i), w.gold(10), 150, -14]]),
        wear(w)]
      const line = (color, word) => `<span><i style="background:${color}"></i>${word}</span>`
      await tab.setContent(`<style>body{margin:0;font-family:'Segoe UI',sans-serif}
        #s{width:1000px;padding:22px 20px 20px;background:#f6f6f4;border-radius:14px} h1{font-size:24px;margin:0 0 8px 4px;color:${INK}}
        p{margin:0 0 14px 4px;font-size:16px;color:${GREY};display:flex;gap:26px} i{display:inline-block;width:22px;height:4px;border-radius:2px;margin-right:8px;vertical-align:4px}
        div div{display:grid;grid-template-columns:1fr 1fr;gap:14px} svg{display:block;width:100%;background:#fff;border:1px solid #e9e8e4;border-radius:12px;box-sizing:border-box}
        .h{font-size:17px;font-weight:600;fill:${INK}} .n{font-size:14px;fill:${GREY}} .t{font-size:14px;fill:${GREY}} .v{font-size:14px;font-weight:600;fill:${INK};paint-order:stroke;stroke:#fff;stroke-width:5px} .b{font-size:16px;font-weight:600;fill:${INK}}</style>
        <div id="s"><h1>${w.title}</h1><p>${line(BLUE, w.game)}${line(ORANGE, w.mod)}</p><div>${cards.map(c => `<svg viewBox="0 0 ${W} ${H}">${c}</svg>`).join('')}</div></div>`)
      const bad = await tab.evaluate(() => [...document.querySelectorAll('svg')].flatMap(root => {
        const edge = root.getBoundingClientRect(), own = [...root.querySelectorAll('text')].map(t => [t.textContent, t.getBoundingClientRect()])
        return own.filter(([, a], i) => a.left < edge.left + 4 || a.right > edge.right - 4 || a.bottom > edge.bottom ||
          own.some(([, b], k) => k > i && a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 3 && b.top < a.bottom - 3)).map(([word]) => word)
      }))
      if (bad.length) throw new Error(lang + ': ' + bad.join(' | '))
      const png = path.join(out, `magic_sheet_${lang}.png`), webp = png.replace(/png$/, 'webp')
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
