// Nobody writes a Russian text for the player before the manual of clean Russian has been read in this very chat within the last hour: lines of the game, README, the guide, notes of a release.
// Order of KRINIK, 2 January 2027, 21:35, PROJECT_HISTORY.md#quotation-marks. Called by ui-manual.mjs, which both engines run before every tool, so no new wiring and no new trust is asked for.
// The older gate style-gate.mjs --cyrillic covers every Russian word, in Claude alone and with one stamp for all chats. This one covers the texts of the product, in Codex too, a stamp for a chat.
// refusal(event) gives the words of the refusal or nothing. Reading the manual whole, by the Read tool or by cat, type or Get-Content, sets the stamp.
// [TESTED: 2027-01-02 · selftest, twelve events, and live events through ui-manual.mjs · testcases/reports/2027-01-02_coord82.md#russian-hook]
import { createHash } from 'node:crypto';
import { mkdirSync, mkdtempSync, rmSync, statSync, utimesSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../../', import.meta.url));
export const MANUAL = join(root, 'krinik-stylometry', 'russian_norms', 'RUSSIAN_RULES.md');
const HOUR = 60 * 60 * 1000;
const PRODUCT = /README[\w.-]*\.(?:md|html)|docs[\\/]+(?:releases|guide|roadmap)|VERSION_HISTORY|[\\/]\d+\.\d+\.\d+[\w.-]*\.md|[\\/]ru\.md|locres|LocRes|journals|strings?\.(?:py|json|csv|txt)|tools[\\/]+pack\d+[\\/]|Scripts[\\/]+[\w-]+\.lua|KrinikOblivion\w+[\\/]/;
const CYRILLIC = /[А-Яа-яЁё]/;
const WRITES = />|Set-Content|Add-Content|Out-File|write_text|write_bytes|writeFile|\.write\(|sed -i|\*\*\* (?:Add|Update) File|polish\.py|\btee\b/;
const READS = /\b(?:cat|type|Get-Content|gc)\b[^|;&\r\n]*RUSSIAN_RULES\.md(?![^;&\r\n]*(?:-TotalCount|-Tail|\bhead\b|\btail\b|Select-Object|\bsed\b))/i;

export function refusal(event, dir = join(root, '.work', 'russian-texts-hook'), now = Date.now()) {
  if (event.hook_event_name !== 'PreToolUse') return '';
  const session = event.session_id || process.env.CODEX_THREAD_ID;
  if (!session) return '';
  const stamp = join(dir, createHash('sha256').update(JSON.stringify([session, event.agent_id || ''])).digest('hex'));
  const input = event.tool_input || {};
  const file = String(input.file_path || input.path || '');
  const words = typeof input === 'string' ? input : JSON.stringify(input);
  const command = typeof input === 'string' ? input : String(input.command || input.cmd || input.patch || input.input || input.code || words);   // functions.exec of Codex carries its script in a field of its own
  const whole = /RUSSIAN_RULES\.md$/.test(file) && /^Read$/i.test(event.tool_name || '') && !(Number(input.offset) > 1) && !input.limit;
  if (whole || READS.test(command)) {
    mkdirSync(dir, { recursive: true });
    writeFileSync(stamp, '');
    return '';
  }
  const editor = /^(?:Write|Edit|MultiEdit)$/.test(event.tool_name || '');
  const target = editor ? file : command;
  if (!PRODUCT.test(target) || !CYRILLIC.test(words) || /RUSSIAN_RULES\.md/.test(file) || (!editor && !WRITES.test(command))) return '';
  const read = statSync(stamp, { throwIfNoEntry: false })?.mtimeMs ?? 0;
  const changed = statSync(MANUAL, { throwIfNoEntry: false })?.mtimeMs ?? 0;
  if (read && read >= changed && now - read < HOUR) return '';
  const why = !read ? 'ещё не прочитано' : read < changed ? 'изменилось после чтения' : 'прочитано больше часа назад';
  return `russian-texts: это русский текст для игрока, а руководство по чистому русскому языку в этом чате ${why}. ` +
    `Прочти целиком ${MANUAL.replaceAll('\\', '/')} и повтори действие. Слово Николая от 2 января 2027, PROJECT_HISTORY.md#quotation-marks.`;
}

if (process.argv[2] === '--selftest' && process.argv[1]?.endsWith('russian-texts.mjs')) {
  const dir = mkdtempSync(join(tmpdir(), 'ru-'));
  const ask = (tool_name, tool_input, now, session_id = 's') => !!refusal({ hook_event_name: 'PreToolUse', session_id, tool_name, tool_input }, dir, now);
  const notes = { file_path: 'D:/x/docs/releases/0.6.1.md', content: 'Скелеты целы.' };
  const cases = [
    ['notes before reading', ask('Write', notes), true],
    ['a patch of Codex before reading', ask('apply_patch', { input: '*** Update File: README.md\n+Сборка' }), true],
    ['a shell that writes game lines', ask('exec_command', { cmd: 'python x.py > tools/pack070/quest_journals.py # Дневник' }), true],
    ['a search is no writing', ask('exec_command', { cmd: 'grep -n Дневник README.md' }), false],
    ['English notes', ask('Write', { file_path: 'docs/releases/0.6.1.md', content: 'Skeletons are whole.' }), false],
    ['a working note', ask('Write', { file_path: '.work/a/plan.txt', content: 'Заметка' }), false],
    ['a part of the manual', ask('Read', { file_path: MANUAL, offset: 50, limit: 9 }), false],
    ['still closed behind a part', ask('Write', notes), true],
    ['the whole manual by cat', ask('exec_command', { cmd: 'cat krinik-stylometry/russian_norms/RUSSIAN_RULES.md' }), false],
  ];
  const fresh = Math.max(Date.now(), statSync(MANUAL).mtimeMs) + 1000;
  const mark = join(dir, createHash('sha256').update(JSON.stringify(['s', ''])).digest('hex'));
  utimesSync(mark, fresh / 1000, fresh / 1000);
  cases.push(['open behind it', ask('Write', notes, fresh + 1), false], ['closed after an hour', ask('Write', notes, fresh + HOUR + 1), true],
    ['another chat reads for itself', ask('Write', notes, fresh, 't'), true]);
  rmSync(mark);
  const bad = cases.filter(([, got, want]) => got !== want);
  console.log(`${cases.length - bad.length} of ${cases.length}`, bad.map(([name]) => name).join(', '));
  process.exit(bad.length ? 1 : 0);
}
