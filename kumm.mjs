#!/usr/bin/env node
// ============================================================================
//  KUMM - Krinik Universal Mod Manager
//  Моды с Nexus через отладочный порт Chrome (CDP).
//
//  Зачем: Nexus закрыт Cloudflare - curl/fetch получают 403, а живой Chrome
//  проходит. Скрипт поднимает отдельный Chrome с --remote-debugging-port,
//  ходит по страницам модов из modpack.json, сравнивает версии с библиотекой
//  и качает файлы под твоим аккаунтом. Игра любая: слаг берётся из манифеста
//  или флага --game.
//
//  Профиль отдельный (не твой основной): с Chrome 136+ отладочный порт на
//  профиле по умолчанию игнорируется. Логинишься один раз - куки живут в
//  профиле и переживают перезапуск.
//
//  Зависимостей нет: Node 22+ уже умеет WebSocket и fetch.
//
//  Команды
//    launch                    поднять Chrome и открыть Nexus
//    login                     открыть страницу входа и ждать авторизации
//    status                    жив ли порт, под кем залогинены
//    check [--json]            сверить версии в библиотеке с Nexus
//    update [modId...]         скачать всё, что разошлось, в --out
//    files <modId>             файлы мода: fileId, версия, дата, размер
//    get <modId> [fileId]      скачать файл (без fileId - главный)
//    changelog <modId>         changelog со страницы мода
//    eval <url> <js>           выполнить JS на странице и вернуть результат
//    close                     закрыть отладочный Chrome
//
//  Общие флаги
//    --game <slug>   слаг игры на Nexus, если нет манифеста
//    --root <dir>    корень сборки (по умолчанию текущая папка)
//    --manifest <f>  путь к манифесту (по умолчанию <root>/modpack.json)
//    --out <dir>     куда складывать скачанное (по умолчанию mods)
//    --port, --profile, --settle, --variant
//
//  Примеры
//    kumm launch
//    kumm check
//    kumm files 3603 --game palworld
//    kumm get 3603 --out mods/_incoming
// ============================================================================

import { spawn } from 'node:child_process'
import { setTimeout as sleep } from 'node:timers/promises'
import { readFile, writeFile, readdir, mkdir, stat } from 'node:fs/promises'
import { existsSync, realpathSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import os from 'node:os'

// --------------------------------------------------------------------------
//  Аргументы и настройки
// --------------------------------------------------------------------------

// Флаги со значением; остальное - позиционные аргументы.
const VALUE_FLAGS = new Set(['out', 'game', 'port', 'profile', 'settle', 'manifest', 'root', 'variant'])

function parseArgv(argv) {
  const args = [], flags = {}
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i]
    if (!a.startsWith('--')) { args.push(a); continue }
    const name = a.slice(2)
    if (VALUE_FLAGS.has(name)) flags[name] = argv[++i]
    else flags[name] = true
  }
  return { args, flags }
}

const [, , cmd, ...rest] = process.argv
const { args, flags } = parseArgv(rest)

const PORT = Number(flags.port || process.env.NEXUS_CDP_PORT || 9222)

// Профиль общий для всех игр: логин на Nexus один. Живёт в LOCALAPPDATA, а не
// в TEMP, чтобы очистка временных файлов не разлогинивала.
const PROFILE = flags.profile || process.env.NEXUS_CDP_PROFILE ||
  path.join(process.env.LOCALAPPDATA || os.homedir(), 'nexus-cdp', 'profile')

const CHROME = process.env.CHROME_PATH || [
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
  path.join(process.env.LOCALAPPDATA || '', 'Google\\Chrome\\Application\\chrome.exe'),
].find(p => p && existsSync(p))

// Корень сборки - текущая папка: инструмент лежит где угодно, хоть в
// глобальном npm, и работает с той сборкой, из которой его позвали.
const ROOT = path.resolve(flags.root || process.cwd())
const MANIFEST = path.resolve(ROOT, flags.manifest || 'modpack.json')

// Слаг игры на Nexus: --game > modpack.json "nexusGame" > имя папки проекта.
let GAME = flags.game || process.env.NEXUS_GAME || null
async function gameSlug() {
  if (GAME) return GAME
  try {
    const m = JSON.parse(await readFile(MANIFEST, 'utf8'))
    if (m.nexusGame) return (GAME = m.nexusGame)
  } catch {}
  die('не понял, какая игра: добавь "nexusGame" в modpack.json или передай --game')
}

const log = (...a) => console.log(...a)
const warn = (...a) => console.log('  [warn]', ...a)
const die = m => { console.error('  [error]', m); process.exit(1) }

// --------------------------------------------------------------------------
//  CDP: один сокет на браузер, вкладки - через flat-сессии.
// --------------------------------------------------------------------------

