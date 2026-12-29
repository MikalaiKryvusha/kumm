#!/usr/bin/env node
// Status board of the agent team: one board, every session edits only its own row.
//
// The board is TEAM_STATUS.md in the KUMM root, outside git. Rules: TEAM_CONSTITUTION.md, section 4.
// The core (lock file, atomic replacement, row rewrite) comes from KAGO tools/team-board.mjs.
//
// What differs from KAGO, and why:
//   - All sessions start in the one KUMM folder, so a folder name cannot tell them apart. A row is bound to the
//     session id that Claude Code puts into CLAUDE_CODE_SESSION_ID. Another session is refused.
//   - The board is found from this file. KUMM has a single checkout, and the feature folders under .work belong to
//     other repositories, so asking git from there would lead to the wrong root.
//   - The game is locked by _tools/machine-lock.mjs, which other projects use too. `show` prints its state and the
//     board keeps no second copy of it.
//
// Usage (from any folder):
//   node D:/work/ai_sandbox/KUMM/tools/team-board.mjs show
//   ... join <seat> --session "<window name [ref]>" --work "[area] <outcome>" --branch "<branch>"
//   ... set [--busy|--blocked] [--doing "..."] [--waiting "<seat>: what"] [--work "..."] [--branch "..."]
//   ... set --free --asking "<works you could take>"
//   ... leave                         close your row at the end of the chat
//   ... clear <seat>                  coordinator only: a row of a session that is gone
//   ... audit-waiting                 exit 1 when somebody waits for a seat that is not busy or not named
//   ... directions [area]            list active owners, or check an area before assigning it
//   ... --selftest
import { closeSync, existsSync, mkdtempSync, openSync, readFileSync, renameSync, rmdirSync, statSync, unlinkSync,
  utimesSync, writeFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { randomUUID } from 'node:crypto';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const BOARD = join(ROOT, 'TEAM_STATUS.md');
const MACHINE_LOCK = resolve(ROOT, '..', '_tools', 'machine-lock.mjs');
const CHIEF = 'coordinator';
const STALE_MS = 15_000;
const HEAD = '| Место | Окно | Работа | Ветка | Состояние | Сейчас | Ждёт | Обновлено | id |';
const STATE = { busy: '🔴 работает', blocked: '🟡 ждёт', free: '🟢 свободен', gone: '⚫ закрыт' };
const FIELDS = ['seat', 'session', 'work', 'branch', 'state', 'doing', 'waiting', 'updated', 'id'];

/** A cell must stay one cell: a pipe or a line break in it would shift the table. */
const cell = (v) => String(v ?? '').replace(/[\r\n]+/g, ' ').replaceAll('|', '/').trim() || '—';
const render = (row) => `| ${FIELDS.map((f) => cell(row[f])).join(' | ')} |`;

// [TESTED: 2026-12-29 · testcases/reports/2026-12-29_team_areas.md] Exclusive work areas.
// The first token of Work is stable while Doing changes. A blocked owner keeps the file set.
export function areaOf(work) {
  const key = /^\[([a-z][a-z0-9_-]{0,62})\](?:\s|$)/i.exec(cell(work))?.[1];
  return key?.toLowerCase().replaceAll('-', '_') || '';
}

export function ownersOf(rows) {
  const owners = new Map();
  for (const row of rows) {
    if (![STATE.busy, STATE.blocked].includes(row.state)) continue;
    const key = areaOf(row.work);
    if (!key) continue;
    if (!owners.has(key)) owners.set(key, []);
    owners.get(key).push(row.seat);
  }
  return owners;
}

// Called inside the same file lock as publication. Two concurrent joins cannot both win.
function reserve(rows, row) {
  const key = areaOf(row.work);
  if (!key || [STATE.free, STATE.gone].includes(row.state)) return;
  const taken = (ownersOf(rows).get(key) || []).filter(s => s !== row.seat);
  if (taken.length) throw new Error(`[${key}] already belongs to ${taken.join(', ')}. Use /team-rebalance.`);
}

export function rowsOf(text) {
  const lines = text.split('\n');
  const head = lines.findIndex((l) => l.trim() === HEAD);
  if (head < 0) throw new Error('the board has no table with the expected header');
  const rows = [];
  for (let i = head + 2; i < lines.length && lines[i].startsWith('|'); i++) {
    const c = lines[i].trim().slice(1, -1).split('|').map((s) => s.trim());
    if (c.length !== FIELDS.length) throw new Error(`broken row on line ${i + 1}`);
    rows.push({ line: i, ...Object.fromEntries(FIELDS.map((f, k) => [f, c[k]])) });
  }
  return { lines, first: head + 2, rows };
}

/** Rewrite one row. `caller` is a session id. Only the owner of the row or the coordinator may do it. */
export function edit(text, seat, caller, patch, stamp) {
  const { lines, rows } = rowsOf(text);
  const row = rows.find((r) => r.seat === seat);
  if (!row) throw new Error(`no seat "${seat}" on the board`);
  const chief = rows.find((r) => r.seat === CHIEF);
  if (row.id !== caller && !(patch.state === STATE.gone && chief?.id === caller)) {
    throw new Error(`the row "${seat}" belongs to another session`);
  }
  const next = { ...row, ...patch, updated: stamp };
  if (areaOf(row.work) && !areaOf(next.work) && next.state !== STATE.gone)
    throw new Error('Keep [area] in --work. Use --doing for progress.');
  reserve(rows, next);
  lines[row.line] = render(next);
  return lines.join('\n');
}

/** Take a new seat, or a seat whose session has closed its row. */
export function join_(text, row, stamp) {
  if (!/^[a-z][a-z0-9_]*$/.test(row.seat ?? '')) throw new Error('a seat name is small Latin letters, digits and _');
  const { lines, first, rows } = rowsOf(text);
  const mine = rows.find((r) => r.id === row.id && r.state !== STATE.gone);
  // A verified helper converts its own launch reservation in the same locked write.
  if (mine && mine.seat.startsWith('launch_') && mine.branch === 'pending') {
    if (row.chat !== mine.session) throw new Error('Pending area belongs to a different chat.');
    if (areaOf(mine.work) !== areaOf(row.work)) throw new Error('Join the assigned area first.');
    lines.splice(mine.line, 1);
    return join_(lines.join('\n'), row, stamp);
  }
  if (mine && mine.seat !== row.seat) throw new Error(`this session already holds "${mine.seat}"`);
  const old = rows.find((r) => r.seat === row.seat);
  if (old && old.id !== row.id && old.state !== STATE.gone) throw new Error(`"${row.seat}" is taken by ${old.session}`);
  if (old && old.state !== STATE.gone && areaOf(old.work) && !areaOf(row.work))
    throw new Error('Keep [area] in --work when rejoining.');
  reserve(rows, row);
  const line = render({ state: STATE.busy, ...row, updated: stamp });
  if (old) lines[old.line] = line;
  else lines.splice(first + rows.length, 0, line);
  return lines.join('\n');
}

/** A blocked row has to name a seat that works on the answer. The owner is a legal address. */
export function audit(text) {
  const { rows } = rowsOf(text);
  const alarms = [];
  for (const r of rows.filter((x) => x.state === STATE.blocked)) {
    const to = r.waiting.split(':')[0].trim().toLowerCase();
    if (to === 'николай' || to === 'owner') continue;
    const seat = rows.find((x) => x.seat === to);
    if (!seat) alarms.push(`${r.seat}: the wait names no seat ("${r.waiting}")`);
    else if (seat.state !== STATE.busy) alarms.push(`${r.seat}: waits for ${to}, and ${to} is not working`);
  }
  return alarms;
}

async function locked(board, fn) {
  const path = board + '.lock';
  for (let i = 0; i < 60; i++) {
    let fd;
    try {
      fd = openSync(path, 'wx');
    } catch (e) {
      // Windows answers EPERM or EACCES while another process is deleting the lock file.
      if (!['EEXIST', 'EPERM', 'EACCES'].includes(e.code)) throw e;
      try {
        if (Date.now() - statSync(path).mtimeMs > STALE_MS) unlinkSync(path);
      } catch { /* the holder has just removed it */ }
      await new Promise((r) => setTimeout(r, 100));
      continue;
    }
    try {
      const next = fn(readFileSync(board, 'utf8'));
      writeFileSync(board + '.tmp', next, 'utf8');
      renameSync(board + '.tmp', board);
      return;
    } finally {
      closeSync(fd);
      unlinkSync(path);
    }
  }
  throw new Error('the board stayed locked for 6 s');
}

function options(argv) {
  const o = {};
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    if (['--busy', '--blocked', '--free'].includes(k)) {
      if (o.state) throw new Error('give one state');
      o.state = STATE[k.slice(2)];
    } else if (['--session', '--work', '--branch', '--doing', '--waiting', '--asking'].includes(k)) {
      if (argv[i + 1] === undefined || argv[i + 1].startsWith('--')) throw new Error(`${k} needs a text`);
      o[k.slice(2)] = argv[++i];
    } else throw new Error(`unknown argument ${k}`);
  }
  return o;
}

