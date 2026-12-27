// Private read-only audit. The index is regenerated while this process runs.
import http from 'node:http'
import {readFile} from 'node:fs/promises'
import {tailnetOwner} from './tailnet_owner.mjs'
const port = 50994
const owner = tailnetOwner(port)
const root = new URL('../', import.meta.url)
http.createServer(async (req,res)=>{
  res.setHeader('Cache-Control','no-store')
  res.setHeader('X-Content-Type-Options','nosniff')
  res.setHeader('Referrer-Policy','no-referrer')
  if(req.headers.host!==owner.host || req.headers['tailscale-user-login']!==owner.login ||
     !['GET','HEAD'].includes(req.method)) return res.writeHead(403).end()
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
}).listen(port,'127.0.0.1')
