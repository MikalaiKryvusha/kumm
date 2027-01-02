// The private pages of the owner's phone: which stand, and the start of those that do not.
// [TESTED: 2026-12-27 · five real 502 named, then started, all answer over HTTPS, the files of decisions unchanged · testcases/reports/2026-12-27_private_pages.md]
//   node tools/private_pages.mjs          asks every page over HTTPS, exit 1 when one is silent, changes nothing
//   node tools/private_pages.mjs start    starts the servers whose port nobody holds, then asks again
// Trigger: by hand, at the entry of a coordinator and after a reboot. Work: one request for each page, about three seconds.
//
// Five of these servers were gone on 27 December 2026 while STATUS.md told every new chat to keep them alive: they had been children of the chat that
// started them. So a start goes through WMI, such a process belongs to no chat. A port somebody holds is never touched: two writers to one file of
// decisions lose his answers.
import { execFileSync } from 'node:child_process'
import { connect } from 'node:net'
import { fileURLToPath } from 'node:url'
import path from 'node:path'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const round = (port, html, n) => ({ port, args: `tools/icon_review.mjs --port ${port} --html ${html} --out interviews/decisions/KrinikOblivionIcons_${n}.json --no-open --tailnet` })
// In the order of the start: the collection reads the rounds, so it comes last. `https` is the door of the phone when it is another port, null when there is none.
const PAGES = [
  { port: 50994, args: 'tools/komp_mod_audit.mjs' },
  { port: 50999, args: '.work/coord30/nexus30/server.mjs 50999' },              // 28 December, distinct file and version decisions
  { ...round(50974, 'reports/KrinikOblivionIcons_5.html', 5), https: null },
  round(50975, 'reports/KrinikOblivionIcons_6.html', 6),
  { port: 50976, args: 'tools/icon_gallery.mjs --port 50976 --https-port 50974 --tailnet', https: null },
  round(50978, '.work/coord11/round7.html', 7),
  round(50981, '.work/coord11/round8_ready.html', 8),
  round(50982, '.work/coord11/round9.html', 9),
  round(50983, '.work/coord11/round10.html', 10),
  round(50986, '.work/coord12/round11.html', 11),
  round(50987, '.work/coord12/round12.html', 12),
  round(50989, '.work/coord12/bone13.html', 13),
  { port: 50985, args: '.work/coord12/preview.mjs', page: '/index.html' },
  { port: 50990, args: 'serve.cjs 50990', cwd: '.work/coord14' },
  { port: 50991, args: 'testcases/tools/komp-film4/page.cjs 50991' },          // film 4
  { port: 50984, args: 'tools/choice_page.mjs .work/eyes_choice/list.json 50984' },   // the eyes of people, bug 359, until he has chosen
  { port: 50995, args: 'tools/phone_interview.mjs interviews/interview_076_komp070_roadmap.md 50995' },  // the newest interview that waits for him
  { port: 50998, args: '.work/team21/modpage/voices/serve.mjs' },                // voices and sounds of the game for the film, his choice of 27 December 2026
  { port: 50988, args: 'tools/icon_collection.mjs --port 50988 --tailnet --sources 50976,50978,50981,50982,50983,50986,50987', https: 50974 },
]

const held = port => new Promise(done => {
  const socket = connect(port, '127.0.0.1')
  socket.once('connect', () => { socket.destroy(); done(true) })
  socket.once('error', () => done(false))
})
const sleep = ms => new Promise(done => setTimeout(done, ms))
const host = () => JSON.parse(execFileSync('tailscale', ['status', '--json'], { encoding: 'utf8', windowsHide: true })).Self.DNSName.replace(/\.$/, '')

function start(page) {
  const quote = s => s.replaceAll("'", "''")
  const line = quote(`"${process.execPath}" ${page.args}`)
  const cwd = quote(path.join(ROOT, page.cwd ?? '.'))
  // ShowWindow 0: no console on the owner's screen.
  const code = `$s=New-CimInstance -ClassName Win32_ProcessStartup -ClientOnly -Property @{ShowWindow=[uint16]0}; ` +
    `$r=Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine='${line}';CurrentDirectory='${cwd}';ProcessStartupInformation=$s}; "$($r.ReturnValue) $($r.ProcessId)"`
  const [answer, pid] = execFileSync('powershell.exe', ['-NoProfile', '-Command', code], { encoding: 'utf8', windowsHide: true }).trim().split(' ')
  if (answer !== '0') throw Error(`Windows refused ${page.args}: ${answer}`)
  return pid
}

if (process.argv[2] === 'start') {
  for (const page of PAGES) {
    if (await held(page.port)) continue
    const pid = start(page)
    let up = false
    for (let i = 0; i < 60 && !up; i++) { await sleep(250); up = await held(page.port) }
    console.log(up ? 'started' : 'DOES NOT ANSWER', page.port, 'pid', pid, page.args)
  }
}
const name = host()
let silent = 0
for (const page of PAGES) {
  if (page.https === null) {
    const up = await held(page.port)
    silent += !up
    console.log(up ? 'ok    ' : 'SILENT', page.port, 'inside only', page.args)
    continue
  }
  const url = `https://${name}:${page.https ?? page.port}${page.page ?? '/'}`
  const said = await fetch(url, { signal: AbortSignal.timeout(15000) }).then(async r => `${r.status} ${(await r.text()).match(/<title>([^<]*)/)?.[1] ?? ''}`, e => String(e.cause?.code ?? e.message))
  silent += !said.startsWith('200')
  console.log(said.startsWith('200') ? 'ok    ' : 'SILENT', page.port, url, said)
}
process.exitCode = silent ? 1 : 0