/** Turn command options into a row change and check the obligations of the state. */
export function patchOf(o) {
  const { asking, ...p } = o;
  if (p.state === STATE.free) {
    if (!asking) throw new Error('a free seat names the works it could take: --free --asking "..."');
    p.doing = `могу взять: ${asking}`;
    p.waiting = '—';
  } else if (asking) throw new Error('--asking goes with --free');
  if (p.state === STATE.blocked && !p.waiting) throw new Error('a blocked seat names whom it waits for: --waiting "<seat>: ..."');
  if (p.state === STATE.busy) p.waiting ??= '—';
  return p;
}

const now = () => {
  const d = new Date();
  const p = (n) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`;
};

// Hold the area across RemoteLLM startup without holding the board's file lock.
// No timer can release a possibly delivered assignment. The real join replaces it.
export async function launchArea(area, send) {
  const token = randomUUID();
  const seat = 'launch_' + area;
  await locked(BOARD, text => join_(text, {seat, id:token, session:'starting', branch:'pending',
    work:`[${area}] Launching`, doing:'Awaiting registration'}, now()));
  const result = await send();
  await locked(BOARD, text => {
    const {lines, rows} = rowsOf(text);
    const pending = rows.find(r => r.seat === seat && r.id === token && r.branch === 'pending');
    if (!pending) throw new Error('Launch reservation changed. Check list_chats before retry.');
    if (!result.created) lines.splice(pending.line,1);
    else {
      if (!/^[a-f0-9]{8}-[a-f0-9-]{27}$/i.test(result.chatId || ''))
        throw new Error('Uncertain launch. Check list_chats before retry.');
      lines[pending.line] = render({...pending, id:result.chatId.slice(0,8), session:result.chatId,
        doing:result.ok ? 'Awaiting join' : 'Check delivery before retry', updated:now()});
    }
    return lines.join('\n');
  });
  return result;
}

async function main(argv) {
  const [cmd = 'show', ...rest] = argv;
  if (cmd === '--selftest') return selftest();
  if (cmd === 'directions') {
    const rows = rowsOf(readFileSync(BOARD, 'utf8')).rows;
    const owners = ownersOf(rows);
    if (rest.length) {
      const key = areaOf(`[${rest[0]}]`);
      if (!key || rest.length !== 1) throw new Error('Use directions <area>');
      const claimed = owners.get(key);
      console.log(claimed ? `[${key}] ${claimed.join(', ')} · /team-rebalance` : `[${key}] available`);
      return claimed ? 1 : 0;
    }
    for (const [area,seats] of owners) console.log(`[${area}] ${seats.join(', ')}`);
    return [...owners.values()].some(list => list.length > 1) ? 1 : 0;
  }
  if (cmd === 'show') {
    console.log(readFileSync(BOARD, 'utf8'));
    const lock = spawnSync(process.execPath, [MACHINE_LOCK, 'status'], { encoding: 'utf8' });
    console.log('Игра: ' + (lock.stdout || lock.stderr || 'состояние замка неизвестно').trim());
    return 0;
  }
  if (cmd === 'audit-waiting') {
    const alarms = audit(readFileSync(BOARD, 'utf8'));
    alarms.forEach((a) => console.log('ALARM ' + a));
    if (!alarms.length) console.log('no alarms');
    return alarms.length ? 1 : 0;
  }
  const chat = process.env.KUMM_TEAM_SESSION || process.env.CLAUDE_CODE_SESSION_ID || '';
  const id = chat.slice(0, 8);
  if (!id) throw new Error('no session id: set KUMM_TEAM_SESSION outside Claude Code');
  const seatOfCaller = (text) => {
    const row = rowsOf(text).rows.find((r) => r.id === id && r.state !== STATE.gone);
    if (!row) throw new Error('this session has no seat, run join first');
    return row.seat;
  };
  if (cmd === 'join') {
    const [seat, ...o] = rest;
    if (seat?.startsWith('launch_')) throw new Error('Reserved for pending launches.');
    const details = patchOf(options(o));
    if (!areaOf(details.work) || !/^\[[^\]]+\]\s+\S/.test(cell(details.work)))
      throw new Error('Use --work "[area] deliverable" and /team-assign.');
    await locked(BOARD, (t) => join_(t, { seat, id, chat, ...details }, now()));
  } else if (cmd === 'cancel-launch') {
    await locked(BOARD, text => {
      const {lines, rows} = rowsOf(text);
      if (!/^coord(?:inator)?\d*$/.test(seatOfCaller(text))) throw new Error('Coordinator only.');
      const row = rows.find(r => r.seat === 'launch_'+rest[0] && r.branch === 'pending' && r.id === rest[1]);
      if (!row) throw new Error('Use cancel-launch <area> <reservation id> after checking list_chats.');
      lines.splice(row.line,1);
      return lines.join('\n');
    });
  } else if (cmd === 'set') {
    const patch = patchOf(options(rest));
    await locked(BOARD, (t) => edit(t, seatOfCaller(t), id, patch, now()));
  } else if (cmd === 'leave') {
    await locked(BOARD, (t) => edit(t, seatOfCaller(t), id, { state: STATE.gone, doing: '—', waiting: '—' }, now()));
  } else if (cmd === 'clear') {
    await locked(BOARD, (t) => edit(t, rest[0], id, { state: STATE.gone, doing: '—', waiting: '—' }, now()));
  } else throw new Error(`unknown command ${cmd}`);
  console.log('ok');
  return 0;
}

async function selftest() {
  const board = `# x\n\n${HEAD}\n|${'---|'.repeat(FIELDS.length)}\n`
    + render({ seat: CHIEF, session: 'A', state: STATE.busy, id: 'aaaa' }) + '\n'
    + render({ seat: 'souls', session: 'B', state: STATE.busy, id: 'bbbb' }) + '\n\ntail\n';
  let failed = 0;
  const check = (name, ok) => { if (!ok) failed++; console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}`); };
  const refuses = (fn) => { try { fn(); return false; } catch { return true; } };
  const at = (t, seat) => rowsOf(t).rows.find((r) => r.seat === seat);

  const own = edit(board, 'souls', 'bbbb', { doing: 'reads' }, 'T');
  check('own row changes, the other row and the tail stay', at(own, 'souls').doing === 'reads'
    && at(own, CHIEF).updated === '—' && own.endsWith('\n\ntail\n'));
  check('a foreign row is refused', refuses(() => edit(board, CHIEF, 'bbbb', { doing: 'x' }, 'T')));
  check('the coordinator cannot rewrite a foreign row', refuses(() => edit(board, 'souls', 'aaaa', { doing: 'x' }, 'T')));
  check('the coordinator closes a row of a gone session',
    at(edit(board, 'souls', 'aaaa', { state: STATE.gone }, 'T'), 'souls').state === STATE.gone);
  check('a pipe and a line break stay inside the cell', at(edit(board, 'souls', 'bbbb', { doing: 'a|b\nc' }, 'T'), 'souls').doing === 'a/b c');
  const more = join_(board, { seat: 'camera', id: 'cccc' }, 'T');
  check('a new seat is added after the last row', rowsOf(more).rows.map((r) => r.seat).join() === 'coordinator,souls,camera');
  check('a taken seat is refused', refuses(() => join_(board, { seat: 'souls', id: 'cccc' }, 'T')));
  check('one session holds one seat', refuses(() => join_(board, { seat: 'camera', id: 'bbbb' }, 'T')));
  const closed = edit(board, 'souls', 'bbbb', { state: STATE.gone }, 'T');
  check('a closed seat can be taken again', at(join_(closed, { seat: 'souls', id: 'cccc' }, 'T'), 'souls').id === 'cccc');
  check('a free seat without a request is refused', refuses(() => patchOf({ state: STATE.free })));
  check('a blocked seat without an address is refused', refuses(() => patchOf({ state: STATE.blocked })));
  const wait = (w) => audit(edit(board, 'souls', 'bbbb', { state: STATE.blocked, waiting: w }, 'T')).length;
  check('audit: a working seat is fine, an unknown one and nobody are alarms',
    wait('coordinator: x') === 0 && wait('Николай: x') === 0 && wait('camera: x') === 1 && wait('someone') === 1);

  // Concurrency on a real file: every writer adds its own seat, none may be lost.
  const dir = mkdtempSync(join(ROOT, '.work', 'team-board-'));
  const file = join(dir, 'b.md');
  try {
    writeFileSync(file, board);
    writeFileSync(file + '.lock', '');
    const old = (Date.now() - STALE_MS - 5000) / 1000;
    utimesSync(file + '.lock', old, old);
    const code = `import { locked, join_ } from ${JSON.stringify(import.meta.url)};
      await locked(process.argv[1], (t) => join_(t, { seat: process.argv[2], id: process.argv[2] }, 'T'));`;
    const { spawn } = await import('node:child_process');
    const exits = await Promise.all([...'pqrstuvw'].map((s) => new Promise((done) => {
      spawn(process.execPath, ['--input-type=module', '-e', code, file, s], { stdio: 'inherit' }).on('exit', done);
    })));
    const seats = rowsOf(readFileSync(file, 'utf8')).rows.length;
    check(`8 writers at once behind an abandoned lock: exits ${exits.join('')}, ${seats} of 10 rows`,
      exits.every((e) => e === 0) && seats === 10 && !existsSync(file + '.lock'));
  } finally {
    for (const f of [file, file + '.lock', file + '.tmp']) if (existsSync(f)) unlinkSync(f);
    rmdirSync(dir);
  }
  console.log(failed ? `${failed} failed` : 'all passed');
  return failed ? 1 : 0;
}

export { locked };

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main(process.argv.slice(2)).then((c) => { process.exitCode = c; }, (e) => {
    console.error('REFUSED: ' + e.message);
    process.exitCode = 1;
  });
}
