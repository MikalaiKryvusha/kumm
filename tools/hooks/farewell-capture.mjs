#!/usr/bin/env node
// farewell-capture.mjs — хук Claude Code (Stop): прощальное сообщение закрытого чата ложится в файл
// FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md в корне проекта, целиком заменяя прежнее, — следующий чат читает его в /resume.
// Слово владельца 2026-10-30 ≈07:45: `[OWNER]` «это нужно чтобы по хуку ты записывал в FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md,
// полностью стирая то, что там была, и оставляя только твоё прощальное сообщение» · «Я все равно каждый раз это руками копирую и
// вставляю в новый чат, а так оно будет автоматически в файл собираться».
//
// Как: событие Stop на stdin. Прощание — последний текст хода, в котором ПРИНЯТ вызов навыка закрытия (/end-chat-soft или
// /end-chat-force: инструментом Skill — отказанный хуком context-budget не в счёт — или словом владельца «/end-chat-…» в начале хода). Ход — всё, что в журнале
// (transcript_path, JSONL) после последней настоящей реплики владельца. Текст берётся из поля last_assistant_message,
// без него — из журнала: текст ассистента после последнего вызова инструмента в ходе. Ход без закрытия файл не трогает:
// «спасибо» после прощания прощание не затирает. Повторная остановка того же хода (stop_hook_active — другой Stop-хук не дал
// остановиться: knowledge-hook «есть ли новое знание?», страж STATUS) файл НЕ переписывает: агент отвечает на хук строкой
// «новых знаний нет», и она затёрла бы прощание. Вопрос владельца 2026-10-30 ≈08:26: «оно не будет конфликтовать с сообщением о
// записе знаний чата?» — будет, этот же ход в чате показал: knowledge-hook и страж STATUS остановили финал.
//
//   node farewell-capture.mjs                 # событие Stop на stdin; на любом неожиданном — молча 0: хук не ломает сессию
//   node farewell-capture.mjs --out <файл>    # куда писать (проверки tools/test-guards.mjs, часть J)
//
// [NOT-TESTED] живое событие Stop закрытия чата ещё не наблюдалось; часть J test-guards — гигиена на собранных журналах
import { readFileSync, writeFileSync, renameSync } from 'node:fs';
import { join } from 'node:path';

export const FAREWELL_FILE = 'FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md';
// Явная метка прощания (баг 103, 2026-11-17): навыки /end-chat-soft и /end-chat-force кончают прощальное сообщение скрытой строкой `<!-- farewell -->`, и
// сообщение с ней пишется в файл ВСЕГДА — что бы ни было в ходе до него: строка ожидания судьи, уведомление фоновой задачи, отчёт помощника, слова владельца
// посреди закрытия (журналы b9342015, ea639d79, 2a24c0f4 — строка ожидания побеждала; попытка вывести прощание из модели хода — граница по источнику записи и
// «самое длинное побеждает» — опровергнута судьёй на 78 журналах: 9 закрытий теряли прощание из-за слов владельца посреди закрытия, 1 — ответ после прощания
// длиннее его). Без метки — прежнее поведение ниже, без изменений. [TESTED: 2026-11-17 · 15 настоящих закрытий прогнаны остановка за остановкой
// (tools/farewell-replay.mjs): без метки файл тот же, что у прежней версии · testcases/reports/2026-11-17_farewell-capture-marker.md] — путь метки: только
// фикстуры test-guards J (после строки ожидания, уведомления, слов владельца посреди закрытия; длинный ответ после метки не затирает), живое закрытие [NOT-TESTED]
// The mark counts only as the END of the message (judge 2026-11-17: a mark on any line let a code block that shows the convention, mid-chat, overwrite the
// file), on its own line or after the last words («…До встречи. <!-- farewell -->»), and only in a chat that HAS an accepted closure (closedEver below).
export const FAREWELL_MARK = /<!--\s*farewell\s*-->\s*$/;
// Bug 200: what the agent reads when its closing turn tries to stop without the farewell (one refusal per closure).
export const CLOSING_BLOCK = 'farewell-capture (bug 200): this turn accepted /end-chat-soft or /end-chat-force, and its last message does not end with '
  + '<!-- farewell -->. The owner takes a stopped turn for the end of the chat, so do not end a closing turn on a waiting or progress line. Finish the '
  + 'closure in THIS turn: wait for what it needs in the foreground (a build, a push), run its judge pass inline, never as a background helper; then send '
  + 'the farewell as one message ending with <!-- farewell -->. Anything left unfinished is one debt line inside it. Send nothing after the farewell.';
