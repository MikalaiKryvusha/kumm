#!/usr/bin/env node
// next-chat — opens the next chat of an auto-relay run without a key press of the owner. His order of 2026-12-23 03:09 stands in STATUS.md,
// the run block. Two ways, the first that is there:
//   1. RemoteLLM: ordinary relays inherit their parent's settings. Explicit KUMM team launches use house rule 5.
//   2. `claude --bg`, when the server does not answer or does not know the old chat: a background session with the project's default mode.
// The access key of RemoteLLM is read from its settings at the moment of the call. It is never printed, logged or stored here.
// Once a chat is created the second way is closed: a failure after that is reported, two chats on one work would be worse than none.
//
//   node .claude/auto-relay/next-chat.mjs --from <session id> --prompt "<text>" [--title "<text>"] [--way remote|cli]
//   node .claude/auto-relay/next-chat.mjs --from <session id> --look      # which chat would be copied, nothing is opened
// [TESTED: 2026-12-23 · a live chat opened and answered, e2e-remote.mjs 9/9 · testcases/TC_auto_relay_2026-11-17.md, part N; the first real closure is open]
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';

export const remoteSettings = () => process.env.REMOTELLM_CONFIG || join(process.env.LOCALAPPDATA || '', 'RemoteLLM', 'config.json');

/** What the new chat takes over from the old one. The mode is copied, never raised. */
export const heir = (old, title) => ({
  create: { projectId: old.projectId, engineId: old.engine, permissionMode: old.permissionMode, title },
  tune: { ...(old.modelChoice ? { model: old.modelChoice } : {}), ...(old.effort ? { effort: old.effort } : {}) },
});

async function remote(from, prompt, title, look, role) {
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
    h.create.engineId = 'codex';
    h.create.permissionMode = 'default';
    h.tune = { model: 'gpt-6.3-astra', effort: role === 'helper' ? 'medium' : 'high' };
  }
  if (look) return { ok: true, created: false, text: `would copy «${old.title}»: ${JSON.stringify({ ...h.create, ...h.tune, fullAuto: role ? true : undefined })}` };
  let id = '';
  try {
    id = (await call('POST', '/api/chats', h.create)).id;
    if (Object.keys(h.tune).length) await call('PATCH', `/api/chats/${id}`, h.tune);
    // A team chat must be ready before it can receive an assignment. A deferred change is insufficient.
    if (role) {
      const { projectId, engineId } = h.create;
      const chat = await call('POST', `/api/chats/${id}/full-auto`, { projectId, engineId, scope: 'full-auto', confirmed: true });
      if (chat.id !== id || chat.fullAuto !== true || chat.fullAccess || chat.nextSettings?.mode)
        throw new Error('Project Full Auto was not confirmed');
    }
    await call('POST', `/api/chats/${id}/messages`, { text: prompt });
    return { ok: true, created: true, text: `RemoteLLM chat ${id} «${title}», mode ${role ? 'full-auto' : h.create.permissionMode}` };
  } catch (e) { return { ok: false, created: !!id, text: `RemoteLLM chat ${id || '(none)'} failed: ${e.message}` }; }
}

function cli(prompt, title, cwd, look) {
  if (look) return { ok: true, text: `would run claude --bg in ${cwd}` };
  // A parent session leaves its own variables behind, a child with them takes itself for a part of that session.
  const env = Object.fromEntries(Object.entries(process.env).filter(([k]) => !/^CLAUDE(CODE$|_)/.test(k) && k !== 'ELECTRON_RUN_AS_NODE'));
  // The npm entry is a .cmd and needs a shell, so a sign with a meaning for the shell is refused instead of escaped.
  if (/["%&|<>^\r\n]/.test(prompt + title)) return { ok: false, text: 'claude --bg: the prompt or the title holds a shell sign' };
  const r = spawnSync(`claude --bg --name "${title}" "${prompt}"`, { shell: true, cwd, env, encoding: 'utf8', timeout: 60_000, windowsHide: true });
  const out = `${r.stdout || ''}${r.stderr || ''}`.trim().split('\n').slice(0, 3).join(' · ');
  return { ok: r.status === 0, text: `claude --bg exit ${r.status}: ${out}` };
}

/** Opens one chat. → { ok, text }, text says which way it went and why. */
export async function openNext({ from, prompt, title, cwd, way = '', look = false, role }) {
  if (role) return remote(from, prompt, title, look, role);
  const a = way === 'cli' ? { ok: false, created: false, text: 'RemoteLLM skipped' } : await remote(from, prompt, title, look);
  if (a.ok || a.created || way === 'remote') return a;
  const b = cli(prompt, title, cwd, look);
  return { ok: b.ok, text: `${a.text} → ${b.text}` };
}

if (process.argv[1] && process.argv[1].replace(/\\/g, '/').endsWith('/next-chat.mjs')) {
  const arg = (n, d = '') => { const i = process.argv.indexOf(n); return i > 0 && process.argv[i + 1] ? process.argv[i + 1] : d; };
  const look = process.argv.includes('--look'), prompt = arg('--prompt');
  if (!look && !prompt) {
    console.error('usage: next-chat.mjs --from <session id> --prompt "<text>" [--title "<text>"] [--way remote|cli] | --look');
    process.exit(2);
  }
  const r = await openNext({ from: arg('--from', process.env.CLAUDE_CODE_SESSION_ID || ''), prompt, title: arg('--title', 'auto-relay'),
    cwd: process.cwd(), way: arg('--way'), look });
  console.log(`${r.ok ? 'ok' : 'FAILED'} · ${r.text}`);
  process.exitCode = r.ok ? 0 : 1;
}
