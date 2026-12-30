#!/usr/bin/env node
// Opens one more chat on RemoteLLM, the owner's chat server on this machine: a helper, or the next coordinator. Only on his word.
//   node tools/open_chat.mjs <prompt file, UTF-8> "<title>" [helper] [--look]      a helper with its assignment
//   node tools/open_chat.mjs shift <number of the new coordinator> "<title>" [same] [--look]   the next coordinator, this chat gives the shift away
// same selects the parent engine only. Otherwise the new chat is Codex. --look opens nothing.
// Rule 5 requires xhigh with Astra 6.3 full-access Auto or Opus 5.6 auto. The prompt of a helper begins with the word
// resume, then the task: who coordinates, the seat on the board, the works in order, what not to touch, whom to report to.
// A coordinator gets the line written here and never a letter: AGENT_GUIDE.md, «The coordinator's shift». A prompt file for a coordinator is refused.
// [TESTED: 2026-12-27 · e2e-remote.mjs 15/15 and --look on the real server · testcases/reports/2026-12-27_coordinator_shift.md, the first real successor took the shift by it at 21:33]
import { existsSync, readFileSync } from 'node:fs';
import { openNext } from '../.claude/auto-relay/next-chat.mjs';

/** The whole handover. {old chat} is filled in by next-chat.mjs, only the server knows the id. */
export const shiftLine = (n) => `resume\n\nТы координатор ${n} проекта KUMM. Работай автономно. Веди основную смену, сохрани распределение ролей из STATUS.md. ` +
  `Смену сдаёт координатор ${n - 1}, чат {old chat}: ответь ему одной строкой, что принял. ` +
  `Как принять и вести смену, написано в AGENT_GUIDE.md, раздел «The coordinator's shift». Дела по порядку стоят в верхнем разделе STATUS.md.`;

/** What the words of the command mean, or an Error that says what to do instead. */
export function order(words) {
  const look = words.includes('--look');
  const [first, ...rest] = words.filter((a) => a !== '--look');
  if (first === 'shift') {
    const [n, title, engine = ''] = rest;
    if (!/^[1-9]\d*$/.test(n || '') || !title || !['', 'same'].includes(engine) || rest.length > 3)
      throw new Error('usage: node tools/open_chat.mjs shift <number of the new coordinator> "<title>" [same]');
    return { role: 'coordinator', title, engine, look, prompt: shiftLine(+n) };
  }
  const [title, role = 'helper', engine = ''] = rest;
  if (role === 'coordinator') throw new Error('A coordinator gets one line and no letter: node tools/open_chat.mjs shift <number> "<title>" [same]. AGENT_GUIDE.md, «The coordinator\'s shift»');
  if (!first || !title || role !== 'helper' || engine || rest.length > 2) throw new Error('usage: node tools/open_chat.mjs <prompt file> "<title>" [helper]');
  return { role, title, engine, look, file: first };
}

if (process.argv[1]?.replaceAll('\\', '/').endsWith('/open_chat.mjs')) {
  try {
    const { file, ...o } = order(process.argv.slice(2));
    const from = process.env.CODEX_THREAD_ID || process.env.CLAUDE_CODE_SESSION_ID;
    if (!from) throw new Error('Expected a parent session');
    const prompt = o.prompt ?? readFileSync(file, 'utf8');
    const send = () => openNext({ from, cwd: process.cwd(), way: 'remote', ...o, prompt });
    let r;
    if (o.role === 'helper' && existsSync(new URL('../TEAM_STATUS.md',import.meta.url))) {
      const {preflight,assignmentArea} = await import('./hooks/team-dispatch.mjs');
      preflight(prompt);
      const {launchArea} = await import('./team-board.mjs');
      r = o.look ? await send() : await launchArea(assignmentArea(prompt),send);
    } else r = await send();
    if (o.look && o.prompt) console.log(o.prompt);
    console.log(r.ok ? 'ok' : 'FAILED', r.text);
    process.exitCode = r.ok ? 0 : 1;
  } catch (e) {
    console.error(e.message);
    process.exitCode = 2;
  }
}
