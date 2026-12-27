#!/usr/bin/env node
// Opens one more chat on RemoteLLM, the owner's chat server on this machine: a helper, or the next chat after a closing. Only on his word.
//   node tools/open_chat.mjs <prompt file, UTF-8> "<title>" [helper|coordinator] [same] [--look]
// same: the program, model and effort of this chat, so a Claude chat opens a Claude one. Without it the new chat is Codex. --look opens nothing.
// House rule 5 selects project Full Auto before delivery. The prompt begins with the word
// resume, then the task: who coordinates, the seat on the board, the works in order, what not to touch, whom to report to.
// [NOT-TESTED as this file. The same call from .work/names044/open_helper.mjs opened the helper of 19:19 on 2026-12-23, it ran its resume and answered.]
import { readFileSync } from 'node:fs';
import { openNext } from '../.claude/auto-relay/next-chat.mjs';

const look = process.argv.includes('--look');
const [file, title, role = 'helper', engine = ''] = process.argv.slice(2).filter((a) => a !== '--look');
if (!file || !title) {
  console.error('usage: node tools/open_chat.mjs <prompt file> "<title>" [coordinator]');
  process.exit(2);
}
const from = process.env.CODEX_THREAD_ID || process.env.CLAUDE_CODE_SESSION_ID;
if (!from || !['helper', 'coordinator'].includes(role) || !['', 'same'].includes(engine)) throw new Error('Expected a parent session and a valid team role');
const r = await openNext({ from, role, prompt: readFileSync(file, 'utf8'), title, cwd: process.cwd(), way: 'remote', engine, look });
console.log(r.ok ? 'ok' : 'FAILED', r.text);
process.exitCode = r.ok ? 0 : 1;
