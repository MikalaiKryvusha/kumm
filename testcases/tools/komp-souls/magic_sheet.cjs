// Two sheets of pictures about magic, Russian and English apart, for the notes, the guide and the README.
//
//   node magic_sheet.cjs <out folder>
//
// soul_sheet_{ru,en}.webp   how a soul gem fills, where the rest of a soul goes, what the five sizes hold, what a use takes, how a gem wears down,
//                           how the charge decides the strength of an enchantment. Ordered by KRINIK on 2 January 2027, PROJECT_HISTORY.md#soul-gems-on-the-page
// magic_sheet_{ru,en}.webp  what the Intelligence gives at the two altars: the strongest spell and the fee
//
// The numbers are the formulas of KrinikOblivionSmartSoulGems 0.5.1 (capture, spend, grandLimit, partOf) and KrinikOblivionMagicAltars 0.4.0 (counted,
// feeAt). CHECKED holds what the game itself showed: cases A2 to A4, B1, C1, E1, E6 and E10 of TC_komp_souls101.md, the runs a3, t1 and t2 of
// 23 December 2026. A formula that misses one of them stops the run, so does a word that leaves its card or lies on another one. The creatures of the
// five sizes: komp_soul_records.py creatures, their Russian names out of Game.locres.
'use strict'
const { createRequire } = require('node:module')
const { execFileSync } = require('node:child_process')
const fs = require('node:fs')
const path = require('node:path')

const out = process.argv[2]
if (!out) { console.error('magic_sheet.cjs <out folder>'); process.exit(2) }

// ---- the rules of the two modules
const GRAND = 1600, SIZES = [150, 300, 800, 1200, 1600]
// Curves are drawn before the rounding of the game, points are compared after it.
const smooth = i => { const m = Math.max(i, 1); return 2 * (m <= 100 ? m : 100 + 50 * Math.log(1 + (m - 100) / 50)) }
const spell = i => Math.floor(smooth(i) + 0.5)
const fee = (game, i) => { const m = Math.max(i, 50); return game * 2500 / (m * m) }
const paid = (game, i) => Math.max(1, Math.floor(fee(game, i) + 0.5))
const enchant = (charge, i) => { const away = 50 * Math.log(1 + Math.abs(i - 100) / 50); return Math.floor(400 * (i < 100 ? 100 - away : 100 + away) / 50 + 0.5) * charge / GRAND }
// A soul tops up the gem, the rest goes on to the next one: [charge of the gem, what is left of the soul]
const pour = (charge, soul, room = GRAND) => [Math.min(room, charge + soul), Math.max(0, charge + soul - room)]
// What is taken out is lost to the capacity too: [charge, capacity]
const spend = (charge, room, wanted) => { const taken = Math.min(wanted, charge); return [charge - taken, room - taken] }

const SOULS = [150, 800, 150, 150, 1200]                     // rat, ogre, rat, rat, frost atronach
const filled = SOULS.reduce((all, soul) => [...all, pour(all.at(-1) ?? 0, soul)[0]], [])
const rest = pour(filled[3], SOULS[4])[1]
const CHECKED = [[spell(30), 60], [spell(50), 100], [spell(100), 200], [spell(120), 234], [spell(150), 269],
  [paid(6100, 50), 6100], [paid(6100, 100), 1525], [paid(6100, 200), 381], [paid(6100, 300), 169],
  [enchant(1600, 100), 800], [enchant(1200, 100), 600], [enchant(800, 100), 400], [enchant(300, 100), 150], [enchant(150, 100), 75],
  [enchant(1600, 50), 523], [Math.round(enchant(150, 50)), 49], [enchant(1600, 150), 1077],
  [filled.join(), '150,950,1100,1250,1600'], [rest, 850], [spend(450, 1600, 329).join(), '121,1271'], [spend(450, 1600, 4096).join(), '0,1150']]
for (const [made, seen] of CHECKED) if (made !== seen) throw new Error('the formula gives ' + made + ', the game showed ' + seen)

