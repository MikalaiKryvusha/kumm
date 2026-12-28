// e2e-remote — the last link of the chain without a second live agent: `relay.mjs open` and next-chat.mjs against a fake RemoteLLM.
// Copies in KUMM/.work/, the fake server is a child process that writes every request into a file. The CLI way is made to fail loudly by a
// PATH without `claude`, so a test never opens a real session.
//   node .claude/auto-relay/e2e-remote.mjs      → «e2e-remote: N/N», exit 0
import { spawn, spawnSync } from 'node:child_process';
import { copyFileSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url)), SRC = join(HERE, '..', '..');
mkdirSync(join(SRC, '.work'), { recursive: true });
const ROOT = mkdtempSync(join(SRC, '.work', 'auto-relay-remote-')), DIR = join(ROOT, '.claude', 'auto-relay');
mkdirSync(DIR, { recursive: true });
for (const f of ['relay.mjs', 'next-chat.mjs']) copyFileSync(join(HERE, f), join(DIR, f));
mkdirSync(join(ROOT, 'tools'));
copyFileSync(join(SRC, 'tools/open_chat.mjs'), join(ROOT, 'tools/open_chat.mjs'));
mkdirSync(join(ROOT, '.kaif/hooks'), {recursive:true});
writeFileSync(join(ROOT, '.kaif/kaif.json'), '{}');
copyFileSync(join(SRC,'.kaif/hooks/codex-window-state.mjs'), join(ROOT,'.kaif/hooks/codex-window-state.mjs'));
const T = join(ROOT, 'transcript.jsonl'), CALLS = join(ROOT, 'calls.jsonl'), CFG = join(ROOT, 'config.json'), KEY = 'k'.repeat(40);
const lines = (f) => (existsSync(f) ? readFileSync(f, 'utf8').split('\n').filter(Boolean) : []);
const results = [], ok = (name, c, extra = '') => results.push([name, !!c, extra]);

const SERVER = `
import { createServer } from 'node:http'; import { appendFileSync, writeFileSync } from 'node:fs';
const [cfg, calls, key] = process.argv.slice(2);
const old = { id: 'old', sessionId: 'run-1', projectId: 'kumm', engine: 'claude', permissionMode: 'acceptEdits', modelChoice: 'opus', effort: 'xhigh', title: 'old chat' };
let current;
const s = createServer((q, r) => { let b = ''; q.on('data', (d) => { b += d; }).on('end', () => {
  const end = (code, o) => { r.writeHead(code, { 'content-type': 'application/json' }); r.end(JSON.stringify(o)); };
  if (q.headers.authorization !== 'Bearer ' + key) return end(401, { error: 'token' });
  appendFileSync(calls, JSON.stringify({ m: q.method, p: q.url, b: b ? JSON.parse(b) : null }) + String.fromCharCode(10));
  if (q.method === 'GET') return end(200, [{ id: 'side', sessionId: 'side', permissionMode: 'auto' }, old,
    { ...old, engine: 'codex', sessionId: 'run-2', id: 'parent', permissionMode: 'default' }, ...(current ? [current] : [])]);
  if (q.method === 'POST' && q.url === '/api/chats') {
    const {title, projectId, engineId} = JSON.parse(b);
    current = {title, projectId, engine:engineId, id:['broken','pending','access','wrong'].find(x=>title.includes(x)) || '11111111-2222-3333-4444-555555555555'};
    return end(201, {id:current.id});
  }
  if (q.method === 'PATCH') {
    const {model, effort} = JSON.parse(b);
    current.modelChoice = current.title === 'mismatch' ? 'other' : model;
    current.effort = current.title === 'lower' ? 'medium' : effort;
    if (current.title === 'deferred') current.nextSettings = {effort};
  }
  if (q.url === '/api/chats/bad/messages') return end(500, { error: 'no message today' });
  if (q.url.endsWith('/full-auto')) {
    const id=q.url.split('/')[3];
    Object.assign(current, {fullAuto:true,fullAccess:false});
    return end(200, {id:id==='wrong'?'another':id, fullAuto:id!=='broken', fullAccess:id==='access', nextSettings:id==='pending'?{mode:'full-auto'}:{}});
  }
  end(q.method === 'POST' ? 202 : 200, { ok: true }); }); });
s.listen(0, '127.0.0.1', () => writeFileSync(cfg, JSON.stringify({ port: s.address().port, token: key })));`;

const env = (extra = {}) => {
  const e = { ...process.env, REMOTELLM_CONFIG: CFG, AUTO_RELAY_QUIET_MS: '100', AUTO_RELAY_POLL_MS: '50', AUTO_RELAY_WAIT_MS: '5000', ...extra };
  for (const k of Object.keys(e)) if (/^path$/i.test(k)) delete e[k];
  delete e.AUTO_RELAY_DRY;
  return { ...e, PATH: join(process.env.SystemRoot || 'C:/Windows', 'System32') };
};
const open = (state, extra) => {
  rmSync(CALLS, { force: true });
  rmSync(join(DIR, 'relay.log'), { force: true });
  writeFileSync(join(DIR, 'state.json'), JSON.stringify({ active: true, chain: 2, maxChats: 3, spawnedFrom: 'run-1', ...state }));
  const r = spawnSync(process.execPath, [join(DIR, 'relay.mjs'), 'open', '--transcript', T], { env: env(extra), encoding: 'utf8' });
  return { code: r.status, calls: lines(CALLS).map((l) => JSON.parse(l)), log: lines(join(DIR, 'relay.log')).join('\n') };
};

