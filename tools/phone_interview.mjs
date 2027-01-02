// An interview of the contour on the phone of the owner: buttons, a field, Save, over Tailscale alone.
//   node tools/phone_interview.mjs <interviews/doc.md> <port>                the door of the phone, `tailscale serve --bg --https=PORT http://127.0.0.1:PORT` once
//   node tools/phone_interview.mjs <interviews/doc.md> <port> --local ROOT   a trial on a copy of the document below ROOT, this machine alone, nobody is asked who he is
// Trigger: by hand or by tools/private_pages.mjs, which keeps its row, so the page belongs to no chat. Work: one request of his is one request to the page of the contour.
//
// The contour itself stays as it is and listens on this machine alone. This door lets through the page, its pulse and the saved answer, and only for the owner of the
// device, as Tailscale names him. The page ends by itself after the last answer or a long silence, the next look at it raises it again with the answers that are there.
// Made out of .work/team21/serve72.mjs of 27 December 2026, which knew one interview by its name. `review.mjs <doc> --wait` in the chat tells of the answer.
// [TESTED: 2027-01-02 · a copy at 390 px: five questions, a choice saved and written into the document, a foreign host and other addresses refused · testcases/reports/2027-01-02_coord80.md]
import { createServer } from 'node:http'
import { spawn } from 'node:child_process'
import { appendFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs'
import { basename, dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { setTimeout as delay } from 'node:timers/promises'
import { pageIdOf } from '../.kaif/tools/contour/review.mjs'
import { tailnetOwner } from './tailnet_owner.mjs'

const HOME = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const [doc, portWord, flag, other] = process.argv.slice(2)
const port = Number(portWord), local = flag === '--local'
if (!/^interviews\/[\w.-]+\.md$/.test(doc ?? '') || !Number.isInteger(port) || (flag && !(local && other))) {
  console.error('phone_interview.mjs <interviews/doc.md> <port> [--local ROOT]')
  process.exit(1)
}
const root = local ? resolve(other) : HOME
const title = readFileSync(resolve(root, doc), 'utf8').match(/^# (.+?)\r?$/m)[1]
const lock = resolve(root, 'interviews/decisions', basename(doc, '.md') + '.lock')
const door = local ? { host: '127.0.0.1:' + port } : tailnetOwner(port)
const origin = (local ? 'http://' : 'https://') + door.host
const notes = resolve(HOME, '.work/phone_interview')
mkdirSync(notes, { recursive: true })
const log = s => appendFileSync(resolve(notes, basename(doc, '.md') + '.log'), new Date().toISOString() + ' ' + s + '\n')

// The phone shows the page at its own width: the contour draws for a window of a desk, 1.7 times larger.
const PHONE = '<meta name="viewport" content="width=device-width, initial-scale=1"><style>img{max-width:100%;height:auto}body{overflow-wrap:anywhere}'
  + '@media(max-width:800px){html{zoom:1}body{font-size:16px}main{padding:10px 10px 132px}header,#banner{padding:12px}.fab{top:auto;bottom:8px;right:10px;max-width:90vw}'
  + '.fab #save{zoom:1}.fab #status{max-width:80vw}.qcard{padding:10px 12px}.opt{padding:8px 0}.docimg.full{max-width:100%}}</style></head>'

/** The address of the living page of this very document, or nothing. A lock that names something else is never followed. */
async function living() {
  if (!existsSync(lock)) return
  const l = JSON.parse(readFileSync(lock, 'utf8'))
  if (!Number.isSafeInteger(l.pid) || l.pid < 1) throw Error('a lock without a process')
  try { process.kill(l.pid, 0) } catch (e) { if (e.code === 'ESRCH') return; throw e }
  const u = new URL(l.url)
  if (l.doc !== doc || u.hostname !== '127.0.0.1' || u.protocol !== 'http:' || !u.port || !l.closeToken) throw Error('the lock of another page')
  const r = await fetch(u.origin + '/whoami', { redirect: 'error', signal: AbortSignal.timeout(2000) })
  if ((await r.json()).id !== pageIdOf(l.closeToken)) throw Error('another page answers')
  return u.origin
}

async function raised() {
  const now = await living()
  if (now) return now
  const child = spawn(process.execPath, [resolve(HOME, '.kaif/tools/contour/review.mjs'), doc, '--no-open', '--silent'], { cwd: root, windowsHide: true, stdio: 'ignore' })
  child.on('exit', code => log('the contour ended with ' + code))
  for (let i = 0; i < 75 && child.exitCode === null; i++) {
    await delay(200)
    const next = await living()
    if (next) return next
  }
  throw Error('the contour raised no page, ask review.mjs ' + doc + ' --check')
}

let raising
createServer(async (req, res) => {
  const stop = (status, words = '') => { res.writeHead(status, { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' }); res.end(words) }
  try {
    if (req.headers.host !== door.host || (!local && req.headers['tailscale-user-login'] !== door.login)) return stop(403)
    const page = req.method === 'GET' && req.url === '/'
    const pulse = req.method === 'GET' && req.url.startsWith('/alive?')
    const answer = req.method === 'POST' && req.url === '/decide'
    if (!page && !pulse && !answer) return stop(404)
    if (answer && (req.headers.origin !== origin || req.headers['content-type'] !== 'application/json')) return stop(403)
    let body
    if (answer) {
      const parts = []
      let size = 0
      for await (const part of req) { size += part.length; if (size > 65536) return stop(413); parts.push(part) }
      body = Buffer.concat(parts)
    }
    const base = page || answer ? await (raising ??= raised().finally(() => { raising = undefined })) : await living()
    if (!base) return stop(409)
    const reply = await fetch(base + req.url, { method: req.method, body, redirect: 'error', headers: answer ? { 'content-type': 'application/json' } : {}, signal: AbortSignal.timeout(10000) })
    let out = Buffer.from(await reply.arrayBuffer())
    if (page) {
      const text = out.toString()
      if (!text.includes(title)) throw Error('the page of another document')
      out = Buffer.from(text.replace('</head>', () => PHONE))
    }
    if (answer) log('an answer, ' + reply.status)
    res.writeHead(reply.status, { 'Content-Type': reply.headers.get('content-type'), 'Cache-Control': 'no-store', 'X-Frame-Options': 'DENY', 'Referrer-Policy': 'no-referrer' })
    res.end(out)
  } catch (e) { log(e.message); stop(503, 'Страница с вопросами сейчас не отвечает. Обновите её через минуту.') }
}).listen(port, '127.0.0.1', () => { log('listening on ' + port); console.log(origin + '/') })
