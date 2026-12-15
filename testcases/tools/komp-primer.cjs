const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict")
process.chdir(path.resolve(__dirname,"../.."))
const {chromium}=require(require.resolve("playwright",{paths:[path.resolve("../RemoteLLM")]}))
const base=process.argv[2]
const data=fs.readFileSync("../OblivionRemastered/researches/132_oblivion_primer.md")
;(async()=>{
 const b=await chromium.launch({channel:"chrome",headless:true})
 try{
  for(const width of [360,390,1280]){
   const page=await b.newPage({viewport:{width,height:844}})
   const r=await page.goto(base)
   assert(r.ok())
   assert.equal(await page.locator("nav li").count(),20)
   assert.equal(await page.locator("main h2").count(),20)
   assert.equal(await page.locator("main h1").count(),1)
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
   assert.equal(await page.locator('pre').last().textContent(),data.toString().replace(/\r\n/g,"\n"))
   const url=await page.locator('a[download]').evaluate(a=>a.href)
   const md=await page.request.get(url)
   assert(md.ok())
   assert((await md.body()).equals(data),"wrong bytes")
   for(let i=1;i<=20;i++){
    await page.locator("nav li a").nth(i-1).click()
    assert(page.url().endsWith("#s"+i))
    const y=await page.locator("#s"+i).evaluate(h=>h.getBoundingClientRect().top)
    assert(y>=40&&y<155,"occluded anchor "+i+" "+y)
   }
   await page.locator("header a[href='#contents']").click()
   await page.locator("header a[href='#source']").click()
   await page.locator('summary').click()
   assert(await page.locator("details pre").isVisible())
   const [download]=await Promise.all([page.waitForEvent("download"),page.locator("a[download]").click()])
   assert(fs.readFileSync(await download.path()).equals(data))
   console.log(width,await page.title(),await page.locator('table').count(),download.suggestedFilename(),data.length,"bytes, 20 anchors OK")
   await page.close()
  }
 }finally{await b.close()}
})()
