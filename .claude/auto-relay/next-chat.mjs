#!/usr/bin/env node
// Automatic KUMM successors use the coordinator launch policy in house rule 5.
// The access key of RemoteLLM is read from its settings at the moment of the call. It is never printed, logged or stored here.
// Once a chat is created the second way is closed: a failure after that is reported, two chats on one work would be worse than none.
//
//   node .claude/auto-relay/next-chat.mjs --from <session id> --prompt "<text>" [--title "<text>"] [--way remote]
//   node .claude/auto-relay/next-chat.mjs --from <session id> --look      # which chat would be copied, nothing is opened
// [TESTED: 2026-12-23 · a live chat opened and answered, e2e-remote.mjs 9/9 · testcases/TC_auto_relay_2026-11-17.md, part N; the first real closure is open]
import { readFileSync } from 'node:fs';
import { join } from 'node:path';

export const remoteSettings = () => process.env.REMOTELLM_CONFIG || join(process.env.LOCALAPPDATA || '', 'RemoteLLM', 'config.json');

/** What the new chat takes over from the old one. The mode is copied, never raised. */
export const heir = (old, title) => ({
  create: { projectId: old.projectId, engineId: old.engine, permissionMode: old.permissionMode, title },
  tune: { ...(old.modelChoice ? { model: old.modelChoice } : {}), ...(old.effort ? { effort: old.effort } : {}) },
});

async function remote(from, prompt, title, look, role, cwd, engine) {
  let call, old;
  try {
    const cfg = JSON.parse(readFileSync(remoteSettings(), 'utf8'));
    call = async (method, path, body) => {
      const r = await fetch(`http://127.0.0.1:${cfg.port || 8787}${path}`, { method, signal: AbortSignal.timeout(20_000),
        headers: { authorization: `Bearer ${cfg.token}`, 'content-type': 'application/json' }, body: body && JSON.stringify(body) });
      const answer = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(`${method} ${path}: ${r.status} ${answer.error || ''}`);
      return answer;
    };
    old = (await call('GET', '/api/chats')).find((c) => c.sessionId === from);
  } catch (e) { return { ok: false, created: false, text: `RemoteLLM does not answer: ${e.message}` }; }
  if (!old) return { ok: false, created: false, text: 'RemoteLLM does not know the old chat' };
  const h = heir(old, title);
  if (role) {
    if (old.projectId !== 'kumm' || !['helper', 'coordinator'].includes(role))
      return { ok: false, created: false, text: 'Expected a KUMM team role and parent' };
    // engine 'same': the program, the model, the effort and the mode of the chat that closes. Full auto of a Claude chat is its mode «auto»,
    // the switch full-auto below belongs to Codex, for Claude it answers 409. Else a team chat is Codex.
    if (role === 'helper' && engine === 'same') return { ok: false, created: false, text: 'Helpers use the KUMM profile. Omit same.' };
    if (engine === 'same' && old.permissionMode !== 'auto') return { ok: false, created: false, text: `The closing chat is in mode ${old.permissionMode}, not auto` };
    if (engine !== 'same') Object.assign(h.create, { engineId: 'codex', permissionMode: 'default' });
    if (engine !== 'same') h.tune = { model: 'gpt-6.3-astra', effort: role === 'helper' ? 'xhigh' : 'high' };
  }
  if (look) return { ok: true, created: false, text: `would copy «${old.title}»: ${JSON.stringify({ ...h.create, ...h.tune, fullAuto: role ? true : undefined })}` };
  let id = '';
  try {
    id = (await call('POST', '/api/chats', h.create)).id;
    if (Object.keys(h.tune).length) await call('PATCH', `/api/chats/${id}`, h.tune);
    // A team chat must be ready before it can receive an assignment. A deferred change is insufficient.
    if (role && engine === 'same') {
      const chat = (await call('GET', '/api/chats')).find((c) => c.id === id);
      if (chat?.permissionMode !== 'auto') throw new Error('Mode auto was not confirmed');
    } else if (role) {
      const { projectId, engineId } = h.create;
      const chat = await call('POST', `/api/chats/${id}/full-auto`, { projectId, engineId, scope: 'full-auto', confirmed: true });
      if (chat.id !== id || chat.fullAuto !== true || chat.fullAccess !== false || chat.nextSettings?.mode)
        throw new Error('Project Full Auto was not confirmed');
    }
    if (role === 'helper') {
      const active = (await call('GET', '/api/chats')).find((c) => c.id === id);
      if (active?.projectId !== h.create.projectId || active.engine !== h.create.engineId ||
          active.modelChoice !== h.tune.model || active.effort !== h.tune.effort ||
          active.fullAuto !== true || active.fullAccess !== false || Object.keys(active.nextSettings ?? {}).length)
        throw new Error('Active helper profile was not confirmed');
      const { registerHelper, rootOf } = await import('../../.kaif/hooks/codex-window-state.mjs');
      const folder = registerHelper(rootOf(cwd || process.cwd()), id);
      prompt += '\n\nKUMM house rule 5. Your coordinator is {old chat}. Confirm acceptance via RemoteLLM send_message. ' +
        'Report progress, blockers and next steps to the active coordinator. Work autonomously without stopping between tasks. ' +
        'Continue independent work while requesting more. Follow the context monitor of this thread. At its soft threshold run ' +
        '/end-chat-soft in full, report the handover and leave the board. Respect an explicit stop. Do not start a successor.';
      prompt += '\n\nKAIF helper closure only: save STATUS.md and FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md in ' +
        folder + '/. Only these two handover files are added to your assigned scope. Never change the root handover files.';
    }
    // A shift of the coordinator names the chat that gives it away, only the server knows its id.
    await call('POST', `/api/chats/${id}/messages`, { text: prompt.replaceAll('{old chat}', old.id) });
    return { ok: true, created: true, text: `RemoteLLM chat ${id} «${title}», mode ${role ? 'full-auto' : h.create.permissionMode}` };
  } catch (e) { return { ok: false, created: !!id, text: `RemoteLLM chat ${id || '(none)'} failed: ${e.message}` }; }
}

export async function openNext({ from, prompt, title, cwd, way = '', look = false, role = 'coordinator', engine = '' }) {
  if (way && way !== 'remote') return { ok: false, created: false, text: 'Full Auto requires RemoteLLM' };
  if (!role) return { ok: false, created: false, text: 'Missing KUMM role' };
  return remote(from, prompt, title, look, role, cwd, engine);
}

if (process.argv[1] && process.argv[1].replace(/\\/g, '/').endsWith('/next-chat.mjs')) {
  const arg = (n, d = '') => { const i = process.argv.indexOf(n); return i > 0 && process.argv[i + 1] ? process.argv[i + 1] : d; };
  const look = process.argv.includes('--look'), prompt = arg('--prompt');
  if (!look && !prompt) {
    console.error('usage: next-chat.mjs --from <session id> --prompt "<text>" [--title "<text>"] [--way remote] | --look');
    process.exit(2);
  }
  const r = await openNext({ from: arg('--from', process.env.CODEX_THREAD_ID || process.env.CLAUDE_CODE_SESSION_ID || ''), prompt, title: arg('--title', 'auto-relay'),
    cwd: process.cwd(), way: arg('--way'), look });
  console.log(`${r.ok ? 'ok' : 'FAILED'} · ${r.text}`);
  process.exitCode = r.ok ? 0 : 1;
}