// ---- the look
const BLUE = '#2a78d6', ORANGE = '#eb6834', DARK = '#a83f14', LIGHT = '#f8d3c1', TEAL = '#0d9488', INK = '#1a1a19', GREY = '#5f5e5a', GRID = '#e4e3df'
const MINDS = ['#a99be6', '#7156c8', '#43298f']              // Intelligence 50, 100, 150: one hue, light to dark
const W = 440, H = 336, L = 58, R = 24, T = 88, B = 40
const WORDS = {
  ru: {
    n: String, charge: 'заряд', room: 'сколько вмещает камень', fresh: 'новая душа', game: 'обычная игра', mod: 'с модами Криника',
    souls: 'Как работают камни душ', altars: 'Что даёт интеллект на алтарях',
    fill: ['Камень копит душу за душой', 'Пять душ подряд попали в один великий камень.'], beasts: ['крыса', 'огр', 'крыса', 'крыса', 'атронах'],
    stock: 'В обычной игре камень берёт одну душу.',
    spill: ['Остаток души идёт в следующий камень', 'В камне 1250 из 1600. Поймана душа на 1200.'], first: 'первый', second: 'второй', order: 'Сначала наполняется уже начатый камень.',
    sizes: ['Пять размеров камней и душ', 'Сколько вмещает камень и чьи души его заполнят.'],
    size: [['Крохотный', 'крыса, волк'], ['Маленький', 'бес, лесной волк'], ['Обычный', 'огр, минотавр'], ['Большой', 'даэдрот, бурый медведь'], ['Великий', 'лич, зивилаи']],
    human: 'Души людей ловит только чёрный камень, он вмещает 1600.',
    use: ['Сколько забирают оружие и алтарь', 'Вместимость камня падает на столько же.'], was: 'до использования', weapon: 'оружию не хватало 329', altar: 'алтарь зачарования забрал всё',
    lost: 'В обычной игре камень исчезает после зарядки.',
    wear: ['Сколько прослужит великий камень', 'По горизонтали весь заряд, который он уже отдал.'], gone: 'камень исчезает', star: 'Звезда Азуры не изнашивается', gem: 'вместимость',
    enchant: ['Чем полнее камень, тем сильнее чары', 'Заряд камня и предел силы чар на оружии.'], mind: i => 'инт. ' + i,
    spell: ['Предел силы заклинания', 'Интеллект по горизонтали, сила по вертикали.'],
    fee: ['Цена той же работы', 'При интеллекте 50 она стоит 1000 золотых.'],
  },
  en: {
    n: String, charge: 'charge', room: 'capacity of the gem', fresh: 'new soul', game: 'original game', mod: 'with Krinik’s mods',
    souls: 'How soul gems work', altars: 'What Intelligence does at the altars',
    fill: ['One gem stores soul after soul', 'Five souls in a row go into one Grand Soul Gem.'], beasts: ['rat', 'ogre', 'rat', 'rat', 'atronach'],
    stock: 'In the original game a gem holds one soul.',
    spill: ['The rest of a soul goes to the next gem', 'A gem at 1250 of 1600 meets a soul worth 1200.'], first: 'first', second: 'second', order: 'A partly filled gem always goes first.',
    sizes: ['Five sizes of gems and souls', 'What a gem holds and whose soul fills it.'],
    size: [['Petty', 'Rat, Wolf'], ['Lesser', 'Imp, Timber Wolf'], ['Common', 'Ogre, Minotaur'], ['Greater', 'Daedroth, Brown Bear'], ['Grand', 'Lich, Xivilai']],
    human: 'Only a Black Soul Gem traps people. It holds 1600.',
    use: ['What a weapon and the altar take', 'The gem loses the same amount of capacity.'], was: 'before use', weapon: 'the weapon lacked 329', altar: 'the enchanting altar took it all',
    lost: 'In the original game recharging uses up the gem.',
    wear: ['How long a Grand Soul Gem lasts', 'Across: all the charge it has given so far.'], gone: 'the gem is gone', star: 'Azura’s Star never wears out', gem: 'capacity',
    enchant: ['A fuller gem, a stronger enchantment', 'Charge of the gem and the limit on a weapon.'], mind: i => 'Int. ' + i,
    spell: ['The strongest spell you can make', 'Intelligence across, magnitude up.'],
    fee: ['The fee for the same work', 'At 50 Intelligence it costs 1000 gold.'],
  },
}

const text = (x, y, s, more = '') => `<text x="${x}" y="${y}" ${more}>${s}</text>`
const head = ([title, note]) => text(16, 34, title, 'class="h"') + text(16, 61, note, 'class="n"')
const bar = (x, y, w, h, color) => `<rect x="${x}" y="${y}" width="${Math.max(w, 0)}" height="${h}" rx="4" fill="${color}"/>`