class Cdp {
  #ws; #id = 0; #pending = new Map(); #listeners = []

  static async connect(port = PORT) {
    const info = await fetch(`http://127.0.0.1:${port}/json/version`)
      .then(r => r.json())
      .catch(() => null)
    if (!info) return null
    const cdp = new Cdp()
    await cdp.#open(info.webSocketDebuggerUrl)
    return cdp
  }

  #open(url) {
    return new Promise((resolve, reject) => {
      this.#ws = new WebSocket(url)
      this.#ws.onopen = () => resolve()
      this.#ws.onerror = e => reject(new Error('websocket: ' + (e.message || 'failed')))
      this.#ws.onmessage = ev => {
        const msg = JSON.parse(ev.data)
        if (msg.id && this.#pending.has(msg.id)) {
          const { resolve, reject } = this.#pending.get(msg.id)
          this.#pending.delete(msg.id)
          msg.error ? reject(new Error(msg.error.message)) : resolve(msg.result)
        } else if (msg.method) {
          for (const fn of this.#listeners) fn(msg)
        }
      }
    })
  }

  on(fn) { this.#listeners.push(fn); return () => {
    this.#listeners = this.#listeners.filter(f => f !== fn)
  } }

  send(method, params = {}, sessionId) {
    const id = ++this.#id
    const payload = JSON.stringify({ id, method, params, ...(sessionId && { sessionId }) })
    return new Promise((resolve, reject) => {
      // Таймер снимаем при ответе и держим unref: иначе процесс не завершится,
      // пока не истекут все висящие таймауты.
      const timer = setTimeout(() => {
        this.#pending.delete(id)
        reject(new Error(`timeout: ${method}`))
      }, 120_000)
      timer.unref?.()
      this.#pending.set(id, {
        resolve: v => { clearTimeout(timer); resolve(v) },
        reject: e => { clearTimeout(timer); reject(e) },
      })
      this.#ws.send(payload)
    })
  }

  close() { try { this.#ws.close() } catch {} }
}

// Разметка Nexus частично уехала в shadow DOM веб-компонентов, поэтому поиск
// элементов идёт рекурсивно по всем теневым корням. Вставляется в page.eval.
const DEEP_CLICK = `
  const deepAll = (root, sel) => {
    const out = [];
    const walk = r => {
      out.push(...r.querySelectorAll(sel));
      for (const el of r.querySelectorAll('*')) if (el.shadowRoot) walk(el.shadowRoot);
    };
    walk(root);
    return out;
  };
`

// Вкладка живёт ровно на время работы fn и закрывается за собой.
async function withPage(cdp, fn) {
  // background: true - вкладка не активируется и окно Chrome не лезет поверх
  // всего, пока идёт обход страниц.
  const { targetId } = await cdp.send('Target.createTarget', { url: 'about:blank', background: true })
  const { sessionId } = await cdp.send('Target.attachToTarget', { targetId, flatten: true })
  const page = {
    sessionId,
    targetId,
    async goto(url, settleMs = 2500) {
      await cdp.send('Page.enable', {}, sessionId)
      await cdp.send('Page.navigate', { url }, sessionId)
      await sleep(settleMs)
      await page.dismissBanners()
    },
    async eval(expression) {
      const r = await cdp.send('Runtime.evaluate', {
        expression, returnByValue: true, awaitPromise: true,
      }, sessionId)
      if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || 'eval failed')
      return r.result.value
    },
    // Настоящий клик мышью. Синтетический el.click() не даёт "жеста
    // пользователя", и Chrome глушит инициированную им загрузку.
    async clickAt(x, y) {
      const base = { x, y, button: 'left', clickCount: 1, buttons: 1 }
      await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', ...base, buttons: 0 }, sessionId)
      await cdp.send('Input.dispatchMouseEvent', { type: 'mousePressed', ...base }, sessionId)
      await sleep(60)
      await cdp.send('Input.dispatchMouseEvent', { type: 'mouseReleased', ...base }, sessionId)
    },
    // Ищет кнопку по тексту сквозь shadow DOM, подводит её в зону видимости и
    // возвращает координаты центра.
    async locate(rootExpr, reSource) {
      return page.eval(`(()=>{
        ${DEEP_CLICK}
        const root = ${rootExpr};
        if (!root) return null;
        const hit = deepAll(root, 'a,button').find(e => ${reSource}.test((e.textContent || '').trim()));
        if (!hit) return null;
        hit.scrollIntoView({ block: 'center', behavior: 'instant' });
        const r = hit.getBoundingClientRect();
        if (!r.width || !r.height) return null;
        return { x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2), text: (hit.textContent || '').trim().slice(0, 40) };
      })()`)
    },
    async dismissBanners() {
      await page.eval(`(()=>{
        for (const id of ['CybotCookiebotDialogBodyButtonDecline',
                          'CybotCookiebotDialogBodyLevelButtonLevelOptinDeclineAll']) {
          const b = document.getElementById(id); if (b) b.click();
        }
        return true;
      })()`).catch(() => {})
    },
  }
  try { return await fn(page) }
  finally { await cdp.send('Target.closeTarget', { targetId }).catch(() => {}) }
}

