// Cases of tools/hooks/test-after-code.mjs for several sessions in one folder: node tools/guard-sessions-cases.mjs [hook file].
// tools/test-guards.mjs, part I, runs them. With the hook of before 2026-12-22 as the argument 8 of the 10 are red. Every case runs a COPY of the hook in a throwaway project through its real
// doors: an event on stdin, --status, --waive.
import { spawn, spawnSync } from 'node:child_process';
import { copyFileSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(fileURLToPath(import.meta.url), '..', '..');
const HOOK = process.argv[2] || join(ROOT, 'tools/hooks/test-after-code.mjs');
mkdirSync(join(ROOT, '.work/tmp'), { recursive: true });
const base = mkdtempSync(join(ROOT, '.work/tmp/guard-sessions-'));
const A = 'aaaaaaaa-1111', B = 'bbbbbbbb-2222';
let failed = 0, n = 0;

function project(state) {
  const sandbox = join(base, `s${n++}`, 'ai_sandbox'), root = join(sandbox, 'KUMM');
  for (const d of ['tools/hooks', '.kaif', 'testcases']) mkdirSync(join(root, d), { recursive: true });
  const hook = join(root, 'tools/hooks/test-after-code.mjs');
  copyFileSync(HOOK, hook);
  const file = join(root, '.kaif/kumm-test-debt.json');
  if (state) writeFileSync(file, JSON.stringify(state));
  const env = (sid) => ({ ...process.env, CLAUDE_CODE_SESSION_ID: sid || '' });
  const event = (sid, o) => ({ ...(sid && { session_id: sid }), ...o });
  const send = (sid, o) => {
    const out = spawnSync(process.execPath, [hook], { input: JSON.stringify(event(sid, o)), encoding: 'utf8', env: env(sid) }).stdout;
    return out ? JSON.parse(out) : null;
  };
  return {
    hook, root, event,
    debt: () => JSON.parse(readFileSync(file, 'utf8')).debt,
    waivers: () => JSON.parse(readFileSync(file, 'utf8')).waivers,
    write: (sid, p) => send(sid, { hook_event_name: 'PostToolUse', tool_name: 'Write', tool_input: { file_path: join(root, p) } }),
    run: (sid, command) => send(sid, { hook_event_name: 'PostToolUse', tool_name: 'Bash', tool_input: { command } }),
    stop: (sid, active = false) => send(sid, { hook_event_name: 'Stop', stop_hook_active: active }),
    cli: (sid, ...a) => spawnSync(process.execPath, [hook, ...a], { encoding: 'utf8', env: env(sid) }).stdout.trim(),
    tc: (name, id) => writeFileSync(join(root, 'testcases', name), `| # | Case | Status |\n|---|---|---|\n| ${id} | x | [NOT-TESTED] |\n`),
  };
}

async function check(name, fn) {
  let why = '';
  try { await fn((ok, text) => { if (!ok && !why) why = text; }); } catch (e) { why = `crashed: ${e.message}`.slice(0, 160); }
  if (why) failed++;
  console.log(`${why ? 'RED  ' : 'green'} ${name}${why ? ` | ${why}` : ''}`);
}

await check('code of another session does not stop mine', (ok) => {
  const p = project();
  p.write(A, 'tools/a.py');
  ok(p.stop(B) === null, 'B was stopped by the file of A');
});
await check('my own code stops me, also beside code of others', (ok) => {
  const p = project();
  p.write(A, 'tools/a.py'); p.write(B, 'tools/b.py');
  const r = p.stop(A)?.reason || '';
  ok(r.includes('a.py'), 'A was not stopped by its own file');
  ok(!r.includes('b.py'), 'A is asked for the file of B');
  ok(p.stop(A, true) === null, 'a repeated stop with nothing new blocks again');
});
await check('a stop of one session does not use up the stop of another', (ok) => {
  const p = project();
  p.write(A, 'tools/a.py'); p.write(B, 'tools/b.py');
  p.stop(A); p.stop(B);
  ok(p.stop(A, true) === null, 'A is asked twice after B stopped');
  ok(p.stop(B, true) === null, 'B is asked twice');
});
await check('a command of another session does not count my file as run', (ok) => {
  const p = project();
  p.write(A, 'tools/a.py');
  p.run(B, 'stat tools/a.py');
  ok(p.debt()['KUMM/tools/a.py'], 'the command of B cleared the file of A');
  p.run(A, 'python tools/a.py');
  ok(!p.debt()['KUMM/tools/a.py'], 'my own run does not count');
});
await check('--waive drops only my own entries and keeps the reason', (ok) => {
  const p = project();
  p.write(A, 'tools/a.py'); p.write(B, 'tools/b.py');
  p.cli(A, '--waive', 'no device');
  ok(!p.debt()['KUMM/tools/a.py'], 'my entry stayed');
  ok(p.debt()['KUMM/tools/b.py'], 'the entry of B was waived');
  ok(p.waivers().at(-1).files.join() === 'KUMM/tools/a.py', 'the waiver names other files');
});
await check('40 writes of two sessions at the same time all arrive', async (ok) => {
  const p = project();
  await Promise.all(Array.from({ length: 40 }, (_, i) => new Promise((done) => {
    const c = spawn(process.execPath, [p.hook], { stdio: ['pipe', 'ignore', 'ignore'] });
    c.on('close', done);
    c.stdin.end(JSON.stringify(p.event(i % 2 ? A : B, { hook_event_name: 'PostToolUse', tool_name: 'Write', tool_input: { file_path: join(p.root, `tools/f${i}.py`) } })));
  })));
  const got = Object.keys(p.debt()).length;
  ok(got === 40, `${got} of 40 entries arrived`);
});
await check('the entries of a closed session stay visible and belong to nobody else', (ok) => {
  const p = project();
  p.write(A, 'tools/a.py');
  p.stop(B); p.cli(B, '--waive', 'mine only');
  ok(p.debt()['KUMM/tools/a.py'], 'the entry is lost');
  const s = p.cli(B, '--status');
  ok(s.startsWith('test debt: none'), 'B sees it as its own: ' + s);
  ok(s.includes('a.py') && s.includes('aaaaaaaa'), '--status hides it: ' + s);
});
await check('the old common list stays visible without an owner and stops nobody with an id', (ok) => {
  const p = project({ debt: { 'KUMM/tools/old.py': { kind: 'tool', at: '2026-12-22T15:00:00.000Z' } }, waivers: [], lastStopDebt: '' });
  ok(p.stop(A) === null, 'A was stopped by an entry without an owner');
  p.run(A, 'python tools/old.py');
  ok(p.debt()['KUMM/tools/old.py'], 'A cleared an entry that is not its own');
  ok(p.cli(A, '--status').includes('without an owner: KUMM/tools/old.py'), '--status hides it');
});
await check('without a session id everything counts, as before', (ok) => {
  const p = project();
  p.write(A, 'tools/a.py'); p.write('', 'tools/c.py');
  const r = p.stop('')?.reason || '';
  ok(r.includes('a.py') && r.includes('c.py'), 'not the whole list: ' + r.slice(0, 80));
  p.cli('', '--waive', 'all of it');
  ok(!Object.keys(p.debt()).length, 'not everything was waived');
});
await check('open cases are asked from the session that wrote or changed the file', (ok) => {
  const p = project();
  p.tc('TC_one.md', 'C1'); p.write(A, 'testcases/TC_one.md');
  ok(p.stop(B) === null, 'B is asked for the cases of A');
  ok((p.stop(A)?.reason || '').includes('TC_one:C1'), 'A is not asked for its own cases');
  p.write(B, 'testcases/TC_one.md');
  ok((p.stop(B)?.reason || '').includes('TC_one:C1'), 'B changed the file and is not asked');
  ok((p.stop('')?.reason || '').includes('TC_one:C1'), 'without an id the cases are not seen');
});
rmSync(base, { recursive: true, force: true });
console.log(failed ? `${failed} RED` : 'ALL GREEN');
process.exit(failed ? 1 : 0);