// series: [color, function, name at its point or '', where, above or below by `lift`, side of the point]
function chart(w, words, [xMax, xStep], [yMax, yStep], series, more = () => '') {
  const x = v => L + v / xMax * (W - L - R), y = v => H - B - v / yMax * (H - B - T)
  let s = head(words)
  for (let v = 0; v <= yMax; v += yStep) s += `<line x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}" stroke="${GRID}"/>` + text(L - 10, y(v) + 5, w.n(v), 'class="t" text-anchor="end"')
  for (let v = 0; v <= xMax; v += xStep) s += text(x(v), H - B + 25, w.n(v), 'class="t" text-anchor="middle"')
  s += more(x, y)
  for (const [color, f, name, at, lift, side = 'end', until = xMax] of series) {
    const points = Array.from({ length: 241 }, (_, i) => i / 240 * until).map(v => x(v).toFixed(1) + ',' + y(f(v)).toFixed(1))
    s += `<polyline points="${points.join(' ')}" fill="none" stroke="${color}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/>`
    if (name) s += `<circle cx="${x(at)}" cy="${y(f(at))}" r="4.8" fill="${color}" stroke="#fff" stroke-width="2"/>` + (name === ' ' ? '' : text(x(at) + (side === 'end' ? -8 : 8), y(f(at)) + lift, name, `class="v" text-anchor="${side}"`))
  }
  return s
}

// One gem behind each of the five souls: the light column is its room, the dark part what it holds, the bright part the soul that has just come.
function fill(w) {
  const step = (W - 32) / 5, wide = 46, top = 104, foot = H - 72, y = v => foot - v / GRAND * (foot - top)
  let s = head(w.fill)
  filled.forEach((now, i) => {
    const x = 16 + step * i + (step - wide) / 2, before = filled[i - 1] ?? 0
    s += bar(x, top, wide, foot - top, LIGHT) + bar(x, y(now), wide, foot - y(now), ORANGE) + (before ? bar(x, y(before), wide, foot - y(before), DARK) : '')
    s += text(x + wide / 2, top - 8, now, 'class="v" text-anchor="middle"') + text(x + wide / 2, foot + 20, w.beasts[i], 'class="t" text-anchor="middle"')
  })
  return s + text(16, H - 18, w.stock, 'class="g"')
}

// The same kind of bars lying down: rows of [name, [[width, color] from the back to the front], words behind it]
function rows(words, list, { from = 82, first = 96, step = 62, high = 30, under = '', max = GRAND, scale = W - from - 24 } = {}) {
  let s = head(words)
  list.forEach(([name, parts, after], i) => {
    const y = first + step * i
    s += text(from - 12, y + high / 2 + 5, name, 'class="v" text-anchor="end"')
    for (const [v, color] of parts) s += bar(from, y, v / max * scale, high, color)
    s += text(from, y + high + 20, after, 'class="b"')
  })
  return s + (under ? text(16, H - 18, under, 'class="s"') : '')
}

function sizes(w) {
  const from = 190, scale = W - from - 62
  let s = head(w.sizes)
  w.size.forEach(([name, who], i) => {
    const y = 84 + 42 * i
    s += text(16, y + 13, name, 'class="v"') + text(16, y + 31, who, 'class="s"') + bar(from, y + 3, SIZES[i] / GRAND * scale, 24, DARK) +
      text(from + SIZES[i] / GRAND * scale + 8, y + 20, SIZES[i], 'class="v"')
  })
  return s + text(16, H - 18, w.human, 'class="s"')
}

function use(w) {
  const [a, b] = spend(450, GRAND, 329), [c, d] = spend(450, GRAND, 4096), scale = W - 32
  let s = head(w.use)
  for (const [i, name, charge, room] of [[0, w.was, 450, GRAND], [1, w.weapon, a, b], [2, w.altar, c, d]]) {
    const y = 84 + 72 * i
    s += text(16, y + 14, name, 'class="t"') + text(W - 16, y + 14, charge + ' / ' + room, 'class="b" text-anchor="end"') +
      bar(16, y + 23, room / GRAND * scale, 28, LIGHT) + bar(16, y + 23, charge / GRAND * scale, 28, DARK)
  }
  return s + text(16, H - 18, w.lost, 'class="g"')
}

const spill = w => rows(w.spill, [
  [w.first, [[GRAND, LIGHT], [GRAND, ORANGE], [filled[3], DARK]], `1250 + ${GRAND - filled[3]} = 1600 / 1600`],
  [w.second, [[GRAND, LIGHT], [rest, ORANGE]], `0 + ${rest} = ${rest} / 1600`]], { first: 100, step: 92, high: 36, under: w.order })