const REFUSED_KEPT = 8;   // refusals remembered, one per transcript: enough for the chats that can close at once on this machine
const CLOSURE_SKILL = /^(?:[^\s:]+:)?end-chat-(?:soft|force)$/;
const CLOSURE_COMMAND = /<command-name>\/?end-chat-(?:soft|force)<\/command-name>/;
const isClosureSkill = (input) => CLOSURE_SKILL.test(String(input?.skill || input?.name || '').trim().replace(/^\/+/, '').split(/\s+/, 1)[0]);

// → true when the whole transcript has an accepted closure (the Skill call's result not is_error, or the owner's /end-chat-… command) — the mark's licence.
export function closedEver(lines) {
  const pending = new Set();
  for (const l of lines) {
    if (!l.includes('end-chat-') && !l.includes('tool_result')) continue;   // cheap pre-filter: the transcript is megabytes
    let rec; try { rec = JSON.parse(l); } catch { continue; }
    const c = rec && rec.message ? rec.message.content : undefined;
    const bs = Array.isArray(c) ? c : typeof c === 'string' ? [{ type: 'text', text: c }] : [];
    if (rec.type === 'user' && !rec.isMeta && bs.some((b) => b && b.type === 'text' && CLOSURE_COMMAND.test(b.text || ''))) return true;
    for (const b of bs) {
      if (!b) continue;
      if (rec.type === 'assistant' && b.type === 'tool_use' && b.name === 'Skill' && isClosureSkill(b.input)) pending.add(String(b.id));
      if (rec.type === 'user' && b.type === 'tool_result' && pending.has(String(b.tool_use_id)) && b.is_error !== true) return true;
    }
  }
  return false;
}

const contentOf = (rec) => (rec && rec.message ? rec.message.content : undefined);
const blocks = (c) => (Array.isArray(c) ? c.filter(Boolean) : typeof c === 'string' ? [{ type: 'text', text: c }] : []);

// Настоящая реплика владельца: user, не служебная (isMeta — тело навыка, напоминания), не результат инструмента,
// не обёртка локальной команды CLI (/effort и подобные пишутся как <local-command-caveat>). Уведомление фоновой задачи (<task-notification>,
// user с isMeta false) ход РВЁТ — известная дыра: прощание, написанное после ожидания фонового судьи, теряется, автосжатие рвёт ход так же;
// попытка 2026-11-14 не считать уведомление репликой дала регресс (старое закрытие гасило новый приказ владельца, пришедший очередью) и
// откатана — bugs/103_farewell_capture_turn_split_by_notification_and_compaction.md.
const NOT_OWNER = /^\s*<local-command-caveat>/;
function isOwnerPrompt(rec) {
  if (!rec || rec.type !== 'user' || rec.isMeta) return false;
  const bs = blocks(contentOf(rec));
  if (!bs.length || bs.some((b) => b.type === 'tool_result')) return false;
  const text = bs.filter((b) => b.type === 'text').map((b) => b.text).join('\n');
  return Boolean(text.trim()) && !NOT_OWNER.test(text);
}

