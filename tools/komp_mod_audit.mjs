// The server reads fresh audit data and keeps the owner's answers separately.
import http from 'node:http'
import {readFile} from 'node:fs/promises'
import {readFileSync,writeFileSync,renameSync} from 'node:fs'
import {pathToFileURL} from 'node:url'
import {tailnetOwner} from './tailnet_owner.mjs'
const port = 50994
const root = new URL('../', import.meta.url)
const decisions = new URL('interviews/decisions/komp_mod_audit.json',root)
function history(file){
  try{
    const data=JSON.parse(readFileSync(file,'utf8'))
    if(!Array.isArray(data.history))throw Error('Invalid decision archive')
    return data.history
  }catch(e){if(e.code==='ENOENT')return [];throw e}
}
function subjects(){
  const {mods,extra}=JSON.parse(readFileSync(new URL('reports/komp_mod_audit.json',root)))
  const ids=new Map()
  for(const m of mods){
    ids.set(m.id,m.question||m.name)
    for(const b of m.balance||[])ids.set('balance/'+b.group,b.group)
    for(const r of m.risks||[])ids.set('risk/'+r.place,r.place)
  }
  for(const r of extra||[])ids.set('risk/'+r.place,r.place)
  return ids
}
export function auditServer(owner,file=decisions){
return http.createServer(async (req,res)=>{
  res.setHeader('Cache-Control','no-store')
  res.setHeader('X-Content-Type-Options','nosniff')
  res.setHeader('Referrer-Policy','no-referrer')
  if(req.headers.host!==owner.host || req.headers['tailscale-user-login']!==owner.login ||
     !['GET','HEAD','POST'].includes(req.method)) return res.writeHead(403).end()
  const json=value=>res.writeHead(200,{'Content-Type':'application/json'}).end(JSON.stringify(value))
  if(req.method==='POST'||req.url==='/decision'){
    try{
      if(req.method==='GET')return json(Object.fromEntries(history(file).map(row=>[row.id,row])))
      if(req.method!=='POST'||req.url!=='/decision'||req.headers.origin!=='https://'+owner.host||
         req.headers['content-type']!=='application/json')return res.writeHead(403).end()
      let size=0
      const chunks=[]
      for await(const chunk of req){
        size+=chunk.length
        if(size>16384)return res.writeHead(413).end()
        chunks.push(chunk)
      }
      let body
      try{body=JSON.parse(Buffer.concat(chunks).toString())}catch{return res.writeHead(400).end()}
      const {id,choice,note,request}=body||{}
      const subject=subjects().get(id)
      if(!subject||!['','Оставить','Убрать','Исправить'].includes(choice)||
         typeof note!=='string'||note.length>3000||typeof request!=='string'||
         !/^[a-f0-9-]{36}$/.test(request))return res.writeHead(400).end()
      // No await between read and rename. One writer, including simultaneous phones.
      const rows=history(file)
      const prior=rows.find(row=>row.request===request)
      if(prior)return json(rows.findLast(row=>row.id===prior.id))
      const row={id,subject,choice,note,request,at:new Date().toISOString()}
      rows.push(row)
      const tmp=new URL(file.href+'.tmp')
      writeFileSync(tmp,JSON.stringify({history:rows},null,2)+'\n',{flush:true})
      renameSync(tmp,file)
      return json(row)
    }catch{return res.writeHead(500).end()}
  }
  try {
    const path = req.url.slice(1)
    if(!path || path==='komp_mod_audit_ru.html'){
      const html = await readFile(new URL('reports/komp_mod_audit_ru.html',root))
      return res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'}).end(html)
    }
    const data = await readFile(new URL('reports/komp_mod_audit.json',root))
    if(path==='komp_mod_audit.json') return res.writeHead(200,{'Content-Type':'application/json'}).end(data)
    const index = JSON.parse(data)
    if(!Object.hasOwn(index.sources,path) || !/^(researches\/oblivion\/mod_audit|testcases\/reports|ideas\/oblivion)\/[\w.-]+\.md$/.test(path))
      return res.writeHead(404).end()
    const file = await readFile(new URL(path,root))
    res.writeHead(200,{'Content-Type':'text/plain; charset=utf-8'}).end(file)
  } catch {res.writeHead(404).end()}
})
}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url)
  auditServer(tailnetOwner(port)).listen(port,'127.0.0.1')