const wear = w => chart(w, w.wear, [2000, 400], [1600, 400], [
  [TEAL, () => GRAND, '', 0, 0], [DARK, v => GRAND - v, ' ', GRAND, 0, 'end', GRAND]],
  (x, y) => `<polygon points="${x(0)},${y(GRAND)} ${x(GRAND)},${y(0)} ${x(0)},${y(0)}" fill="${LIGHT}"/>` + text(x(2000), y(GRAND) + 22, w.star, 'class="v" text-anchor="end"') + text(x(0) + 14, y(0) - 14, w.gem, 'class="t"') + text(x(2000), y(0) - 46, w.gone, 'class="v" text-anchor="end"'))

const SHEETS = {
  soul_sheet: w => ({
    title: w.souls, key: [[DARK, w.charge], [ORANGE, w.fresh], [LIGHT, w.room], [BLUE, w.game]],
    cards: [fill(w), spill(w), sizes(w), use(w), wear(w), chart(w, w.enchant, [1600, 400], [1200, 200], [
      [MINDS[0], c => enchant(c, 50), w.mind(50), 1600, 24], [MINDS[1], c => enchant(c, 100), w.mind(100), 1600, 28], [MINDS[2], c => enchant(c, 150), w.mind(150), 1600, -12]])],
  }),
  magic_sheet: w => ({
    title: w.altars, key: [[BLUE, w.game], [ORANGE, w.mod]],
    cards: [chart(w, w.spell, [300, 50], [400, 100], [[BLUE, () => 100, '100', 300, -12], [ORANGE, smooth, w.n(spell(300)), 300, -12]]),
      chart(w, w.fee, [300, 50], [1000, 250], [[BLUE, () => 1000, '', 0, 0], [ORANGE, i => fee(1000, i), w.n(paid(1000, 100)), 100, -10, 'start'], [ORANGE, i => fee(1000, i), w.n(paid(1000, 300)), 300, -12]])],
  }),
}

async function main() {
  const { chromium } = createRequire(path.join(process.env.KUIPS_ROOT || 'D:/work/ai_sandbox/KUIPS', 'package.json'))('playwright')
  const browser = await chromium.launch({ executablePath: path.join(process.env.ProgramFiles, 'Google/Chrome/Application/chrome.exe') })
  fs.mkdirSync(out, { recursive: true })
  try {
    const tab = await browser.newPage({ viewport: { width: 1000, height: 1300 }, deviceScaleFactor: 2, colorScheme: 'light' })
    for (const [name, make] of Object.entries(SHEETS)) for (const lang of ['ru', 'en']) {
      const { title, key, cards } = make(WORDS[lang])
      await tab.setContent(`<style>body{margin:0;font-family:'Segoe UI',sans-serif}
        #s{width:940px;padding:24px 20px 20px;background:#f6f6f4;border-radius:14px} h1{font-size:28px;margin:0 0 10px 4px;color:${INK}}
        p{margin:0 0 16px 4px;font-size:17px;color:${GREY};display:flex;gap:26px} i{display:inline-block;width:18px;height:14px;border-radius:3px;margin-right:8px;vertical-align:-1px}
        div div{display:grid;grid-template-columns:1fr 1fr;gap:14px} svg{display:block;width:100%;background:#fff;border:1px solid #e9e8e4;border-radius:12px;box-sizing:border-box}
        .h{font-size:19px;font-weight:600;fill:${INK}} .n{font-size:15.5px;fill:${GREY}} .t{font-size:15px;fill:${GREY}} .s{font-size:14.5px;fill:${GREY}} .g{font-size:15.5px;font-weight:600;fill:${BLUE}}
        .v{font-size:15.5px;font-weight:600;fill:${INK};paint-order:stroke;stroke:#fff;stroke-width:5px} .b{font-size:17px;font-weight:600;fill:${INK}}</style>
        <div id="s"><h1>${title}</h1><p>${key.map(([c, word]) => `<span><i style="background:${c}"></i>${word}</span>`).join('')}</p><div>${cards.map(c => `<svg viewBox="0 0 ${W} ${H}">${c}</svg>`).join('')}</div></div>`)
      const bad = await tab.evaluate(() => [...document.querySelectorAll('svg')].flatMap(root => {
        const edge = root.getBoundingClientRect(), own = [...root.querySelectorAll('text')].map(t => [t.textContent, t.getBoundingClientRect()])
        return own.filter(([, a], i) => a.left < edge.left + 4 || a.right > edge.right - 4 || a.bottom > edge.bottom ||
          own.some(([, b], k) => k > i && a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 3 && b.top < a.bottom - 3)).map(([word]) => word)
      }))
      if (bad.length) throw new Error(name + ' ' + lang + ': ' + bad.join(' | '))
      const png = path.join(out, `${name}_${lang}.png`), webp = png.replace(/png$/, 'webp')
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
