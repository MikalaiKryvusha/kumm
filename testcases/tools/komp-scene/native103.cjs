const {chromium}=require('D:/work/ai_sandbox/KUIPS/node_modules/playwright')
const {pathToFileURL}=require('node:url')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true})
 try{
 const p=await b.newPage({viewport:{width:1440,height:900}})
 const errors=[]
 p.on('pageerror',err=>errors.push(err.message))
 await p.goto(pathToFileURL(process.argv[2]).href)
 let pairs=0
 for (const [i,key] of ['color','shader','reflections'].entries()){
  if(i)await p.locator('header a').nth(i).click()
  const f=p.frame({name:'view'})
  await f.waitForURL('**/'+key+'/compare.html')
  await f.locator('nav button').first().waitFor()
  const tabs=await f.locator('nav button').all()
  assert.equal(tabs.length,i===2?4:6)
  for(const tab of tabs){
   await tab.click()
   await f.evaluate(()=>Promise.all(Array.from(document.images,m=>m.decode())))
   assert(await f.evaluate(()=>Array.from(document.images).filter(m=>m.naturalWidth===1920).length>=2))
   await f.locator('[data-zoom="2"]').click()
   await f.locator('[data-zoom="1"]').click()
   await f.locator('#split').click()
   pairs++
  }
 }
 await p.locator('summary').click()
 assert(await p.locator('section table').isVisible())
 assert.equal(errors.length,0)
 console.log('Verified',pairs,'pairs, zoom, reset, FPS table. No JS errors')
 } finally{await b.close()}
})()