// → { closed, text }: был ли в последнем ходе навык закрытия, и последний текст хода по журналу.
export function readTurn(lines) {
  const recs = [];
  for (const l of lines) { if (!l.trim()) continue; try { recs.push(JSON.parse(l)); } catch { /* битая строка журнала */ } }
  let start = 0;
  for (let i = recs.length - 1; i >= 0; i--) if (isOwnerPrompt(recs[i])) { start = i; break; }
  const turn = recs.slice(start);
  // Отклонённый вызов навыка закрытия — не закрытие: ворота хука context-budget отказывают /end-chat-force ниже 92 % (и мягкому ниже 85 %), и такой
  // отказ раньше выключал автономный режим и писал ложное прощание (судья 2026-11-14 22:4x, проверено фикстурой на 86 %). Закрытие навыком считается,
  // только пока его tool_result не пришёл с is_error. Отказ гасит ТОЛЬКО свой вызов: принятое раньше мягкое закрытие и отказанное потом срочное — это
  // закрытие (судья, раунд 2: иначе прощание терялось, а страж автономности гнал церемонию заново). Вызов без ответа (нет id) — считается.
  // [TESTED: 2026-11-14 · testcases/reports/2026-11-14_context-budget-soft-80-force-92.md · test-guards J, K]
  // Вызовов в полёте может быть несколько (параллельная пачка: мягкое и срочное одним сообщением — судья, раунд 3): каждый ждёт СВОЙ ответ.
  let byCommand = '', accepted = '', tail = [];
  const pending = [];
  for (const rec of turn) {
    const bs = blocks(contentOf(rec));
    if (rec.type === 'user') {
      const text = bs.filter((b) => b.type === 'text').map((b) => b.text).join('\n');
      if (!rec.isMeta && CLOSURE_COMMAND.test(text)) byCommand = String(rec.uuid || 'command');
      for (const b of bs) {
        const i = b.type === 'tool_result' ? pending.indexOf(b.tool_use_id) : -1;
        if (i < 0) continue;
        if (b.is_error !== true) accepted = pending[i];
        pending.splice(i, 1);
      }
      if (bs.some((b) => b.type === 'tool_result')) tail = [];
      continue;
    }
    if (rec.type !== 'assistant') continue;
    for (const b of bs) {
      if (b.type === 'tool_use') {
        if (b.name === 'Skill' && isClosureSkill(b.input)) pending.push(String(b.id || 'skill:' + (rec.uuid || '')));
        tail = [];
      } else if (b.type === 'text' && b.text && b.text.trim()) tail.push(b.text);
    }
  }
  const closureId = pending[pending.length - 1] || accepted || byCommand;
  return { closed: Boolean(closureId), closureId, text: tail.join('\n\n').trim() };
}

