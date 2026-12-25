// The review page over trial data in a hidden Chrome: node page_answers.cjs. Nothing of his page or his answers is touched, the trial files lie in .work/review050_page.
const { chromium } = require('D:/work/ai_sandbox/KUIPS/node_modules/playwright')
const { spawn } = require('node:child_process')
const fs = require('node:fs'), path = require('node:path'), crypto = require('node:crypto')
const root = path.resolve(__dirname, '../../..'), here = path.join(root, '.work/review050_page'), port = 50999
fs.mkdirSync(here, { recursive: true })
const dot = 'UklGRhoAAABXRUJQVlA4TA0AAAAvAAAAEAcQERGIiP4HAA=='
const items = n => Array.from({ length: n }, (_, i) => ({
  key: 'icons/Menus/thing' + i + '.webp', sha: 'a' + i, title: 'Вещь ' + i, n: i + 1, group: 'misc', part: '', names: [], refs: [], image: dot, size: 64, why: i === 1 ? 'pick' : 'remark',
  ...(i === 1 ? { picks: [{ k: 'А', image: dot }, { k: 'Б', image: dot }] } : {})
}))
const page = (name, n) => {
  const body = JSON.stringify(items(n)), catalog = crypto.createHash('sha256').update(name).digest('hex')
  fs.writeFileSync(path.join(here, name + '.html'), fs.readFileSync(root + '/tools/icon_review.html', 'utf8').replace('__ITEMS__', () => body).replace('__CATALOG__', catalog))
}
const serve = name => new Promise((ok, no) => {
  const p = spawn('node', [root + '/tools/icon_review.mjs', '--no-open', '--port', String(port), '--html', path.join(here, name + '.html'), '--out', path.join(here, name + '.json')])
  p.stdout.on('data', () => ok(p)); p.stderr.on('data', x => no(Error(String(x).slice(0, 400))))
})
const saved = name => fs.existsSync(path.join(here, name + '.json')) ? JSON.parse(fs.readFileSync(path.join(here, name + '.json'), 'utf8')).choices : {}
;(async () => {
  for (const f of fs.readdirSync(here)) if (f.endsWith('.json') || f.endsWith('.html')) fs.unlinkSync(path.join(here, f))
  page('one', 4); page('two', 5)
  let server = await serve('one')
  const b = await chromium.launch({ channel: 'chrome', headless: true })
  try {
    const p = await b.newPage({ viewport: { width: 1600, height: 1000 } })
    p.on('pageerror', e => console.log('ERROR', e.message))
    await p.goto('http://127.0.0.1:' + port + '/')
    await p.waitForSelector('.card')
    const card = n => p.locator('.card').nth(n)
    // 1. he takes shot Б, then says no
    await card(1).locator('[data-pick="Б"]').click(); await p.waitForTimeout(500)
    console.log('1. after Б:', JSON.stringify(saved('one')[items(2)[1].key]))
    await card(1).locator('.no').click(); await p.waitForTimeout(500)
    console.log('1. after «Заменить»:', JSON.stringify(saved('one')[items(2)[1].key]), 'Б pressed:', await card(1).locator('[data-pick="Б"]').getAttribute('aria-pressed'))
    // 2. the page is laid out anew and served on the same port, his tab stays open
    server.kill(); await new Promise(r => setTimeout(r, 400))
    server = await serve('two')
    await card(2).locator('.yes').click(); await card(3).locator('.yes').click(); await p.waitForTimeout(6000)
    console.log('2. on the screen:', await p.locator('#saved').innerText(), '|', (await p.locator('#notice').innerText()).slice(0, 160))
    console.log('2. on disk, old file:', Object.keys(saved('one')).length, 'new file:', Object.keys(saved('two')).length)
    await p.reload(); await p.waitForSelector('.card'); await p.waitForTimeout(800)
    console.log('2. after F5:', await p.locator('#counter').innerText(), '|', await p.locator('#saved').innerText())
  } finally { await b.close(); server.kill() }
})().catch(e => { console.log('FAILED', e.message); process.exit(1) })