// --------------------------------------------------------------------------
//  Запуск / остановка Chrome
// --------------------------------------------------------------------------

async function cdpAlive(port = PORT) {
  return !!(await fetch(`http://127.0.0.1:${port}/json/version`).then(r => r.json()).catch(() => null))
}

async function launch({ url } = {}) {
  url ??= `https://www.nexusmods.com/${await gameSlug()}`
  if (await cdpAlive()) { log(`  Chrome уже поднят на :${PORT}`); return }
  if (!CHROME) die('chrome.exe не найден - задай CHROME_PATH')
  await mkdir(PROFILE, { recursive: true })
  const child = spawn(CHROME, [
    `--remote-debugging-port=${PORT}`,
    `--user-data-dir=${PROFILE}`,
    '--no-first-run',
    '--no-default-browser-check',
    '--start-maximized',
    url,
  ], { detached: true, stdio: 'ignore' })
  child.unref()
  for (let i = 0; i < 40; i++) {
    await sleep(500)
    if (await cdpAlive()) { log(`  Chrome поднят на :${PORT}, профиль ${PROFILE}`); return }
  }
  die('Chrome не поднял отладочный порт')
}

async function close() {
  const cdp = await Cdp.connect()
  if (!cdp) { log('  Chrome и так не запущен'); return }
  await cdp.send('Browser.close').catch(() => {})
  cdp.close()
  log('  Chrome закрыт')
}

async function need() {
  const cdp = await Cdp.connect()
  if (!cdp) die(`нет CDP на :${PORT} - сначала "node _config/nexus.mjs launch"`)
  return cdp
}

// --------------------------------------------------------------------------
//  Страницы Nexus
// --------------------------------------------------------------------------

const modUrl = id => `https://www.nexusmods.com/${GAME}/mods/${id}`

async function whoami(cdp) {
  // На странице мода шапка с именем отрисована всегда; на лендинге игры - нет.
  const probe = await library()
    .then(l => l.mods.find(m => m.nexusId)?.nexusId)
    .catch(() => null)
  return withPage(cdp, async page => {
    await page.goto(probe ? modUrl(probe) : `https://www.nexusmods.com/${GAME}`, 3000)
    return page.eval(`(()=>{
      const t = document.body.innerText;
      const byLink = [...document.querySelectorAll('a[href*="/users/"]')]
        .map(a => (a.textContent || '').trim())
        .find(s => s && s.length < 30 && !/^my /i.test(s) && !/profile|users|sign|account/i.test(s));
      const m = t.match(/\\n([A-Za-z0-9_\\-]{3,30})\\n(?:Premium|Member|Supporter)\\n/);
      const byImg = document.querySelector('img[alt*="avatar" i]')?.getAttribute('alt') || null;
      // Сначала имя рядом со статусом аккаунта: ссылок на /users/ в шапке
      // много, и половина из них - пункты меню вроде "Download history".
      return {
        loggedIn: !t.includes('\\nLog in\\n'),
        user: (m ? m[1] : null) || byLink || byImg,
      };
    })()`)
  })
}

// Шапка мода: версия, даты, автор.
async function modInfo(cdp, id) {
  return withPage(cdp, async page => {
    await page.goto(modUrl(id), 3000)
    return page.eval(`(()=>{
      const t = document.body.innerText;
      const pick = l => { const m = t.match(new RegExp("(?:^|\\\\n)" + l + "\\\\n([^\\\\n]+)")); return m ? m[1].trim() : null; };
      return {
        name: document.title.replace(/ at .*Nexus.*$/, ''),
        version: pick('Version'),
        updated: pick('Last updated'),
        uploaded: pick('Original upload'),
        author: pick('Created by'),
      };
    })()`)
  })
}

// Changelog спрятан в свёрнутом <dt>Changelogs</dt> - раскрываем кликом.
async function changelog(cdp, id, limit = 1200) {
  return withPage(cdp, async page => {
    await page.goto(`${modUrl(id)}?tab=logs`, 3000)
    return page.eval(`(async()=>{
      const dt = [...document.querySelectorAll('dt')].find(d => d.textContent.trim().startsWith('Changelogs'));
      if (!dt) return null;
      try { (dt.firstElementChild || dt).click(); } catch {}
      await new Promise(r => setTimeout(r, 2000));
      const dd = dt.nextElementSibling;
      return dd ? dd.textContent.replace(/\\s*\\n\\s*/g, '\\n').trim().slice(0, ${limit}) : null;
    })()`)
  })
}

