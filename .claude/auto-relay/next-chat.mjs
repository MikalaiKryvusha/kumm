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

/** Generic metadata only. KUMM launches always select the owner's explicit profile below. */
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
  if (old.projectId !== 'kumm' || !['helper', 'coordinator'].includes(role))
    return { ok: false, created: false, text: 'Expected a KUMM team role and parent' };
  if (engine !== '' && role === 'helper')
    return { ok: false, created: false, text: 'Helpers use the KUMM profile. Omit the engine.' };
  // Only coordinator succession follows the parent. Rebuild and verify the full profile below.
  const selected = engine === '' || engine === 'same' ? old.engine : engine;
  const engineId = role === 'helper' ? 'codex' : selected;
  if (!['codex', 'claude'].includes(engineId))
    return { ok: false, created: false, text: 'Unsupported KUMM engine' };
  // Rule 5, 28 December. Only the engine can be inherited. An empty chat has no assignment.
  const claude = engineId === 'claude';
  const create = {projectId: old.projectId, engineId, permissionMode: claude ? 'auto' : 'default', title};
  const tune = {model: claude ? 'opus' : 'gpt-6.3-astra', effort: 'xhigh'};
  const resolved = claude ? 'claude-opus-5-6' : tune.model;
  const mode = claude ? 'auto' : 'full-access';
  if (look) return { ok: true, created: false, text: `would launch: ${JSON.stringify({
    projectId: create.projectId, engineId, model: resolved, effort: tune.effort, mode,
    ...(!claude && {fullAuto:true, fullAccess:true})
  })}` };
  let id = '';
  try {
    id = (await call('POST', '/api/chats', create)).id;
    if (!id || id === old.id || !/^[\w-]+$/.test(id)) throw new Error('Invalid new chat identity');
    await call('PATCH', `/api/chats/${id}`, tune);
    if (!claude) {
      const chat = await call('POST', `/api/chats/${id}/full-access`,
        { projectId: create.projectId, engineId, scope: 'full-access', confirmed: true });
      if (chat.id !== id || chat.fullAuto !== true || chat.fullAccess !== true || chat.nextSettings?.mode)
        throw new Error('Full access was not confirmed');
    }
    const active = (await call('GET', '/api/chats')).find((c) => c.id === id);
    if (active?.projectId !== create.projectId || active.engine !== engineId || active.archived ||
        active.modelChoice !== tune.model || active.model !== resolved || active.effort !== tune.effort ||
        Object.keys(active.nextSettings ?? {}).length ||
        (claude ? active.permissionMode !== 'auto' : active.fullAuto !== true || active.fullAccess !== true))
      throw new Error(`Active ${role} profile was not confirmed`);
    if (role === 'helper') {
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
    return { ok: true, created: true, chatId:id, text: `RemoteLLM chat ${id} «${title}», ${resolved} ${tune.effort} ${mode}` };
  } catch (e) { return { ok: false, created: !!id, chatId:id, text: `RemoteLLM chat ${id || '(none)'} failed: ${e.message}` }; }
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
