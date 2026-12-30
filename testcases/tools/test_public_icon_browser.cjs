// [TESTED: 2026-12-30 · testcases/reports/2026-12-30_coord46.md] Offline browser checks for both exports.
// Run with a root containing 0.5.0/icons and 0.6.0/icons. No owner profile.
const fs = require('node:fs')
const path = require('node:path')
const assert = require('node:assert/strict')
const { chromium } = require(require.resolve('playwright', {
  paths: [path.resolve(__dirname, '../../../KUIPS')]
}))
const root = path.resolve(process.argv[2])
const origin = 'https://gallery.invalid'
const errors = []

async function exercise(browser, version) {
  const context = await browser.newContext({offline:true, serviceWorkers:'block', viewport:{width:390,height:844}})
  const page = await context.newPage()
  page.setDefaultTimeout(5000)
  page.on('pageerror', error => errors.push(error.message))
  await context.route('**/*', route => {
    const url = new URL(route.request().url())
    if (url.origin !== origin || !/^\/icons\/(?:index\.html|en\.html|img\/[0-9a-f]{64}\.webp)$/.test(url.pathname)) {
      errors.push(url.pathname)
      return route.abort()
    }
    return route.fulfill({path:path.join(root,version,url.pathname.slice(1)),
      contentType:url.pathname.endsWith('.html')?'text/html; charset=utf-8':'image/webp'})
  })
  const english = origin+'/icons/en.html'
  const russian = origin+'/icons/index.html'
  // The page removes its embedded data node on startup. Read the actual export first.
  const body = fs.readFileSync(path.join(root,version,'icons','en.html'),'utf8')
  const old = body.match(/krinik-icons\/v1\/[a-f0-9]{64}\//g)
  const rows = JSON.parse(body.split('<script id="data" type="application/json">')[1].split('</script>')[0])
  await page.addInitScript(({prefix,keep,stale}) => {
    if (location.hostname==='gallery.invalid' && !sessionStorage.getItem('seeded')) {
      localStorage.setItem(prefix+'display',JSON.stringify({per:1011}))
      localStorage.setItem(prefix+'edit/'+keep.key,JSON.stringify({choice:'yes',sha:keep.sha}))
      localStorage.setItem(prefix+'edit/'+stale.key,JSON.stringify({choice:'yes',sha:'stale'}))
      sessionStorage.setItem('seeded','1')
    }
  },{prefix:old.at(-1),keep:rows[0],stale:rows[583]})
  await page.goto(english)
  assert.equal(await page.locator('#per').inputValue(),'all')
  assert.equal(await page.locator('article.card').count(),version==='0.6.0'?1013:1011)
  const first = page.locator('article[data-n="1"]')
  const vote = first.locator('[data-vote="yes"]')
  assert.equal(await vote.getAttribute('aria-pressed'),'true')
  assert.equal(await first.locator('textarea').inputValue(),'')
  await page.locator('#per').selectOption('48')
  await page.goto(russian)
  await vote.click()
  await first.locator('textarea').fill('shared comment')
  await page.goto(english)
  assert.equal(await vote.getAttribute('aria-pressed'),'false')
  assert.equal(await first.locator('textarea').inputValue(),'shared comment')
  await vote.click()
  await page.goto(russian)
  assert.equal(await vote.getAttribute('aria-pressed'),'true')
  for (const [url,queries] of [[russian,['Мука','Газета','DrinkBeer','DrinkAle','DrinkMead']],
                              [english,['Flour','Newspaper','DrinkBeer','DrinkAle','DrinkMead']]]) {
    await page.goto(url)
    for (const [i,query] of queries.entries()) {
      await page.locator('#query').fill(query)
      const number = [649,611,584,1012,1013][version==='0.5.0' && i>2 ? 2 : i]
      const row = page.locator('article[data-n="'+number+'"]')
      if (number===584) assert.equal(await row.locator('[data-vote="yes"]').getAttribute('aria-pressed'),'false')
      await row.locator('button.art').click()
      const detail = page.locator('#detail[open]')
      await detail.locator('img').evaluate(i=>i.decode())
      assert.equal(await detail.locator('img').evaluate(i=>i.naturalWidth),256)
      await detail.locator('.close').click()
    }
  }
  assert.deepEqual(errors,[])
  await context.close()
  console.log(version,'10 searches and zooms, shared votes, stale votes, missing comment and All passed')
}

;(async()=>{
  const browser = await chromium.launch({channel:'chrome',headless:true,
    args:['--disable-background-networking','--disable-sync','--no-first-run','--host-resolver-rules=MAP * ~NOTFOUND']})
  try {
    for (const version of ['0.5.0','0.6.0']) await exercise(browser,version)
  } finally { await browser.close() }
})().catch(e=>{console.error(e); process.exitCode=1})