// Список файлов. Вкладка Files - это аккордеон: у каждого <dt> лежат готовые
// data-атрибуты (id, имя, версия, размер, дата), а кнопки скачивания - в
// соседнем <dd>. Разбирать текст карточки не нужно и ненадёжно: секции
// сворачиваются, и innerText у скрытых пропадает.
async function listFiles(cdp, id) {
  return withPage(cdp, async page => {
    await page.goto(`${modUrl(id)}?tab=files`, 3500)
    return page.eval(`(()=>{
      const dts = [...document.querySelectorAll('dt[data-id][data-name]')];
      const oldHead = [...document.querySelectorAll('h2,h3,h4')]
        .find(h => /^old files/i.test(h.textContent.trim()));
      const cards = dts.map(dt => ({
        fileId: dt.dataset.id,
        name: dt.dataset.name,
        version: dt.dataset.version || null,
        uploaded: dt.dataset.date
          ? new Date(Number(dt.dataset.date) * 1000).toISOString().replace(/\\.\\d+Z$/, 'Z')
          : null,
        sizeKb: dt.dataset.size || null,
        old: !!(oldHead && (oldHead.compareDocumentPosition(dt) & Node.DOCUMENT_POSITION_FOLLOWING)),
      }));
      if (!cards.length) {
        const t = document.body.innerText;
        const i = t.indexOf('Main files');
        return { cards: [], raw: i >= 0 ? t.slice(i, i + 600) : null };
      }
      return { cards };
    })()`)
  })
}

// Ссылку на файл берём тем же путём, что и сам сайт: legacy-эндпоинт
// GenerateDownloadUrl отдаёт подписанный адрес CDN и бесплатному аккаунту.
// Новый UI прячет кнопку в shadow DOM веб-компонента, а её клик к запросу за
// файлом почему-то не приводит - через API и надёжнее, и быстрее.
async function resolveDownloadUrl(cdp, modId, fileId) {
  return withPage(cdp, async page => {
    await page.goto(`${modUrl(modId)}?tab=files`, 3000)
    return page.eval(`(async()=>{
      const gid = window.current_game_id;
      if (!gid) return { err: 'на странице нет current_game_id' };
      const r = await fetch('/Core/Libs/Common/Managers/Downloads?GenerateDownloadUrl', {
        method: 'POST',
        credentials: 'include',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
          'X-Requested-With': 'XMLHttpRequest',
        },
        body: 'fid=${fileId}&game_id=' + gid,
      });
      if (!r.ok) return { err: 'GenerateDownloadUrl вернул ' + r.status };
      const j = await r.json().catch(() => null);
      if (!j || !j.url) return { err: 'в ответе нет url: ' + JSON.stringify(j).slice(0, 200) };
      return { url: j.url, gameId: gid };
    })()`)
  })
}

// Имя в библиотеке: "<имя файла> <modId> <версия> <дата загрузки> <токен>.<ext>".
// Так называет файлы Nexus, и на эту форму опираются маски source.archive и
// разбор parseArchive ниже.
const token = () => Array.from({ length: 9 }, () =>
  'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'[Math.floor(Math.random() * 62)]).join('')

function libraryName(card, modId, ext) {
  const stamp = (card.uploaded || '').replace(/:\d\d(\.\d+)?Z$/, 'Z').replace(/:/g, '-')
  // Версия - одним словом: Nexus допускает "1.2 beta", "1.0 (Steam)", а разбор
  // (parseArchive здесь и его зеркало в Deploy-ModPack.ps1) ждёт версию ровно
  // между modId и датой - имя с пробелом в версии не читалось назад, и движок
  // не узнавал собственный скачанный файл (круговая проверка 2026-10-14,
  // test-archive-roundtrip.mjs).
  const version = String(card.version ?? '0').trim().replace(/\s+/g, '_') || '0'
  return [card.name, modId, version, stamp, token()].join(' ') + ext
}

