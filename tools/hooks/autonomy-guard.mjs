#!/usr/bin/env node
// autonomy-guard.mjs — хук Claude Code: приказ владельца «работай автономно» держится механикой, а не памятью агента.
// Слово владельца 2026-10-30 ≈09:5x: `[OWNER]` «Я давал тебе команду работать автономно, не задал время, до которого работать - это значит я
// ожидал: ты работаешь автономно; когда окно контекста переполняется - ты начинаешь завершать дела, и начинаешь закрытие чата; по закрытию чата
// пишешь прощальное сообщение» · «Почему так не сработало?». Не сработало, потому что агент сам кончил ход «на удобном месте» при 68 % окна (на
// глаз решил, что контекст большой), не вошёл в /dayloop, а ни один Stop-хук такой остановки не запрещал (KUMM EXP-0379).
//
//   UserPromptSubmit: «работай автономно / работай сам / автопилот» → режим ВКЛ (`.kaif/autonomy.json`); «стоп / пауза / хватит / остановись» в
//                     начале сообщения → ВЫКЛ. Остальные реплики режим не трогают: вопрос посреди автономной работы — ответить и работать дальше.
//   Stop:             режим ВКЛ → остановку не пускает: окно < 80 % — «работай дальше»; ≥ 80 % — «доведи работу до среза»;
//                     ≥ 85 % — «закрывай мягко»; ≥ 92 % — «закрывай срочно» (пороги хука context-budget). Ход, в котором
//                     ПРИНЯТ вызов навыка закрытия (отказанный хуком — не в счёт), пускает и режим выключает. Объявленное исключение — строка `<!-- autonomy-pause: <почему> -->` в
//                     последнем сообщении (всё оставшееся ждёт владельца, и он позван голосом).
//
//   node autonomy-guard.mjs                 # событие на stdin; на любом неожиданном — молча 0
//   node autonomy-guard.mjs --state <файл>  # где маркер (проверки tools/test-guards.mjs, часть K)
//
// [TESTED: 2026-10-30 · testcases/reports/2026-10-30_autonomy-guard-wider-order.md (verdict partial) · arming: part K incl. the owner's «гоу автономно», red on the old pattern; the live marker flips on his words · a live Stop refused by the guard: NOT yet observed]
// [TESTED: 2026-11-14 · testcases/reports/2026-11-14_context-budget-soft-80-force-92.md · the 80 / 92 % steps, the boundaries 79.9 / 80 / 91.9 / 92, a refused closure keeps the mode on (part K); a Stop on this live session's transcript blocked «не останавливайся»]
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { lastUsage, contextOf, WINDOW, PCT_CUT, PCT_SOFT, PCT_FORCE, shown } from '../../.claude/hooks/context-budget.mjs';
import { readTurn, FAREWELL_MARK, closedEver } from './farewell-capture.mjs';

// Any «автономно / автономный…» is the order, whatever word stands before it («гоу автономно», «давай автономно», «работай автономно»):
// 2026-10-30 ≈16:00 «гоу автономно, делаем дальше сборку» slipped past the old «работай автономно» pattern and the agent stopped
// (`[OWNER]` «а чего ты стал? … или я не говорил работать автономно?»). A negation right before it («не работай автономно») is not the order.
const ON = /автономн|автопилот|(работай|работать)\s+сам/i;
const NOT_ON = /(^|[\s,.!?])не\s+(работай\s+|работать\s+)?(автономн|сам)/i;
export const OFF = /^\s*(стоп|stop|пауза|хватит|остановись)(?=$|[\s,.!?])/i;   // \b в JS не видит границу кириллицы; the owner's stop word ends an auto-relay run too (.claude/hooks/relay-hook.mjs)
const PAUSE_MARK = /<!--\s*autonomy-pause:\s*(\S[^>]*)/;
// «Жду письма» is no pause: a letter comes by itself into the middle of the work (the owner, 2026-12-27 20:22, EXP-0915: coordinator 25 stopped eleven times on
// that excuse and this hook let it pass). A chat that has looked through the whole backlog says «свободен» and passes.
const WAITS = /жд[уеёи]|ожида|\bwait/i, LETTER = /пис(ь|е)м|сообщени|ответ[а-я]*\s+(от\s+)?(координатор|чат|коллег|помощник)|\bletter|\bmessage/i, FREE = /свобод/i;
export const waitsForLetter = (reason) => WAITS.test(reason) && LETTER.test(reason) && !FREE.test(reason);