writeFileSync(join(ROOT, 'server.mjs'), SERVER);
writeFileSync(T, JSON.stringify({ type: 'assistant', message: { content: [{ type: 'text', text: 'До встречи.' }] } }) + '\n');
const server = spawn(process.execPath, [join(ROOT, 'server.mjs'), CFG, CALLS, KEY], { stdio: 'inherit', windowsHide: true });
try {
  for (let i = 0; i < 100 && !existsSync(CFG); i++) await new Promise((r) => setTimeout(r, 50));

  const a = open({ title: 'Work' });
  const [list, create, tune, mode, say] = a.calls;
  ok('automatic successor', a.code===0 && a.calls.length===5 && list.m==='GET' && create.b.projectId==='kumm' && create.b.permissionMode==='default' && create.b.engineId==='codex',a.log);
  ok('Full Auto before first assignment', mode?.p.endsWith('/full-auto') && mode.b.scope==='full-auto' && mode.b.confirmed===true && say?.p===mode.p.replace('full-auto','messages') && say.b.text==='resume auto-relay continue');
  ok('coordinator settings',tune?.b.model==='gpt-6.3-astra' && tune.b.effort==='high');
  ok('the key is in no log', !a.log.includes(KEY));
  for (const title of ['broken','pending','access','wrong']) {
    const b=open({title});
    ok('no delivery for '+title, b.code===1 && b.calls.length===4 && b.calls.at(-1).p.endsWith('/full-auto') && b.log.includes('Full Auto was not confirmed'), b.log);
  }
  const c=open({spawnedFrom:'nobody'});
  ok('unknown parent',c.code===1 && c.calls.length===1 && !c.log.includes('claude --bg'),c.log);
  const d=open({}, {REMOTELLM_CONFIG:join(ROOT,'none.json')});
  ok('offline',d.code===1 && !d.calls.length && !d.log.includes('claude --bg'),d.log);

  const e = open({ active: false });
  ok('a stopped run opens nothing', e.code === 0 && e.calls.length === 0 && /was stopped while waiting/.test(e.log), e.log);
  const prompt = join(ROOT, 'task.txt');
  writeFileSync(prompt, 'resume\nTravel');
  for (const [title, role, effort] of [['broken', '', 'xhigh'], ['Travel', '', 'xhigh'], ['Lead', 'coordinator', 'high']]) {
    rmSync(CALLS, {force:true});
    const r = spawnSync(process.execPath, [join(ROOT,'tools/open_chat.mjs'), ...(role ? ['shift', '28', title] : [prompt, title])],
      {cwd: ROOT, env: env({CODEX_THREAD_ID:'run-2', CLAUDE_CODE_SESSION_ID:''}), encoding:'utf8'}   /* in the copy, or the helper is registered in the real project */);
    const calls = lines(CALLS).map((line) => JSON.parse(line));
    const [,created,tuned,mode] = calls, message = calls.at(-1);
    ok('team role ' + title, created?.b.engineId === 'codex' && created.b.projectId === 'kumm' &&
      tuned?.b.model === 'gpt-6.3-astra' && tuned.b.effort === effort &&
      mode?.m === 'POST' && mode.p.endsWith('/full-auto') && mode.b.scope === 'full-auto' &&
      mode.b.confirmed === true && mode.b.projectId === 'kumm' && mode.b.engineId === 'codex' &&
      (title === 'broken' ? r.status === 1 && calls.length === 4 :
        r.status === 0 && calls.length === (role ? 5 : 6) && message.p === mode.p.replace('full-auto','messages') && (role ? /^resume\n\nТы координатор 28 .*координатор 27, чат parent:/.test(message.b.text) && message.b.text.length < 500 && !message.b.text.includes('{')
          : calls[4].m === 'GET' && message.b.text.startsWith('resume\nTravel') &&
            ['coordinator is parent','send_message','without stopping','/end-chat-soft','.work/handovers/11111111-'].every(x=>message.b.text.includes(x))) && message.b.text.includes('KAIF helper closure') === !role), r.stderr);
  }
  for (const title of ['lower','mismatch','deferred','inherit']) {
    rmSync(CALLS, {force:true});
    const r = spawnSync(process.execPath, [join(ROOT,'tools/open_chat.mjs'), prompt, title, 'helper', ...(title === 'inherit' ? ['same'] : [])],
      {cwd:ROOT,env:env({CODEX_THREAD_ID:'run-2'}),encoding:'utf8'});
    const calls = lines(CALLS).map((line) => JSON.parse(line));
    ok('no helper delivery for '+title, title === 'inherit' ? r.status === 2 && !calls.length :
      r.status === 1 && calls.length === 5 && calls.at(-1).m === 'GET' && r.stdout.includes('profile was not confirmed'), r.stdout + r.stderr);
  }
  // A letter for a coordinator is what the owner forbade on 27 December 2026: one line, the rest stands in AGENT_GUIDE.md.
  rmSync(CALLS, {force:true});
  const letter = spawnSync(process.execPath, [join(ROOT,'tools/open_chat.mjs'), prompt, 'Lead', 'coordinator'], {cwd: ROOT, env: env({CODEX_THREAD_ID:'run-2', CLAUDE_CODE_SESSION_ID:''}), encoding:'utf8'});
  ok('a letter for a coordinator is refused', letter.status === 2 && !lines(CALLS).length && letter.stderr.includes('shift <number>'), letter.stderr);
} catch (e) { ok(`crashed: ${e.message}`, false); }
server.kill();
for (const [n, c, x] of results) console.log(`${c ? '✓' : '✗'} ${n}${x && !c ? ' · ' + x : ''}`);
const bad = results.filter((r) => !r[1]).length;
console.log(`e2e-remote: ${results.length - bad}/${results.length}`);
rmSync(ROOT, { recursive: true, force: true, maxRetries: 3 });
process.exit(bad ? 1 : 0);
