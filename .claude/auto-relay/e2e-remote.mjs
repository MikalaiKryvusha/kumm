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
const T = join(ROOT, 'transcript.jsonl'), CALLS = join(ROOT, 'calls.jsonl'), CFG = join(ROOT, 'config.json'), KEY = 'k'.repeat(40);
const lines = (f) => (existsSync(f) ? readFileSync(f, 'utf8').split('\n').filter(Boolean) : []);
const results = [], ok = (name, c, extra = '') => results.push([name, !!c, extra]);

const SERVER = `
import { createServer } from 'node:http'; import { appendFileSync, writeFileSync } from 'node:fs';
const [cfg, calls, key] = process.argv.slice(2);
const old = { id: 'old', sessionId: 'run-1', projectId: 'kumm', engine: 'claude', permissionMode: 'acceptEdits', modelChoice: 'opus', effort: 'xhigh', title: 'old chat' };
const s = createServer((q, r) => { let b = ''; q.on('data', (d) => { b += d; }).on('end', () => {
  const end = (code, o) => { r.writeHead(code, { 'content-type': 'application/json' }); r.end(JSON.stringify(o)); };
  if (q.headers.authorization !== 'Bearer ' + key) return end(401, { error: 'token' });
  appendFileSync(calls, JSON.stringify({ m: q.method, p: q.url, b: b ? JSON.parse(b) : null }) + String.fromCharCode(10));
  if (q.method === 'GET') return end(200, [{ id: 'side', sessionId: 'side', permissionMode: 'auto' }, old,
    { ...old, engine: 'codex', sessionId: 'run-2', id: 'parent', permissionMode: 'default' }]);
  if (q.method === 'POST' && q.url === '/api/chats') return end(201, { id: JSON.parse(b).title.includes('broken') ? 'bad' : 'new' });
  if (q.url === '/api/chats/bad/messages') return end(500, { error: 'no message today' });
  if (q.url.endsWith('/full-auto')) return end(200, {id:'new', fullAuto: !q.url.includes('/bad/'), fullAccess:false});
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
  const [list, create, tune, say] = a.calls;
  ok('one chat is opened by four calls, exit 0', a.code === 0 && a.calls.length === 4 && list.m === 'GET', a.log);
  ok('the new chat has the project, the agent and the MODE OF THE OLD CHAT, not of another one', create?.b.projectId === 'kumm' && create.b.engineId === 'claude'
    && create.b.permissionMode === 'acceptEdits' && create.b.title === 'Work · чат 2', JSON.stringify(create));
  ok('model and effort are taken over', tune?.m === 'PATCH' && tune.p === '/api/chats/new' && tune.b.model === 'opus' && tune.b.effort === 'xhigh');
  ok('the first message is the order to go on', say?.p === '/api/chats/new/messages' && say.b.text === 'resume auto-relay continue');
  ok('the key is in no log', !a.log.includes(KEY));

  const b = open({ title: 'broken' });
  ok('a chat that took no message: FAILED, and no second chat by the CLI', b.code === 1 && /open FAILED: RemoteLLM chat bad failed/.test(b.log) && !/claude --bg/.test(b.log), b.log);

  const c = open({ spawnedFrom: 'nobody' });
  ok('an unknown old chat goes to the CLI, a CLI that fails is told', c.code === 1 && /does not know the old chat → claude --bg exit [^0]/.test(c.log) && c.calls.length === 1, c.log);

  const d = open({}, { REMOTELLM_CONFIG: join(ROOT, 'none.json') });
  ok('no server settings: the CLI is asked, nothing is posted', d.code === 1 && /RemoteLLM does not answer/.test(d.log) && d.calls.length === 0, d.log);

  const e = open({ active: false });
  ok('a stopped run opens nothing', e.code === 0 && e.calls.length === 0 && /was stopped while waiting/.test(e.log), e.log);
  const prompt = join(ROOT, 'task.txt');
  writeFileSync(prompt, 'resume\nTravel');
  for (const [title, role, effort] of [['broken', '', 'medium'], ['Travel', '', 'medium'], ['Lead', 'coordinator', 'high']]) {
    rmSync(CALLS, {force:true});
    const r = spawnSync(process.execPath, [join(ROOT,'tools/open_chat.mjs'), prompt, title, ...(role ? [role] : [])],
      {env: env({CODEX_THREAD_ID:'run-2', CLAUDE_CODE_SESSION_ID:''}), encoding:'utf8'});
    const calls = lines(CALLS).map((line) => JSON.parse(line));
    const [,created,tuned,mode,message] = calls;
    ok('team role ' + title, created?.b.engineId === 'codex' && created.b.projectId === 'kumm' &&
      tuned?.b.model === 'gpt-6.3-astra' && tuned.b.effort === effort &&
      mode?.m === 'POST' && mode.p.endsWith('/full-auto') && mode.b.scope === 'full-auto' &&
      mode.b.confirmed === true && mode.b.projectId === 'kumm' && mode.b.engineId === 'codex' &&
      (title === 'broken' ? r.status === 1 && calls.length === 4 :
        r.status === 0 && calls.length === 5 && message.p === '/api/chats/new/messages' && message.b.text === 'resume\nTravel'), r.stderr);
  }
} catch (e) { ok(`crashed: ${e.message}`, false); }
server.kill();
for (const [n, c, x] of results) console.log(`${c ? '✓' : '✗'} ${n}${x && !c ? ' · ' + x : ''}`);
const bad = results.filter((r) => !r[1]).length;
console.log(`e2e-remote: ${results.length - bad}/${results.length}`);
rmSync(ROOT, { recursive: true, force: true, maxRetries: 3 });
process.exit(bad ? 1 : 0);
