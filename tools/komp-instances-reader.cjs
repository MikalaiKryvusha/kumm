const fs=require("node:fs"),path=require("node:path")
process.chdir(path.resolve(__dirname,".."))
const env=path.resolve("../RemoteLLM")
const md=require(require.resolve("markdown-it",{paths:[path.join(env,"app")]}))({html:false,linkify:false})
const primer=process.argv.includes("--primer")
const stem=primer?"132_oblivion_primer":"132_instances"
const source=fs.readFileSync("../OblivionRemastered/researches/"+stem+".md","utf8")
const escape=md.utils.escapeHtml
const index=[]
const tokens=md.parse(source,{})
for(let i=0;i<tokens.length;i++){
 const t=tokens[i]
 if(t.type==="heading_open" && t.tag==="h2"){
  const anchor="s"+(index.length+1)
  t.attrSet("id",anchor)
  index.push([anchor,tokens[i+1].content])
 }
 if(t.type!=="inline")continue
 let local=false
 for(const x of t.children){
  if(x.type==="link_open"){
   const href=x.attrGet("href")
   local=!/^https:\/\//.test(href)
   if(local){x.tag="span";x.attrs=[["class","local"],["title",href]]}
   else x.attrSet("rel","noreferrer noopener")
  }
  if(x.type==="link_close" && local){x.tag="span";local=false}
 }
}
const body=md.renderer.render(tokens,md.options,{})
const title=tokens[1].content
const html=`<!doctype html><html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="color-scheme" content="light dark"><title>${escape(title)}</title>
<style>
*{box-sizing:border-box}html{scroll-padding-top:4.7rem;--bg:#faf8f3;--fg:#212522;--accent:#155e55;--line:#c7cfc9;--soft:#ecefe9}
@media(prefers-color-scheme:dark){html{--bg:#181c1d;--fg:#eeeae0;--accent:#8bd5bc;--line:#3a4947;--soft:#253332}}
body{margin:0 auto;padding:0 20px 4rem;max-width:54rem;font:18px/1.61 system-ui,sans-serif;background:var(--bg);color:var(--fg);overflow-wrap:anywhere}
header{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);display:flex;align-items:center;gap:14px;min-height:3.3rem;font-size:.81rem;font-weight:650}header b{margin-right:auto;letter-spacing:.08em}
a{color:var(--accent);text-underline-offset:.2em}h1,h2,h3{line-height:1.19;letter-spacing:-.02em;text-wrap:balance}
h1{font:700 clamp(1.95rem,5vw,3rem)/1.13 Georgia,serif;margin:1.15em 0 .65em}h2{font-size:1.58rem;margin-top:2em;padding-top:.45em;border-top:1px solid var(--line)}
h3{font-size:1.15rem}h2:target{color:var(--accent)}li{margin:.5em 0}li::marker{color:var(--accent)}
nav,details{padding:1em;background:var(--soft);border-radius:.5rem}nav{margin:1em 0}nav ol{padding-left:1.65rem;margin:.5em 0 0}nav li{font-size:.96rem}
code{font-size:.9em;background:var(--soft);padding:.08em .21em;border-radius:.2em}table{width:100%;border-collapse:collapse;font-size:.9rem;line-height:1.45}th,td{text-align:left;padding:.6em;vertical-align:top;border-bottom:1px solid var(--line)}th{background:var(--soft)}.local{font-weight:550}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.88rem}summary{cursor:pointer}details{margin-top:3em}
@media(max-width:520px){body{padding:0 14px 3rem;font-size:16px}header{font-size:.76rem}h2{font-size:1.36rem}th,td{font-size:.79rem;padding:.38em}ol,ul{padding-left:1.3rem}table{table-layout:fixed}}
</style></head><body>
<header><b>KOMP 0.4.0</b><a href="#contents">Оглавление</a><a href="#source">Markdown</a>${primer?'<a href="'+stem+'.md" download>Скачать .md</a>':""}</header>
<main>${body.replace('<h2 id="s1">','<nav id="contents" aria-label="Оглавление"><strong>Оглавление</strong><ol>'+index.map(([id,text])=>'<li><a href="#'+id+'">'+escape(text)+'</a></li>').join("")+'</ol></nav><h2 id="s1">')}
<details id="source"><summary>Исходный Markdown со ссылками на файлы проекта</summary><pre>${escape(source)}</pre></details>
</main></body></html>`
const file=process.argv.includes("--private-reader") ? path.join(env,"app/dist/OblivionRemastered/researches",stem+".html") : path.resolve(".work/komp112/reader",stem+".html")
fs.mkdirSync(path.dirname(file),{recursive:true})
function publish(target,value,marker){
 if(fs.existsSync(target)&&!fs.readFileSync(target,"utf8").includes(marker))throw Error("different file")
 const tmp=target+"."+require("node:crypto").randomUUID()+".tmp"
 try{
  fs.writeFileSync(tmp,value,{flag:"wx"})
  fs.renameSync(tmp,target)
 }finally{
  if(fs.existsSync(tmp))fs.unlinkSync(tmp)
 }
}
if(primer)publish(path.join(path.dirname(file),stem+".md"),source,"# Как устроен мир Oblivion Remastered")
publish(file,html,'KOMP 0.4.0</b><a href="#contents"')
console.log(file,html.length,index.length)
