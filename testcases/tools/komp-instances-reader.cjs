process.chdir(require("path").resolve(__dirname,"../.."))
const {chromium}=require(require.resolve("playwright",{paths:[require("path").resolve("../RemoteLLM")]}))
const fs=require("fs")
;(async()=>{
 const b=await chromium.launch({channel:"chrome",headless:true})
 try{
 for(const width of [390,1280]){
  const p=await b.newPage({viewport:{width,height:844}})
  const r=await p.goto(process.argv[2])
  const actual=await p.evaluate(()=>[document.title,document.querySelectorAll("nav li").length,document.documentElement.scrollWidth,innerWidth,document.querySelectorAll("table").length])
  console.log(r.status(),actual)
  if(!r.ok()||actual[2]>actual[3]||actual[1]!==10||actual[4]!==5)throw Error("reader")
  for(const hp of ["84/84","78/84","308/308"]){
   if(!await p.locator("table td").filter({hasText:new RegExp("^"+hp+"$")}).first().isVisible())throw Error("missing "+hp)
  }
  await p.locator('header a[href="#contents"]').click()
  for(let i=1;i<=10;i++){await p.locator("nav li a").nth(i-1).click(); if(!p.url().endsWith("#s"+i)||!(await p.locator("#s"+i).isVisible()))throw Error("section "+i)}
  await p.locator('nav a[href="#s6"]').click()
  const y=await p.locator("#s6").evaluate(h=>h.getBoundingClientRect().y)
  if(y<45||y>160)throw Error("anchor "+y)
  await p.locator('header a[href="#source"]').click()
  await p.locator("summary").click()
  if(await p.locator("pre").textContent()!==fs.readFileSync("../OblivionRemastered/researches/132_instances.md","utf8").replace(/\r\n/g,"\n"))throw Error("source")
  console.log("TOC, section, source OK")
  await p.close()
 }
 }finally{await b.close()}
})()