// Скачивание: ссылку берём через сайт (сессия и куки живут в Chrome), а сам
// файл тянем уже из Node - подписанный адрес CDN отдаётся кому угодно.
async function download(cdp, modId, fileId, outDir, { card = null } = {}) {
  const dest = path.resolve(ROOT, outDir)
  await mkdir(dest, { recursive: true })

  const link = await resolveDownloadUrl(cdp, modId, fileId)
  if (link.err) throw new Error(link.err)

  const res = await fetch(link.url)
  if (!res.ok) throw new Error(`CDN ответил ${res.status} ${res.statusText}`)

  // Имя файла: из карточки на Nexus, иначе - из Content-Disposition.
  const cd = res.headers.get('content-disposition') || ''
  const fromHeader = decodeURIComponent((cd.match(/filename\*?=(?:UTF-8'')?"?([^";]+)/i) || [])[1] || '')
  const ext = path.extname(fromHeader) || '.zip'
  const name = card ? libraryName(card, modId, ext) : (fromHeader || `${modId}-${fileId}${ext}`)

  const target = path.join(dest, name)
  await writeFile(target, Buffer.from(await res.arrayBuffer()))
  const { size } = await stat(target)
  return { file: name, dir: dest, bytes: size }
}

// --------------------------------------------------------------------------
//  Библиотека: что лежит локально
// --------------------------------------------------------------------------

