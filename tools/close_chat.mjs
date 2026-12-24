#!/usr/bin/env node
// Closes helper chats on RemoteLLM, the owner's chat server on this machine, without waking them. Only on his word, the pair of open_chat.mjs.
//   node tools/close_chat.mjs list                     sessions, state and title of the newest chats, changes nothing
//   node tools/close_chat.mjs close <session prefix> … ends the live process of an idle chat, the chat stays in his list
// A letter «close yourself» costs a whole turn of a heavy chat and leaves its process, about 250 MB, in the memory. The server ends the process itself:
// `archived: true` does it (RemoteLLM server/src/runtime.ts, archive), `archived: false` puts the chat back into his list, without a process.
// A chat that works is refused: first its handover, then this. The key is read from the settings at the moment of the call, never printed.
// [TESTED: 2026-12-24 · testcases/reports/2026-12-24_close_chat.md: eleven idle chats closed and still in the list, the busy chat of the caller refused with exit 1]
import { readFileSync } from 'node:fs';
import { remoteSettings } from '../.claude/auto-relay/next-chat.mjs';

const [mode, ...ids] = process.argv.slice(2);
if (mode !== 'list' && !(mode === 'close' && ids.length)) {
  console.error('usage: node tools/close_chat.mjs list | close <session prefix> …');
  process.exit(2);
}
const cfg = JSON.parse(readFileSync(remoteSettings(), 'utf8'));
const call = async (method, path, body) => {
  const r = await fetch(`http://127.0.0.1:${cfg.port || 8787}${path}`, { method, signal: AbortSignal.timeout(20_000),
    headers: { authorization: `Bearer ${cfg.token}`, 'content-type': 'application/json' }, body: body && JSON.stringify(body) });
  const answer = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`${method} ${path}: ${r.status} ${answer.error || ''}`);
  return answer;
};
const chats = (await call('GET', '/api/chats')).filter((c) => c.projectId === 'kumm');
if (mode === 'list') for (const c of chats.slice(0, 30)) console.log((c.sessionId || '-').slice(0, 8), c.status.padEnd(8), c.title);
else for (const id of ids) {
  const hits = chats.filter((c) => (c.sessionId || '').startsWith(id));
  const c = hits.length === 1 ? await call('GET', `/api/chats/${hits[0].id}`) : null;
  if (!c || !['idle', 'error'].includes(c.status)) {
    console.log(id, 'NOT CLOSED,', c ? `it is ${c.status}: ${c.title}` : `chats with this session: ${hits.length}`);
    process.exitCode = 1;
    continue;
  }
  await call('PATCH', `/api/chats/${c.id}`, { archived: true });
  await call('PATCH', `/api/chats/${c.id}`, { archived: false });
  console.log(id, 'closed', c.title);
}
