#!/usr/bin/env node
// Opens one more chat on RemoteLLM, the owner's chat server on this machine: a helper, or the next chat after a closing. Only on his word.
//   node tools/open_chat.mjs <prompt file, UTF-8> "<title>"
// The new chat gets project, mode, model and effort of the chat that runs this command, never more rights. The prompt begins with the word
// resume, then the task: who coordinates, the seat on the board, the works in order, what not to touch, whom to report to.
// [NOT-TESTED as this file. The same call from .work/names044/open_helper.mjs opened the helper of 19:19 on 2026-12-23, it ran its resume and answered.]
import { readFileSync } from 'node:fs';
import { openNext } from '../.claude/auto-relay/next-chat.mjs';

const [file, title] = process.argv.slice(2);
if (!file || !title) {
  console.error('usage: node tools/open_chat.mjs <prompt file> "<title>"');
  process.exit(2);
}
const r = await openNext({ from: process.env.CLAUDE_CODE_SESSION_ID || '', prompt: readFileSync(file, 'utf8'), title, cwd: process.cwd(), way: 'remote' });
console.log(r.ok ? 'ok' : 'FAILED', r.text);
process.exitCode = r.ok ? 0 : 1;