// "Camera Control 1.0.0 3659 1.0.0 2026-07-12T21-35Z c9QVrj0bZ.zip"
//                          ^id   ^version ^дата загрузки
const globToRe = g => new RegExp(
  '^' + g.replace(/[.+^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*').replace(/\?/g, '.') + '$', 'i')

// Вторая схема: так называет файл сама кнопка Download на Nexus, и библиотека,
// собранная руками через сайт, лежит именно в ней:
// "Better Sneak v3-1921-3-5-1747646868.zip" -> id 1921, версия 3.5, метка времени.
//              ^id ^версия ^дата загрузки (секунды Unix)
// Имя файла само может содержать дефисы (" - Remastered", "2x - Shades"), поэтому
// id ищем как ЛЕВЕЙШИЙ сегмент из цифр, у которого весь хвост до метки — версия.
// Метка обязательна: без неё сверять нечего, а sameFile сравнивает именно даты.
// Число в ней то же, что сайт отдаёт в dt.dataset.date, так что сравнение точное.
const isVersionPart = s => /^[vV]?\d+[A-Za-z]?$/.test(s) || /^[A-Za-z]$/.test(s)

function parseNexusName(base) {
  const parts = base.replace(/ \(\d+\)$/, '').split('-')   // " (1)" - дубль скачивания
  const last = parts[parts.length - 1]
  if (parts.length < 3 || !/^\d{10}$/.test(last)) return null
  for (let i = 1; i < parts.length - 1; i++) {
    if (!/^\d{1,6}$/.test(parts[i])) continue
    const version = parts.slice(i + 1, parts.length - 1)
    if (!version.length || !version.every(isVersionPart)) continue
    return {
      modId: parts[i],
      version: version.join('.'),
      uploaded: new Date(Number(last) * 1000).toISOString().replace(/\.\d+Z$/, 'Z'),
    }
  }
  return null
}

function parseArchive(fileName) {
  const base = path.basename(fileName, path.extname(fileName))
  const parts = base.split(' ')
  // Якорь - МЕТКА ВРЕМЕНИ, а не длина id. Она стоит на фиксированном месте от
  // modId (схема libraryName: "<имя> <modId> <версия> <дата> <токен>"), тогда
  // как само имя файла произвольно и запросто содержит и числа, и точки
  // ("Camera Control 1.0.4 3659 1.0.4 ...", "Palworld - ... (No VRR) 2972 13 ...").
  // Раньше здесь искался modId из РОВНО четырёх цифр: это работало для Palworld
  // (id 2972..3762) и молча не находило ничего у игр с короткими id - у Conan
  // Exiles Enhanced они одно- и двузначные (1, 29, 41), то есть НИ ОДИН его
  // архив не опознавался.
  for (let i = 2; i < parts.length; i++) {
    if (/^\d{4}-\d{2}-\d{2}T/.test(parts[i]) && /^\d+$/.test(parts[i - 2])) {
      return { modId: parts[i - 2], version: parts[i - 1], uploaded: parts[i] }
    }
  }
  return parseNexusName(base)
}

// Наружу - только разбор имён: чистые функции без сети и диска, их и проверяют.
// Импорт этого файла CLI не запускает: диспетчер внизу стоит под IS_MAIN
// (запуск-гард, 2026-10-14) - тест-раннер может импортировать.
export { parseArchive, parseNexusName }

async function library() {
  const manifest = JSON.parse(await readFile(MANIFEST, 'utf8'))
  // resolve, а не join: библиотека скачанного может лежать вне сборки, и тогда
  // "library" в манифесте - абсолютный путь.
  const modsDir = path.resolve(ROOT, manifest.library || 'mods')
  // Нет папки библиотеки (её убрали или сборку восстанавливают с нуля) - это пустая
  // библиотека: check покажет все моды отсутствующими, update скачает их все.
  let entries = []
  try { entries = await readdir(modsDir, { withFileTypes: true }) }
  catch (e) {
    if (e.code !== 'ENOENT') throw e
    console.log(`  библиотеки ${modsDir} нет - считаю её пустой`)
  }
  const files = entries
    .filter(d => d.isFile())
    .map(d => ({ file: d.name, ...(parseArchive(d.name) || {}) }))
    .filter(x => x.modId)

  const mods = manifest.mods
    .filter(m => m.nexusId)
    .map(m => ({
      name: m.name,
      nexusId: String(m.nexusId),
      manifestVersion: m.version,
      enabled: m.enabled !== false,
      // Маска source.archive, если она есть, решает, какой файл этого мода наш:
      // один modId на Nexus часто отдаёт несколько РАЗНЫХ файлов (ArmorSkills x2
      // и x10 с одной страницы, UORP и его Deluxe-дополнение). Без маски - первый
      // файл с этим id, как было; не совпала ни с чем - тоже откат на id, иначе
      // опечатка в маске молча превратила бы мод в "архива нет".
      archive: (m.source?.archive
        && files.find(f => f.modId === String(m.nexusId) && globToRe(m.source.archive).test(f.file)))
        || files.find(f => f.modId === String(m.nexusId)) || null,
    }))

  // Базовый Engine.ini приезжает архивом с Nexus, но модом в manifest.mods не
  // числится - находим его по той же маске, что использует деплой.
  if (manifest.engineIni?.base) {
    const ini = files.find(f => globToRe(manifest.engineIni.base).test(f.file))
    if (ini && !mods.some(m => m.nexusId === ini.modId)) mods.push({
      name: `${path.parse(manifest.engineIni.base).name.replace(/\*.*$/, '').trim()} (engineIni)`,
      nexusId: ini.modId,
      manifestVersion: null,
      enabled: true,
      archive: ini,
    })
  }
  return { manifest, modsDir, mods }
}

async function check({ json = false } = {}) {
  const cdp = await need()
  const { mods } = await library()
  const rows = []
  for (const m of mods) {
    process.stderr.write(`  ... ${m.name}\n`)
    let card = null, info = null
    try {
      info = await modInfo(cdp, m.nexusId)
      const { cards } = await listFiles(cdp, m.nexusId)
      card = pickCard(cards, m.archive, m.nexusId)
    } catch (e) { warn(`${m.name}: ${e.message}`) }
    rows.push({
      mod: m.name,
      id: m.nexusId,
      have: m.archive?.version ?? '?',
      remote: card?.version ?? info?.version ?? '?',
      updated: info?.updated ?? '?',
      stale: card ? !sameFile(m.archive, card) : false,
      enabled: m.enabled,
      file: m.archive?.file ?? null,
    })
  }
  cdp.close()
  if (json) { log(JSON.stringify(rows, null, 2)); return rows }

  const w = a => Math.max(...rows.map(r => String(r[a]).length), a.length)
  const pad = (s, n) => String(s).padEnd(n)
  log('')
  log(`  ${pad('mod', w('mod'))}  ${pad('id', 5)}  ${pad('have', w('have'))}  ${pad('nexus', w('remote'))}  updated`)
  for (const r of rows) {
    const flag = r.stale ? '!' : ' '
    log(`${flag} ${pad(r.mod, w('mod'))}  ${pad(r.id, 5)}  ${pad(r.have, w('have'))}  ${pad(r.remote, w('remote'))}  ${r.updated}`)
  }
  const stale = rows.filter(r => r.stale)
  log('')
  log(`  ${stale.length} из ${rows.length} с обновлением${stale.length ? ': ' + stale.map(r => r.mod).join(', ') : ''}`)
  return rows
}

const norm = v => String(v ?? '').replace(/^v/i, '').trim()
const squash = s => String(s ?? '').toLowerCase().replace(/[^a-z0-9]+/g, '')

// Дата загрузки надёжнее версии: авторы перезаливают файл, не трогая номер
// (WorldSettingsUnlocker), и наоборот - в шапке мода версия своя, а у файла
// своя (PauseOnMenu: 1.0 против 1.0.0). Обе даты приводим к минуте.
const stamp = s => String(s ?? '').replace(/[-:]/g, '').replace(/T(\d{4}).*$/, 'T$1')
const sameFile = (archive, card) =>
  !!archive && !!card && stamp(archive.uploaded) === stamp(card.uploaded)

// У мода бывает несколько главных файлов - Steam/Gamepass, Capped/обычный,
// разные пресеты. Берём тот, что ближе к уже лежащему в библиотеке; если в
// библиотеке пусто - самый свежий.
// Совпадение по имени выбирает ВАРИАНТ (Steam/Gamepass, Capped/обычный), а не
// файл: автор может однажды вписать версию в имя и потом перестать - тогда
// точное имя держалось бы за старый файл вечно (Bosses My New Besties, баг 14:
// «BossesMyNewBesties 3.0» против свежих «BossesMyNewBesties» 3.0.2). Род файла -
// имя без хвостовой версии; из того же рода берём самый свежий.
// [TESTED: 2026-10-15 · test-pick-card.mjs 19/19, кейс бага 14 красный до правки · testcases/reports/2026-10-15_engine-small-bugs-06-14-46.md]
function newestOfKind(pool, hit) {
  const kind = c => squash(String(c.name ?? '').replace(/[\s_-]*v?\d+(?:[._]\d+)*\s*$/i, ''))
  const k = kind(hit)
  return pool.filter(c => kind(c) === k)
    .sort((a, b) => (b.uploaded || '').localeCompare(a.uploaded || ''))[0] ?? hit
}

function pickCard(cards, archive, modId, prefer = null) {
  const main = cards.filter(c => !c.old)
  const pool = main.length ? main : cards
  if (!pool.length) return null
  if (prefer) {
    const hit = pool.find(c => squash(c.name).includes(squash(prefer)))
    if (hit) return hit
  }
  if (archive?.file) {
    // Отрезаем служебный хвост имени и берём только имя файла, как его писал
    // автор: в нашей схеме оно до " <id> ", в схеме Nexus - до "-<id>-".
    const noExt = path.basename(archive.file, path.extname(archive.file))
    const oldBase = squash(noExt.split(` ${modId} `)[0].split(`-${modId}-`)[0])
    const exact = pool.find(c => squash(c.name) === oldBase)
    if (exact) return newestOfKind(pool, exact)
    // Иначе - у кого длиннее общий префикс с прежним именем, а при равном
    // префиксе - чьё имя ближе по длине. Это и отсекает лишние довески:
    // "(Gamepass)" против "(Steam)", "1.0.8 Capped" против "1.0.8".
    const scored = pool.map(c => {
      const n = squash(c.name)
      let i = 0
      while (i < n.length && i < oldBase.length && n[i] === oldBase[i]) i++
      return { c, prefix: i, drift: Math.abs(n.length - oldBase.length) }
    }).sort((a, b) => b.prefix - a.prefix || a.drift - b.drift)
    if (scored[0].prefix > 0) return newestOfKind(pool, scored[0].c)
  }
  return [...pool].sort((a, b) => (b.uploaded || '').localeCompare(a.uploaded || ''))[0]
}

// Скачать главный файл каждого мода, у которого версия на Nexus разошлась с
// библиотекой. Кладём в отдельную папку: подменять архивы в библиотеке - шаг
// осознанный, старое уезжает в mods/OLD руками или скриптом деплоя.
async function update({ outDir = null, only = null } = {}) {
  const cdp = await need()
  const { mods, modsDir } = await library()
  // Скачанное складываем в библиотеку, а не в папку сборки: сборка - это
  // манифест и правленые исходники, чужие архивы ей не принадлежат.
  outDir ??= path.join(modsDir, '_incoming')
  const targets = mods.filter(m =>
    (!only || only.includes(m.nexusId) || only.includes(m.name)))
  const done = [], skipped = [], failed = []

  for (const m of targets) {
    try {
      const { cards } = await listFiles(cdp, m.nexusId)
      const card = pickCard(cards, m.archive, m.nexusId, flags.variant)
      if (!card) { failed.push(`${m.name}: не нашёлся главный файл`); continue }

      const have = m.archive?.version ?? null
      if (sameFile(m.archive, card)) { skipped.push(`${m.name} (v${have})`); continue }

      log(`  ${m.name}: ${have ?? '-'} -> ${card.version}   [${card.name}]`)
      const r = await download(cdp, m.nexusId, card.fileId, outDir, { card })
      done.push(`${m.name}  ${r.file}  (${Math.round(r.bytes / 1024)} KB)`)
    } catch (e) {
      failed.push(`${m.name}: ${e.message}`)
    }
  }
  cdp.close()

  log('')
  log(`  скачано (${done.length}):`); for (const d of done) log('    ' + d)
  if (skipped.length) { log(`  уже актуальны (${skipped.length}): ${skipped.join(', ')}`) }
  if (failed.length) { log(`  не вышло (${failed.length}):`); for (const f of failed) log('    ' + f) }
  log('')
  log(`  файлы в ${path.resolve(ROOT, outDir)}`)
  log('  Переносить к остальным архивам осознанно, а отработавшие убирать в OLD/:')
  log('  подмена версии в библиотеке - это решение, а не побочный эффект загрузки.')
  return { done, skipped, failed }
}

// --------------------------------------------------------------------------
//  CLI
// --------------------------------------------------------------------------

// Диспетчер - только при запуске файла как программы: импорт (тест-раннер, другой модуль) не должен
// запускать CLI. Раньше импорт падал в default и печатал шапку в чужой вывод - юнит-тест было не написать
// (пункт беклога «запуск-гард»). Путь сверяется настоящий (realpath): глобальный npm зовёт файл через ярлык;
// на Windows - без учёта регистра (буква диска).
const samePath = (a, b) => process.platform === 'win32' ? a.toLowerCase() === b.toLowerCase() : a === b
const IS_MAIN = (() => {
  // argv[1] чужого раннера может не быть файлом - тогда это точно не запуск kumm
  try { return !!process.argv[1] && samePath(realpathSync(path.resolve(process.argv[1])), realpathSync(fileURLToPath(import.meta.url))) }
  catch { return false }
})()

if (IS_MAIN) {
  // Всё, что ходит на Nexus, работает в контексте конкретной игры.
  if (!['close', 'help', undefined].includes(cmd)) await gameSlug()

  switch (cmd) {
    case 'launch': await launch(); break

    case 'close': await close(); break

    case 'login': {
      await launch({ url: 'https://users.nexusmods.com/auth/sign_in' })
      log('  Залогинься в открывшемся окне, потом: node _config/nexus.mjs status')
      break
    }

    case 'status': {
      if (!(await cdpAlive())) { log(`  CDP на :${PORT} не отвечает`); break }
      const cdp = await need()
      const who = await whoami(cdp)
      cdp.close()
      log(who.loggedIn ? `  залогинен: ${who.user ?? '(имя не прочиталось)'}` : '  не залогинен')
      break
    }

    case 'check': await check({ json: !!flags.json }); break

    case 'update':
      // Без --out решает update: скачанное едет в _incoming внутри библиотеки.
      await update({ outDir: flags.out || null, only: args.length ? args : null })
      break

    case 'files': {
      const id = args[0] || die('нужен modId')
      const cdp = await need()
      const r = await listFiles(cdp, id)
      cdp.close()
      if (!r.cards.length) { log('  карточки файлов не разобрались. Сырой текст:'); log(r.raw); break }
      for (const c of r.cards) {
        log(`  ${c.old ? 'old ' : 'MAIN'}  file_id=${c.fileId}  v${c.version ?? '?'}  ${c.uploaded ?? ''}  ${c.sizeKb ?? '?'}KB  ${c.name}`)
      }
      break
    }

    case 'get': {
      const [modId, fileIdArg] = args
      if (!modId) die('нужно: get <modId> [fileId] [--out mods]')
      const cdp = await need()
      const { cards } = await listFiles(cdp, modId)
      // Без явного fileId берём главный файл: свежайший из секции Main files.
      const card = fileIdArg
        ? cards.find(c => c.fileId === String(fileIdArg))
        : cards.filter(c => !c.old).sort((a, b) => (b.uploaded || '').localeCompare(a.uploaded || ''))[0]
      if (!card) { cdp.close(); die(`файл не найден у мода ${modId}`) }
      log(`  качаю: ${card.name}  v${card.version}  (file_id=${card.fileId})`)
      const outDir = flags.out || (await library()).modsDir
      const r = await download(cdp, modId, card.fileId, outDir, { card })
      cdp.close()
      log(`  готово: ${r.file}  (${Math.round(r.bytes / 1024)} KB)`)
      log(`  куда:   ${r.dir}`)
      break
    }

    case 'eval': {
      const [url, ...js] = args
      if (!url || !js.length) die('нужно: eval <url> <js>')
      const cdp = await need()
      const out = await withPage(cdp, async page => {
        await page.goto(url, Number(flags.settle || 3000))
        return page.eval(js.join(' '))
      })
      cdp.close()
      log(typeof out === 'string' ? out : JSON.stringify(out, null, 2))
      break
    }

    case 'changelog': {
      const id = args[0] || die('нужен modId')
      const cdp = await need()
      log(await changelog(cdp, id) ?? '  changelog не найден')
      cdp.close()
      break
    }

    // Справка - шапка файла (комментарий до первой строки кода), один источник списка команд; README и
    // switch сверяет с ней test-help-commands.mjs. Раньше печатались ВСЕ комментарии файла с первой
    // колонки - 109 строк вперемешку со служебными («A real help command», беклог STATUS).
    default: {
      const lines = (await readFile(fileURLToPath(import.meta.url), 'utf8')).split(/\r?\n/).slice(1)
      const end = lines.findIndex(l => !l.startsWith('//'))
      log(lines.slice(0, end < 0 ? lines.length : end).join('\n'))
    }
  }
}