export function decideStop({ on, pct, closed, text }) {
  if (!on) return null;
  if (closed) return { off: true };
  const pause = PAUSE_MARK.exec(text || '');
  if (pause && !waitsForLetter(pause[1])) return null;
  const p = shown(pct);   // вниз до десятой: «окно 80 % < 80 %» на 79.6 % звало закрываться (судья 2026-11-14)
  if (pct >= PCT_FORCE) return { block: `autonomy-guard: автономный режим и окно ${p} % ≥ ${PCT_FORCE} % — закрывай чат срочно: /end-chat-force (короткая передача дел, коммит, пуш, прощание — его запишет хук прощания).` };
  if (pct >= PCT_SOFT) return { block: `autonomy-guard: автономный режим и окно ${p} % ≥ ${PCT_SOFT} % — не останавливайся: доделай текущую работу до среза и закрывай чат мягко: /end-chat-soft целиком (судья, передача дел, коммит, пуш, прощальное сообщение — его запишет хук прощания).` };
  if (pct >= PCT_CUT) return { block: `autonomy-guard: автономный режим и окно ${p} % ≥ ${PCT_CUT} % — доведи текущую работу до логического среза и обнови STATUS.md. Не бери новой тяжёлой задачи по своей инициативе.` };
  if (pause) return { block: `autonomy-guard: письма не ждут без работы, они приходят сами (владелец, 27.12 20:22, правило 5). Возьми следующее независимое дело: STATUS.md, план, открытые баги. Всё просмотрено и дела нет? Сообщи координатору и напиши в паузе «свободен: что просмотрено».` };
  return { block: `autonomy-guard: владелец велел работать автономно, окно ${p} % < ${PCT_SOFT} % — не останавливайся. Бери следующий пункт беклога (/dayloop: STATUS «Where to continue», план 36) и работай в обычном темпе. Всё оставшееся ждёт владельца — позови голосом (node .kaif/tools/contour/review.mjs --call "<что нужно>") и поставь в последнем сообщении <!-- autonomy-pause: <почему> -->.` };
}

function main() {
  const args = process.argv.slice(2);
  const i = args.indexOf('--state');
  const ev = JSON.parse(readFileSync(0, 'utf8') || '{}');
  const state = i >= 0 && args[i + 1] ? args[i + 1] : join(process.env.CLAUDE_PROJECT_DIR || ev.cwd || process.cwd(), '.kaif', 'autonomy.json');
  let st = { on: false };
  try { if (existsSync(state)) st = JSON.parse(readFileSync(state, 'utf8')); } catch { /* битый маркер — выключен */ }

  if (ev.hook_event_name === 'UserPromptSubmit') {
    const p = String(ev.prompt || '');
    if (OFF.test(p)) writeFileSync(state, JSON.stringify({ on: false, at: new Date().toISOString(), by: p.slice(0, 80) }));
    else if (ON.test(p) && !NOT_ON.test(p)) writeFileSync(state, JSON.stringify({ on: true, at: new Date().toISOString(), by: p.slice(0, 80) }));
    return;
  }
  if (ev.hook_event_name !== 'Stop' || !st.on) return;
  const usage = ev.transcript_path ? lastUsage(ev.transcript_path) : null;
  const pct = usage ? (contextOf(usage) / WINDOW) * 100 : 0;
  const lines = ev.transcript_path ? readFileSync(ev.transcript_path, 'utf8').split('\n') : [];
  const turn = lines.length ? readTurn(lines) : { closed: false, text: '' };
  const text = typeof ev.last_assistant_message === 'string' && ev.last_assistant_message ? ev.last_assistant_message : turn.text;
  // The marked farewell is a closure too when a notification split the turn (judge 2026-11-17, bug 103): without it the guard would order a second ceremony.
  const closed = turn.closed || (FAREWELL_MARK.test(text) && closedEver(lines));
  const d = decideStop({ on: st.on, pct, closed, text });
  if (!d) return;
  if (d.off) { writeFileSync(state, JSON.stringify({ on: false, at: new Date().toISOString(), by: 'closure skill' })); return; }
  process.stdout.write(JSON.stringify({ decision: 'block', reason: d.block }));
}

// Direct run — the hook; an import (relay-hook takes OFF) — only the exports, no stdin, no exit.
const isDirectRun = process.argv[1] && import.meta.url.endsWith(process.argv[1].split(/[\\/]/).pop());
if (isDirectRun) {
  try { main(); } catch { /* fail-open */ }
  process.exit(0);
}