function main() {
  const args = process.argv.slice(2);
  const outArg = args.indexOf('--out');
  const event = JSON.parse(readFileSync(0, 'utf8') || '{}');
  // stop_hook_active НЕ причина молчать: он стоит и на ПЕРВОЙ остановке после закрытия, если раньше в том же ходе другой Stop-хук не
  // пустил остановку (2026-10-30 11:4x: закрытие после отказов стража автономности — прощание не записалось, владелец: «опять расходится
  // твое сообщение с тем, что в FAREWELL_MESSAGE…»). Защита от «новых знаний нет» — номер закрытия: одно закрытие пишет файл один раз.
  if (!event.transcript_path) return;
  const lines = readFileSync(event.transcript_path, 'utf8').split('\n');
  const turn = readTurn(lines);
  const stateFile = (outArg >= 0 && args[outArg + 1] ? args[outArg + 1] : join(process.env.CLAUDE_PROJECT_DIR || event.cwd || process.cwd(), FAREWELL_FILE)) + '.state';
  const last = typeof event.last_assistant_message === 'string' ? event.last_assistant_message : '';
  // помеченное прощание — всегда, если в чате было принятое закрытие (метка в шапке файла); состояние — номер закрытия хода, чтобы остановки после него его не затёрли
  if (FAREWELL_MARK.test(last) && (turn.closed || closedEver(lines))) {
    const marked = last.replace(FAREWELL_MARK, '').trim();
    if (!marked) return;
    const outM = outArg >= 0 && args[outArg + 1] ? args[outArg + 1] : join(process.env.CLAUDE_PROJECT_DIR || event.cwd || process.cwd(), FAREWELL_FILE);
    writeFileSync(outM + '.tmp', marked + '\n', 'utf8');
    renameSync(outM + '.tmp', outM);
    let refused = {};   // bug 200: the refusals of other chats survive this write
    try { refused = JSON.parse(readFileSync(stateFile, 'utf8')).refused || {}; } catch { /* нет записи */ }
    writeFileSync(stateFile, JSON.stringify({ closureId: turn.closureId || 'marked', marked: true, transcript: event.transcript_path, refused, at: new Date().toISOString() }));
    return;
  }
  if (!turn.closed) return;
  let seen = '', state = {};
  try { state = JSON.parse(readFileSync(stateFile, 'utf8')) || {}; seen = state.closureId || ''; } catch { /* нет записи */ }
  // Помеченное прощание этого чата уже в файле — сообщение без метки после него (поправка по Stop-хуку) его не затирает
  // (2026-12-11 22:45: поправка одного слова заменила прощание; владелец «чини хук»). [NOT-TESTED]
  // …but only the marked farewell of THIS closure: a second closure later in the same chat is written and refused like the first
  // (judge 2026-12-19, finding 4). 'marked' is the id the marked path records when the turn split hid the closure (bug 103).
  if (state.marked && state.transcript === event.transcript_path && (state.closureId === turn.closureId || state.closureId === 'marked')) return;
  // Bug 200 (2026-12-19): the closing turn must not END without the marked farewell. The chat a80b4904 accepted /end-chat-soft at 22:41, launched a
  // background judge, cleaned folders and stopped at 22:43 on «Жду отчёта проверяющего, отправка коммитов будет после него»; the owner took the stopped turn
  // for the end of the chat, the farewell was never written, the closing commit was never pushed, and this hook put the waiting line into the file
  // (the owner: «прощальное письмо написано было неправильно, ты, клод, опять сломался в этом месте»). The mark protects only a farewell that exists, so
  // the FIRST unmarked stop of a closure is refused ONCE: the agent writes the farewell now. That stop still writes the file as before and records the
  // closure, so an unmarked answer to another Stop hook at the next stop cannot overwrite it; only the marked farewell does (judge 2026-12-19, finding 1).
  // Refusals are remembered per transcript (a small map): two chats closing at once each get one refusal (finding 5). Fail-open, no loop.
  // @guard closing-turn-ends-on-farewell
  // THREAT:         a closing turn stops on a waiting or progress line (background judge, build, push pending) and the next chat gets no farewell
  // PROVED-AGAINST: test-guards part J «bug 200» cases on the old hook (it wrote the waiting line, printed no block); replay of transcript a80b4904 cut at 22:43:53
  // GAP:            the KAIF hook .kaif/hooks/stop-farewell-capture.mjs still writes every stop of a closing turn; a reply to a judge notification that arrives
  //                 AFTER the farewell can still overwrite the file through it (send nothing after the farewell; run the closure's judge inline)
  // ON-REAL-PATH:   NOT YET (the next real closure)
  const refused = state.refused && typeof state.refused === 'object' ? state.refused : {};
  const refuse = refused[event.transcript_path] !== turn.closureId;
  let written = seen === turn.closureId;   // вторая остановка того же закрытия файл не переписывает
  if (!written) {
    const text = (typeof event.last_assistant_message === 'string' && event.last_assistant_message.trim())
      ? event.last_assistant_message.trim() : turn.text;
    if (text) {
      const out = outArg >= 0 && args[outArg + 1] ? args[outArg + 1]
        : join(process.env.CLAUDE_PROJECT_DIR || event.cwd || process.cwd(), FAREWELL_FILE);
      // Через временный файл и переименование: оборванная запись не оставит следующему чату половину прощания.
      const tmp = out + '.tmp';
      writeFileSync(tmp, text + '\n', 'utf8');
      renameSync(tmp, out);
      written = true;
    }
  }
  if (!written && !refuse) return;
  const keep = Object.entries(refused).filter(([path]) => path !== event.transcript_path).slice(-(REFUSED_KEPT - 1));
  writeFileSync(stateFile, JSON.stringify({
    closureId: written ? turn.closureId : seen, transcript: event.transcript_path,
    refused: Object.fromEntries([...keep, [event.transcript_path, turn.closureId]]), at: new Date().toISOString(),
  }));
  // the state is written before the refusal is printed: a failed write throws here, prints nothing and cannot loop
  if (refuse) process.stdout.write(JSON.stringify({ decision: 'block', reason: CLOSING_BLOCK }));
}

// Прямой запуск — хук; импорт (autonomy-guard берёт readTurn) — только функции, без чтения stdin и выхода.
const isDirectRun = process.argv[1] && import.meta.url.endsWith(process.argv[1].split(/[\\/]/).pop());
if (isDirectRun) {
  try { main(); } catch { /* fail-open: хук никогда не мешает остановке */ }
  process.exit(0);
}
