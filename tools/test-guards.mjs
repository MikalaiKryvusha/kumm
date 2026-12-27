#!/usr/bin/env node
// test-guards.mjs — набор проверок двух стражей 2026-09-18, живущий в репозитории, а не в скретчпаде сессии
// (TESTING_FRAMEWORK → «The work produces its own means of checking»: проверка, оставшаяся в скретчпаде, умирает
// вместе с сессией; первые наборы этих стражей там и лежали — находка судьи).
//
//   node tools/test-guards.mjs          # из корня репозитория; код 0 — все случаи как ожидалось, 1 — нет
//
// Части A–G (E — хук методички перевода, 2026-10-06; F — хук тест-кейсов; G — хук штампов, 2026-10-07):
//   A. tools/hooks/no-backslash-heredoc.mjs — события PreToolUse, собранные в JS (ни одна оболочка не трогает слэши);
//   B. tools/check-claim-before-evidence.mjs в режиме файлов;
//   C. он же в режиме --staged, в одноразовых git-репозиториях;
//   D. tools/hooks/pre-commit целиком в одноразовом репозитории: коммит из переименования с выдуманным штампом;
//   E. tools/hooks/style-gate.mjs — запись перевода без прочитанной методички (метка во временном каталоге).
// Временные каталоги создаются в системном temp и убираются ПЕРЕЧИСЛЕНИЕМ: сначала каждый файл, потом пустые
// каталоги снизу вверх — рекурсивное удаление одной командой в этом проекте запрещено правилом владельца.
// Это гигиена стражей (самопроверка прибора), а не функциональный прогон: функциональные прогоны — настоящий
// коммит и настоящий вызов Bash — описаны в отчётах testcases/reports/.
import { spawnSync, execFileSync } from 'node:child_process';
import { mkdtempSync, writeFileSync, mkdirSync, readdirSync, statSync, unlinkSync, rmdirSync, copyFileSync, utimesSync, readFileSync, existsSync } from 'node:fs';
import { join, resolve, sep } from 'node:path';
import { tmpdir } from 'node:os';

const ROOT = process.cwd();
const HOOK = resolve(ROOT, 'tools/hooks/no-backslash-heredoc.mjs');
const GUARD = resolve(ROOT, 'tools/check-claim-before-evidence.mjs');
const BS = String.fromCharCode(92), NL = String.fromCharCode(10), CRLF = String.fromCharCode(13, 10), TAB = String.fromCharCode(9);
const pad = (n) => String(n).padStart(2, '0');
const localStamp = (ms) => { const d = new Date(ms); return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`; };
const offset = (() => { const m = -new Date().getTimezoneOffset(); const s = m >= 0 ? '+' : '-'; const a = Math.abs(m); return `${s}${pad(Math.floor(a / 60))}:${pad(a % 60)}`; })();
// Прошлое и будущее держатся внутри СЕГОДНЯШНИХ суток: «сейчас ± 10 минут» у полуночи уезжало во вчера / в завтра, и
// controls-loose-times краснел ни за что (прогон 2026-10-08 00:00 — 97 из 98, в 00:01 и 01:31 — 98 из 98). Остаётся окно
// в одну минуту (23:59 — будущее равно «сейчас»): GAP, а не ложь стража.
const DAY_START = new Date(); DAY_START.setHours(0, 0, 0, 0);
const DAY_LAST_MINUTE = DAY_START.getTime() + 86400000 - 60000;
const FUT = localStamp(Math.min(Date.now() + 10 * 60000, DAY_LAST_MINUTE));
const PAST = localStamp(Math.max(Date.now() - 10 * 60000, DAY_START.getTime()));
const TOMORROW = localStamp(Date.now() + 26 * 3600000);
// clamped to the local day like FUT: unclamped, «now + 10 min» after 23:50 lands TOMORROW and the today-only guard rightly ignores it — the case
// went red at 23:57 on 2026-11-14 (a midnight flake of the fixture, not of the guard)
const FUT_Z_FRAC = new Date(Math.min(Date.now() + 10 * 60000, DAY_LAST_MINUTE)).toISOString();   // 2026-…T…:…:….123Z
const EXISTING_REPORT = 'testcases/reports/2026-09-18_kaif-update-sweep.md';

let bad = 0, total = 0;
const check = (name, got, want) => { total++; const ok = got === want; if (!ok) bad++; console.log(`${ok ? 'ok  ' : 'FAIL'} ${got} (want ${want}) — ${name}`); };

const TMP_PREFIX = join(tmpdir(), 'kumm-test-guards-');
const tmps = [];
const newTmp = () => { const d = mkdtempSync(TMP_PREFIX); tmps.push(d); return d; };
function removeByEnumeration(dir) {
  if (!resolve(dir).startsWith(TMP_PREFIX)) throw new Error('refusing to clean outside the tool temp: ' + dir);
  const files = [], dirs = [];
  const walk = (p) => { for (const n of readdirSync(p)) { const q = join(p, n); if (statSync(q).isDirectory()) { dirs.push(q); walk(q); } else files.push(q); } };
  walk(dir);
  for (const f of files) unlinkSync(f);
  for (const d of dirs.sort((a, b) => b.split(sep).length - a.split(sep).length)) rmdirSync(d);
  rmdirSync(dir);
}

// ---------- A. the heredoc hook
console.log('A. no-backslash-heredoc');
const hookCase = (name, input, want) => check(name, spawnSync(process.execPath, [HOOK], { input, encoding: 'utf8' }).status, want);
const ev = (command) => JSON.stringify({ hook_event_name: 'PreToolUse', tool_name: 'Bash', tool_input: { command } });
hookCase("<<'EOF', slash in body", ev("cat > x <<'EOF'" + NL + "p = '." + BS + "Deploy-ModPack.ps1'" + NL + 'EOF'), 2);
hookCase('<<EOF, double slash in body', ev('cat > x <<EOF' + NL + 'a' + BS + BS + 'b' + NL + 'EOF'), 2);
hookCase('<<-END, tab-indented end', ev('cat <<-END' + NL + TAB + 'C:' + BS + 'x' + NL + TAB + 'END'), 2);
hookCase('<<' + BS + 'EOF (judge 2026-09-18)', ev('cat > x <<' + BS + 'EOF' + NL + 'C:' + BS + 'probe' + NL + 'EOF'), 2);
hookCase("<<'END.' (judge)", ev("cat > x <<'END.'" + NL + 'C:' + BS + 'probe' + NL + 'END.'), 2);
hookCase("<<'my-eof' (judge)", ev("cat > x <<'my-eof'" + NL + 'C:' + BS + 'probe' + NL + 'my-eof'), 2);
hookCase('<<"EOF"', ev('cat > x <<"EOF"' + NL + 'C:' + BS + 'probe' + NL + 'EOF'), 2);
hookCase('CRLF command', ev("cat > x <<'EOF'" + CRLF + 'C:' + BS + 'probe' + CRLF + 'EOF'), 2);
hookCase('two heredocs, slash only in the second', ev('cat <<A <<B' + NL + 'one' + NL + 'A' + NL + 'two' + BS + NL + 'B'), 2);
hookCase('control: heredoc without a slash', ev("cat > x <<'EOF'" + NL + 'plain' + NL + 'EOF'), 0);
hookCase('control: slash outside the body', ev("grep 'a" + BS + "|b' f && cat <<'EOF'" + NL + 'plain' + NL + 'EOF'), 0);
hookCase('control: here-string <<<', ev('cat <<< "a' + BS + 'b"'), 0);
hookCase('control: no heredoc, slash in args', ev('echo a' + BS + 'b'), 0);
hookCase('control: arithmetic shift, no slash anywhere', ev('echo $((1<<2))'), 0);
hookCase('control: another tool', JSON.stringify({ tool_name: 'Write', tool_input: { content: 'a' + BS + 'b' } }), 0);
hookCase('control: garbage on stdin (fail-open)', '{not json', 0);
// 2026-10-10 (EXP-0199): обратная кавычка в коде python -c "…" / node -e "…" — bash подставляет её раньше интерпретатора.
const BT = String.fromCharCode(96);
hookCase('python -c "…", backtick inside', ev('python -c "x=\'' + BT + 'a' + BT + '\'; print(x)"'), 2);
hookCase('node -e "…", backtick inside', ev('node -e "console.log(\'' + BT + 'x' + BT + '\')"'), 2);
hookCase('python by path with -I, backtick inside', ev('/d/t/python.exe -I -c "s=\'(' + BT + 'r.md' + BT + ')\'"'), 2);
hookCase('PYTHONIOENCODING=utf-8 python -c, backtick on line 2', ev('PYTHONIOENCODING=utf-8 python -c "' + NL + 'row=\'' + BT + 'cfg' + BT + '\'"'), 2);
hookCase('control: python -c without a backtick', ev('python -c "print(1)"'), 0);
hookCase('control: python -c in single quotes with a backtick', ev("python -c 'x=\"" + BT + "a" + BT + "\"'"), 0);
hookCase('control: backtick in another command, python -c clean', ev('echo ' + BT + 'date' + BT + '; python -c "print(2)"'), 0);
hookCase('control: escaped quote, no backtick inside', ev('python -c "print(' + BS + '"a' + BS + '")"'), 0);

// ---------- B. the claim guard, file mode
console.log('B. check-claim-before-evidence, files');
const B = newTmp();
const guardFile = (name, content, want) => { const f = join(B, name); writeFileSync(f, content); check(name, spawnSync(process.execPath, [GUARD, f], { cwd: ROOT, encoding: 'utf8' }).status, want); };
guardFile('future-local.md', `closed ${FUT}${NL}`, 1);
guardFile('future-offset.md', `closed ${FUT} ${offset}${NL}`, 1);
guardFile('future-z-fraction.md', `at ${FUT_Z_FRAC}${NL}`, 1);
guardFile('marker-no-report.md', `// [TESTED: 2026-09-18 · ran it]${NL}`, 1);  // claim-ok: a test fixture that is broken on purpose
guardFile('marker-missing-report.md', `// [TESTED: 2026-09-18 · see testcases/reports/2099-01-01_nope.md]${NL}`, 1);  // claim-ok: a test fixture that is broken on purpose
guardFile('marker-no-space.md', `// [TESTED:2026-09-18 · ran it]${NL}`, 1);  // claim-ok: a test fixture that is broken on purpose
guardFile('controls.md', `closed ${PAST}${NL}planned ${TOMORROW}${NL}prose: a [TESTED] marker${NL}call ${FUT} claim-ok: a planned call${NL}`, 0);
// 2026-10-06: the agent wrote «2026-10-06, между 17:26 и 17:31», «2026-10-06 ≈16:40», «между 16:33 и 16:40» at 17:28 / 16:36 — claim-ok: quoting the misses
// the guard knew only the glued form «YYYY-MM-DD HH:MM» and stayed green; these cases were red against that version
const [TODAY_D, FUT_HM, PAST_HM] = [FUT.slice(0, 10), FUT.slice(11, 16), PAST.slice(11, 16)];
guardFile('future-after-date-window.md', `said ${TODAY_D}, между ${PAST_HM} и ${FUT_HM}${NL}`, 1);
guardFile('future-after-date-approx.md', `opened ${TODAY_D} ≈${FUT_HM}${NL}`, 1);
guardFile('future-bare-approx.md', `opened ≈${FUT_HM}${NL}`, 1);
guardFile('future-bare-window.md', `said между ${PAST_HM} и ${FUT_HM}${NL}`, 1);
guardFile('controls-loose-times.md', `opened ≈${PAST_HM}${NL}said между ${PAST_HM} и ${PAST_HM}${NL}meeting at ${FUT_HM}${NL}${TOMORROW.slice(0, 10)} ≈${FUT_HM}${NL}`, 0);
// 2026-11-21 00:4x: «Recon DONE 2026-11-21 00:4x +03:00» was refused — the zone offset after an approximate time read as the clock time 03:00 ahead
// of the clock (00:45); the recon's lines were reworded «(UTC+3)» to pass. A sign-led HH:MM is a zone, never a time. The offset here is FUT_HM so the
// case is red at any hour against that version; a hyphen range glued to a digit stays a time (the last case must still be refused).
guardFile('control-zone-offset-after-approx-time.md', `done ${TODAY_D} ${PAST_HM.slice(0, 4)}x +${FUT_HM}${NL}done ${TODAY_D} ${PAST_HM.slice(0, 4)}x (UTC−${FUT_HM})${NL}`, 0);
guardFile('future-hyphen-range-after-date.md', `said ${TODAY_D}, ${PAST_HM}-${FUT_HM}${NL}`, 1);
// a paragraph about another day: its date stands on the line above, the bare «≈HH:MM» continues it (STATUS.md, 2026-10-05 ≈20:27)
guardFile('control-bare-time-other-day-above.md', `note 2000-01-01 morning,${NL}word · ≈${FUT_HM}${NL}`, 0);
guardFile('bare-time-today-above.md', `note ${TODAY_D} evening,${NL}word · ≈${FUT_HM}${NL}`, 1);
guardFile('marker-report-next-line.md', `// [TESTED: 2026-09-18 · see${NL}//  ${EXISTING_REPORT}]${NL}`, 0);  // claim-ok: a test fixture; its report path is a variable in this source
check('a directory as the argument', spawnSync(process.execPath, [GUARD, B], { encoding: 'utf8' }).status, 2);
check('a missing file', spawnSync(process.execPath, [GUARD, join(B, 'nope.md')], { encoding: 'utf8' }).status, 2);

// ---------- C. the claim guard, --staged, in throwaway repositories
console.log('C. check-claim-before-evidence, --staged');
function repo() {
  const d = newTmp();
  const git = (...a) => execFileSync('git', a, { cwd: d, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
  git('init', '-q'); git('config', 'user.email', 't@t'); git('config', 'user.name', 't'); git('config', 'core.autocrlf', 'false');
  writeFileSync(join(d, 'base.md'), 'base' + NL); git('add', 'base.md'); git('commit', '-q', '-m', 'base');
  return { d, git, write: (p, c) => { mkdirSync(join(d, p, '..'), { recursive: true }); writeFileSync(join(d, p), c); } };
}
const staged = (r) => spawnSync(process.execPath, [GUARD, '--staged'], { cwd: r.d, encoding: 'utf8' }).status;
{ const r = repo(); r.write('a.md', `x${NL}++ note${NL}closed ${FUT}${NL}`); r.git('add', 'a.md'); check('a content line "++ " before a future stamp (judge)', staged(r), 1); }
{ const r = repo(); r.write('заметка.md', `closed ${FUT}${NL}`); r.git('add', '.'); check('a non-ASCII file name (judge)', staged(r), 1); }
{ const r = repo(); r.write('testcases/reports/r.md', 'report' + NL); r.write('t.md', `// [TESTED: 2026-09-18 · testcases/reports/r.md]${NL}`); r.git('add', 't.md');  // claim-ok: a test fixture that is broken on purpose
  check('report on disk but not in the commit (judge)', staged(r), 1);
  r.git('add', 'testcases/reports/r.md'); check('control: report staged with the marker', staged(r), 0); }
{ const r = repo(); r.write('.kaif/x.md', `closed ${FUT}${NL}`); r.git('add', '.'); check('control: framework path excluded', staged(r), 0); }
{ const r = repo(); r.write('b.md', `closed ${PAST}${NL}`); r.git('add', 'b.md'); check('control: past stamp', staged(r), 0); }

// ---------- D. the whole pre-commit hook: a rename that carries a future stamp
console.log('D. tools/hooks/pre-commit');
try {
  const r = repo();
  mkdirSync(join(r.d, 'tools', 'hooks'), { recursive: true });
  // Всё, что зовёт хук коммита: check-perf-world.mjs добавлен в хук позже и в песочнице не находился — контрольный коммит падал
  // «Cannot find module» (2026-10-13 00:02, 137 из 138).
  for (const f of ['tools/hooks/pre-commit', 'tools/scrub-identity.mjs', 'tools/check-claim-before-evidence.mjs', 'tools/check-perf-world.mjs', 'tools/hooks/guide-no-raw-voice.mjs']) copyFileSync(join(ROOT, f), join(r.d, f));
  r.git('config', 'core.hooksPath', 'tools/hooks');
  // A file big enough that git sees `git mv` + a one-line edit as a RENAME (R0xx), not as delete + add: a tiny file
  // falls under the 50 % similarity and the old ACM filter would have caught it as an add — the test proved nothing.
  const body = Array.from({ length: 60 }, (_, i) => `line ${i + 1} of a document that is only renamed`).join(NL) + NL;
  // Fixture setup bypasses the hook on purpose: the copied guard carries its own [TESTED] marker whose report is not
  // in this throwaway repo, and the gate would (rightly) refuse the setup commit itself.
  r.write('a.md', body); r.git('add', '.'); r.git('commit', '-q', '--no-verify', '-m', 'tools and a.md');
  const head0 = r.git('rev-parse', 'HEAD').trim();
  r.git('mv', 'a.md', 'b.md'); r.write('b.md', `${body}closed ${FUT}${NL}`); r.git('add', 'b.md');
  check('git sees the change as a rename', r.git('diff', '--cached', '--name-status').trim().charAt(0), 'R');
  const c = spawnSync('git', ['commit', '-q', '-m', 'rename with a future stamp'], { cwd: r.d, encoding: 'utf8' });
  check('rename + future stamp: commit refused (judge)', c.status === 0 ? 0 : 1, 1);
  check('rename + future stamp: HEAD did not move', r.git('rev-parse', 'HEAD').trim() === head0 ? 'same' : 'moved', 'same');
  r.write('b.md', `${body}closed ${PAST}${NL}`); r.git('add', 'b.md');
  const ok = spawnSync('git', ['commit', '-q', '-m', 'rename with a past stamp'], { cwd: r.d, encoding: 'utf8' });
  if (ok.status !== 0) console.log(`   hook said: ${(ok.stderr || '') + (ok.stdout || '')}`.trim());   // почему отказал — без этого FAIL немой
  check('control: the same rename with a past stamp commits', ok.status, 0);
} catch (e) {
  // A crash is a failed case, never a silent absence of cases (the first old-version run crashed here and printed
  // no summary line at all).
  check('part D ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- E. the style-gate hook: translation is written only after the methodology was read (owner 2026-10-06)
console.log('E. style-gate');
try {
  const E = newTmp();
  const STYLE = join(E, 'SvarogsDream', 'translation', 'STYLE.md'), STAMP = join(E, 'style.stamp');
  mkdirSync(join(E, 'SvarogsDream', 'translation'), { recursive: true });
  writeFileSync(STYLE, Array.from({ length: 30 }, (_, i) => 'rule ' + i).join(NL) + NL);   // 30 lines: an excerpt (limit 20) is shorter than the file
  const SG = resolve(ROOT, 'tools/hooks/style-gate.mjs');
  const run = (mode, ev, max) => spawnSync(process.execPath, [SG, mode, '--style', STYLE, '--stamp', STAMP, ...(max ? ['--max', max] : [])],
    { input: JSON.stringify(ev), encoding: 'utf8' }).status;
  const tr = 'D:/work/ai_sandbox/SvarogsDream/translation/items_ru.tsv';
  const write = (p) => ({ tool_name: 'Write', tool_input: { file_path: p } });
  const bash = (c) => ({ tool_name: 'Bash', tool_input: { command: c } });
  check('no stamp: Write items_ru.tsv refused', run('--gate', write(tr)), 2);
  check('no stamp: Edit zz_krinik.txt (backslash path) refused', run('--gate', { tool_name: 'Edit', tool_input: { file_path: 'D:' + BS + 'work' + BS + 'SvarogsDream' + BS + '_config' + BS + 'xunity' + BS + 'zz_krinik.txt' } }), 2);
  check('no stamp: phrases_add.py batch refused', run('--gate', bash('$PY tools/phrases_add.py "D:/Games/x" b.txt')), 2);
  check('no stamp: items_xunity.py --add refused', run('--gate', bash('$PY tools/items_xunity.py "D:/Games/x" --add b.tsv')), 2);
  check('control: items_xunity.py without --add (regeneration) passes', run('--gate', bash('$PY tools/items_xunity.py "D:/Games/x"')), 0);
  check('no stamp: Write notes_ru.tsv refused', run('--gate', write('D:/work/ai_sandbox/SvarogsDream/translation/notes_ru.tsv')), 2);
  check('no stamp: notes_xunity.py --add refused', run('--gate', bash('$PY tools/notes_xunity.py "D:/Games/x" --add b.tsv')), 2);
  check('control: notes_xunity.py without --add (regeneration) passes', run('--gate', bash('$PY tools/notes_xunity.py "D:/Games/x"')), 0);
  // 2026-10-07: dash_src.py apply пишет источники перевода — хук его не знал, партии записок шли при прочтении методички 60+ мин назад.
  check('no stamp: dash_src.py apply refused', run('--gate', bash('$PY -I tools/dash_src.py apply translation/notes_ru.tsv b.txt')), 2);
  check('control: dash_src.py list (read only) passes', run('--gate', bash('$PY -I tools/dash_src.py list translation/notes_ru.tsv')), 0);
  check('no stamp: dialogue_xunity.py --add refused', run('--gate', bash('$PY tools/dialogue_xunity.py "D:/Games/x" --add b.tsv')), 2);
  check('no stamp: dialogue_xunity.py --adopt refused', run('--gate', bash('$PY tools/dialogue_xunity.py "D:/Games/x" --adopt')), 2);
  check('control: dialogue_xunity.py without flags (regeneration) passes', run('--gate', bash('$PY tools/dialogue_xunity.py "D:/Games/x"')), 0);
  // 2026-10-07: события мира — свой инструмент партий (KUMM plans/14, фаза 6); без строки в TOOLS партия шла бы мимо методички.
  check('no stamp: worldevents_xunity.py --add refused', run('--gate', bash('$PY -I tools/worldevents_xunity.py "D:/Games/x" --add b.tsv')), 2);
  check('control: worldevents_xunity.py without --add (regeneration) passes', run('--gate', bash('$PY -I tools/worldevents_xunity.py "D:/Games/x"')), 0);
  check('control: a foreign file passes', run('--gate', write('D:/work/ai_sandbox/KUMM/STATUS.md')), 0);
  check('control: editing STYLE.md itself passes', run('--gate', write(STYLE)), 0);
  check('control: Read of another file leaves no stamp', (run('--mark', { tool_name: 'Read', tool_input: { file_path: tr } }), statSync(STAMP, { throwIfNoEntry: false }) ? 'stamp' : 'none'), 'none');
  run('--mark', { tool_name: 'Read', tool_input: { file_path: STYLE, offset: 1, limit: 20 } });
  check('Read of a STYLE.md excerpt (limit shorter than the file) leaves no stamp', statSync(STAMP, { throwIfNoEntry: false }) ? 'stamp' : 'none', 'none');
  run('--mark', { tool_name: 'Read', tool_input: { file_path: STYLE, offset: 5 } });
  check('Read of STYLE.md from the middle (offset) leaves no stamp', statSync(STAMP, { throwIfNoEntry: false }) ? 'stamp' : 'none', 'none');
  run('--mark', { tool_name: 'Read', tool_input: { file_path: STYLE.split('/').join(BS) } });
  check('Read of STYLE.md sets the stamp', statSync(STAMP, { throwIfNoEntry: false }) ? 'stamp' : 'none', 'stamp');
  check('fresh stamp: Write items_ru.tsv passes', run('--gate', write(tr)), 0);
  check('stamp older than --max refused', run('--gate', write(tr), '-1'), 2);
  const later = new Date(Date.now() + 5000); utimesSync(STYLE, later, later);
  check('STYLE.md changed after reading: refused', run('--gate', write(tr)), 2);

  // E2. Тот же хук — руководство интерфейса (--paths): код мода интерфейса правится по прочитанной философии прекрасного (≈22:35).
  const RB = join(E, 'UI_RULEBOOK.md'), RS = join(E, 'ui.stamp');
  writeFileSync(RB, 'philosophy' + NL);
  const PATHS_UI = 'svarogsdream/src/krinik(uirework|modmenu)/[^/]*' + BS + '.cs$';
  const ui = (mode, ev) => spawnSync(process.execPath, [SG, mode, '--style', RB, '--stamp', RS, '--paths', PATHS_UI, '--label', 'ui-gate'],
    { input: JSON.stringify(ev), encoding: 'utf8' });
  const cs = 'D:/work/ai_sandbox/SvarogsDream/src/KrinikUIRework/DevotionCards.cs';
  const r1 = ui('--gate', write(cs));
  check('ui: no reading: Edit of a UI mod file refused', r1.status, 2);
  check('ui: the refusal names its label', /^ui-gate:/.test(r1.stderr) ? 'ui-gate' : r1.stderr.slice(0, 20), 'ui-gate');
  check('ui: no reading: Write in KrinikModMenu refused', ui('--gate', write('D:/work/ai_sandbox/SvarogsDream/src/KrinikModMenu/Plugin.cs')).status, 2);
  check('ui control: a translation file is not this gate', ui('--gate', write(tr)).status, 0);
  check('ui control: a translation batch command is not this gate', ui('--gate', bash('$PY tools/phrases_add.py x b.txt')).status, 0);
  check('ui control: another mod passes', ui('--gate', write('D:/work/ai_sandbox/SvarogsDream/src/KrinikCameraRework/Plugin.cs')).status, 0);
  ui('--mark', { tool_name: 'Read', tool_input: { file_path: RB } });
  check('ui: after reading the rulebook the Edit passes', ui('--gate', write(cs)).status, 0);

  // E4. Тот же хук — разведка «моды — продолжение игры» (arch-gate, 2026-10-14): код ЛЮБОГО мода Сварога правится по прочитанной разведке.
  const AD = join(E, 'ARCH.md'), AS = join(E, 'arch.stamp');
  writeFileSync(AD, 'native extension' + NL);
  const PATHS_ARCH = 'svarogsdream/src/[^/]+/[^/]*' + BS + '.cs$';
  const arch = (mode, ev) => spawnSync(process.execPath, [SG, mode, '--style', AD, '--stamp', AS, '--paths', PATHS_ARCH, '--label', 'arch-gate'],
    { input: JSON.stringify(ev), encoding: 'utf8' });
  const jump = 'D:/work/ai_sandbox/SvarogsDream/src/KrinikFixes/Jump.cs';
  const a1 = arch('--gate', write(jump));
  check('arch: no reading: Edit of mod code refused', a1.status, 2);
  check('arch: the refusal names its label', /^arch-gate:/.test(a1.stderr) ? 'arch-gate' : a1.stderr.slice(0, 20), 'arch-gate');
  check('arch: no reading: camera mod refused too', arch('--gate', write('D:/work/ai_sandbox/SvarogsDream/src/KrinikCameraRework/Plugin.cs')).status, 2);
  check('arch control: a KUMM document is not this gate', arch('--gate', write('D:/work/ai_sandbox/KUMM/STATUS.md')).status, 0);
  arch('--mark', { tool_name: 'Read', tool_input: { file_path: AD } });
  check('arch: after reading the research the Edit passes', arch('--gate', write(jump)).status, 0);

  // E3. Тот же хук — методичка русского языка (--cyrillic, --remind): любой текст по-русски пишется по прочитанной методичке
  // (`[OWNER]` «и хук на то, чтобы читать эту методичку каждый раз, когда что-то пишешь по-русски» · 2026-10-13).
  const RU = join(E, 'RUSSIAN_RULES.md'), RUS = join(E, 'ru.stamp');
  writeFileSync(RU, 'rules' + NL);
  const ru = (mode, ev) => spawnSync(process.execPath, [SG, mode, '--cyrillic', '--style', RU, '--stamp', RUS, '--label', 'russian-gate'],
    { input: JSON.stringify(ev), encoding: 'utf8' });
  const CYR_TEXT = '\u041f\u0440\u0438\u0432\u0435\u0442';   // «Привет» — escapes keep this file's argv-free text ASCII
  check('ru: no reading: Write with Cyrillic content refused', ru('--gate', { tool_name: 'Write', tool_input: { file_path: 'D:/a/b.md', content: CYR_TEXT } }).status, 2);
  check('ru: no reading: Edit with Cyrillic new_string refused', ru('--gate', { tool_name: 'Edit', tool_input: { file_path: 'D:/a/b.cs', new_string: '// ' + CYR_TEXT } }).status, 2);
  check('ru: no reading: Bash with Cyrillic refused', ru('--gate', bash('echo ' + CYR_TEXT)).status, 2);
  check('ru control: Latin-only Write passes', ru('--gate', { tool_name: 'Write', tool_input: { file_path: 'D:/a/b.md', content: 'hello' } }).status, 0);
  check('ru control: editing the rules file itself passes', ru('--gate', { tool_name: 'Write', tool_input: { file_path: RU, content: CYR_TEXT } }).status, 0);
  check('ru: stale --remind prints the order', /^russian-gate:/.test(ru('--remind', { prompt: 'x' }).stdout) ? 'printed' : 'silent', 'printed');
  ru('--mark', { tool_name: 'Read', tool_input: { file_path: RU } });
  check('ru: after reading the Cyrillic Write passes', ru('--gate', { tool_name: 'Write', tool_input: { file_path: 'D:/a/b.md', content: CYR_TEXT } }).status, 0);
  check('ru: fresh --remind is silent', ru('--remind', { prompt: 'x' }).stdout, '');
} catch (e) {
  check('part E ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- F. the testcase-gate hook: a run in the game only after test cases are written (owner 2026-10-06 ≈21:25)
console.log('F. testcase-gate');
try {
  const F = newTmp();
  const TG = resolve(ROOT, 'tools/hooks/testcase-gate.mjs');
  // v2 (2026-10-06 ≈21:50, «ужесточай хук»): ждущий случай обязателен; между прогонами таблица случаев обязана измениться.
  const STAMP = join(F, 'stamp.json');
  const run = (cmd) => spawnSync(process.execPath, [TG, '--gate', '--dir', F, '--stamp', STAMP],
    { input: JSON.stringify({ tool_name: 'Bash', tool_input: { command: cmd } }), encoding: 'utf8' }).status;
  const DEPLOY = 'bash tools/deploy-hot.sh KrinikUIRework';
  const HEAD = '# Test cases' + NL + '| # | Case | Technique | Status |' + NL;
  const tc = (rows) => writeFileSync(join(F, 'TC_x.md'), HEAD + rows.join(NL) + NL);
  check('no TC document: deploy-hot.sh refused', run(DEPLOY), 2);
  check('no TC document: run-game.sh refused', run('timeout 300 bash tools/run-game.sh'), 2);
  check('control: a pult shot without a TC document passes', run('bash tools/h.sh "shot x"'), 0);
  check('control: a foreign command passes', run('git status'), 0);
  // v2.2 (2026-10-07 09:3x): чтение скрипта — не прогон. `sed -n 1,40p tools/run-game.sh` в 09:34 был засчитан прогоном, и настоящий
  // запуск после него отбит («таблица не изменилась»); то же 2026-10-06 23:16 (строка GAP v2). Запуск — имя скрипта в позиции команды.
  check('reading the script is not a run: sed passes', run('cd /d/x && sed -n 1,40p tools/run-game.sh; echo ----; sed -n 1,30p tools/h.sh'), 0);
  check('reading the script is not a run: grep/cat pass', run('grep -n alive tools/deploy-hot.sh && cat tools/run-game.sh'), 0);
  // v2.4 (2026-10-10 15:4x): «…check.sh tools/run-game.sh» в `git add` было прочитано как «sh tools/run-game.sh» — хвост имени файла
  // .sh шёл за команду sh; коммит отбит дважды за полчаса. Команда bash/sh/time/exec — отдельное слово, не хвост имени.
  check('a file name ending in .sh before the script is not a run: git add passes', run('git add tools/ray-reach-check.sh tools/run-game.sh && git status'), 0);
  check('a run without bash: ./tools/run-game.sh refused', run('./tools/run-game.sh'), 2);
  check('a run after cd and time: refused', run('cd /d/x && time bash tools/run-game.sh 2>&1 | tail -5'), 2);
  writeFileSync(join(F, 'TC_x.md'), '# Test cases' + NL + 'no table yet' + NL);
  check('TC document without a case table: refused', run(DEPLOY), 2);
  tc(['| C1 | open → seen | state | pass — shot a |']);
  check('all cases already passed (nothing written for this change): refused', run(DEPLOY), 2);
  tc(['| C1 | open → seen | state | pass — shot a |', '| C2 | hover → gold | state | [NOT-TESTED] |']);
  check('a case waiting for its run: deploy-hot.sh passes', run(DEPLOY), 0);
  check('second run with the case table unchanged: refused', run(DEPLOY), 2);
  const later = new Date(Date.now() + 5000); utimesSync(join(F, 'TC_x.md'), later, later);
  check('file touched, rows unchanged: refused', run(DEPLOY), 2);
  tc(['| C1 | open → seen | state | pass — shot a |', '| C2 | hover → gold | state | fail — still grey, shot b |']);
  check('result recorded (fail waits for the rerun): passes', run(DEPLOY), 0);
  tc(['| C1 | open → seen | state | pass — shot a |', '| C2 | hover → gold | state | pass — shot c |', '| C3 | close → gone | state | [NOT-TESTED] |']);
  check('result recorded and a new case added: passes', run(DEPLOY), 0);
  // Контрольный случай — тоже строка таблицы: записанный итог K1 открывает следующий прогон (22:08 v2 его не видел).
  tc(['| C1 | open → seen | state | pass — shot a |', '| C2 | hover → gold | state | pass — shot c |', '| C3 | close → gone | state | fail — shot d |', '| K1 | flag off → absent | control | [NOT-TESTED] |']);
  check('a control case written: passes', run(DEPLOY), 0);
  tc(['| C1 | open → seen | state | pass — shot a |', '| C2 | hover → gold | state | pass — shot c |', '| C3 | close → gone | state | fail — shot d |', '| K1 | flag off → absent | control | pass — shot e |']);
  check('only the control result recorded: passes', run(DEPLOY), 0);
  // v2.3 (2026-10-08, EXP-0182): маршруты Medieval Dynasty — тоже прогон, из Bash и из PowerShell; чтение скрипта — нет.
  const F2 = newTmp(), STAMP2 = join(F2, 'stamp.json');
  const run2 = (tool, cmd) => spawnSync(process.execPath, [TG, '--gate', '--dir', F2, '--stamp', STAMP2],
    { input: JSON.stringify({ tool_name: tool, tool_input: { command: cmd } }), encoding: 'utf8' }).status;
  const PILOT = 'powershell -NoProfile -ExecutionPolicy Bypass -File D:/work/ai_sandbox/MedievalDynasty/tools/route-pilot-load.ps1 -Save Autosave2_Ox';
  check('MD route from Bash, no TC document: refused', run2('Bash', PILOT), 2);
  check('MD coordinate route from PowerShell, no TC document: refused', run2('PowerShell', "& 'D:/x/tools/route-restart-load.ps1' -NoRestart"), 2);
  check('MD route under its future name: refused', run2('Bash', 'cd /d/x && powershell -File tools/route-vanilla-load.ps1'), 2);
  check('reading an MD route is not a run: passes', run2('Bash', 'sed -n 1,40p tools/route-pilot-load.ps1; head tools/route-restart-load.ps1'), 0);
  check('route-close.ps1 is not a run: passes', run2('PowerShell', 'powershell -File tools/route-close.ps1'), 0);
  // v2.3.1 (судья 2026-10-08): формы запуска, которые v2.3 пропускал.
  check('lowercase -file: refused', run2('Bash', 'powershell -noprofile -file D:/x/tools/route-pilot-load.ps1'), 2);
  check('pwsh -f: refused', run2('Bash', 'pwsh -f D:/x/tools/route-pilot-load.ps1'), 2);
  check('quoted path with spaces: refused', run2('PowerShell', 'powershell -File "D:/Games/Medieval Dynasty Mods/x/route-pilot-load.ps1"'), 2);
  check('-ArgumentList form: refused', run2('PowerShell', "Start-Process powershell -ArgumentList '-File','D:/x/tools/route-pilot-load.ps1'"), 2);
  check('cat of a route is still not a run: passes', run2('Bash', 'cat tools/route-pilot-load.ps1 | head -5'), 0);
  writeFileSync(join(F2, 'TC_md.md'), HEAD + '| C1 | capture 60 s | state | [NOT-TESTED] |' + NL);
  check('MD route with a waiting case: passes', run2('PowerShell', PILOT), 0);
  check('MD route again, table unchanged: refused', run2('Bash', PILOT), 2);
} catch (e) {
  check('part F ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- G. the stamp-gate hook: a today-dated stamp ahead of the clock is refused BEFORE it lands in a file
// (2026-10-07: «Created: 2026-10-07 09:45» при часах 09:34 и «09:51» при 09:49 — оба поймал сам агент после записи; страж коммита
// видит только KUMM, а код и случаи SvarogsDream — нет; EXP-0137 → EXP-0160 → сегодня дважды: урок без механизма не держит)
console.log('G. stamp-gate');
try {
  const SG = resolve(ROOT, 'tools/hooks/stamp-gate.mjs');
  const sg = (tool, input) => spawnSync(process.execPath, [SG], { input: JSON.stringify({ tool_name: tool, tool_input: input }), encoding: 'utf8' }).status;
  check('Write with a future stamp: refused', sg('Write', { file_path: 'x.md', content: '**Created:** ' + FUT + ' ' + offset }), 2);
  check('Edit with a future «≈» stamp: refused', sg('Edit', { file_path: 'x.cs', old_string: 'a', new_string: '// v2.2 — ' + FUT.slice(0, 10) + ' ≈' + FUT.slice(11) + ' ' + offset }), 2);
  check('Write with a past stamp: passes', sg('Write', { file_path: 'x.md', content: 'pass · ' + PAST }), 0);
  check('Write with a stamp tomorrow (a plan): passes', sg('Write', { file_path: 'x.md', content: 'plan ' + TOMORROW }), 0);
  check('future stamp with claim-ok on the line: passes', sg('Write', { file_path: 'x.md', content: 'meeting ' + FUT + ' claim-ok: назначенная встреча' }), 0);
  // Голое время в сегодняшнем документе испытаний (2026-10-10: «pass 10:08» при 10:07, «10:38–10:58» при 10:53). claim-ok: цитата ошибочных штампов, не штамп
  const tcToday = 'D:/w/KUMM/testcases/TC_x_' + FUT.slice(0, 10) + '.md';
  check('today test doc: verdict time ahead of the clock: refused', sg('Edit', { file_path: tcToday, old_string: 'a', new_string: '| C1 | шаг | ждём | кадр | pass ' + FUT.slice(11, 16) + ': ролик готов |' }), 2);
  check('today test doc: range ending ahead of the clock: refused', sg('Write', { file_path: tcToday, content: '- 00:00–' + FUT.slice(11, 16) + ' — монтаж' }), 2);
  check('today test doc: verdict time in the past: passes', sg('Edit', { file_path: tcToday, old_string: 'a', new_string: '| C1 | шаг | ждём | кадр | pass ' + PAST.slice(11, 16) + ': готово |' }), 0);
  check('today test doc: game clock with an arrow: passes', sg('Write', { file_path: tcToday, content: 'время мира 03:20 → 23:59, час стоял 23:59' }), 0);
  check('control: same verdict outside testcases/: passes', sg('Edit', { file_path: 'D:/w/KUMM/STATUS.md', old_string: 'a', new_string: 'pass ' + FUT.slice(11, 16) }), 0);
  // v2 (2026-10-10 15:4x): запись через Bash (`sed -i`, `printf >>`, heredoc) хук не видел — штамп наперёд ушёл в шапку сторожа
  // SvarogsDream (`sed -i 's|… 15:42 …|'` при часах 15:40). Прежний случай «Bash — не этот хук» закреплял ровно эту дыру.
  check('Bash command writing a future stamp: refused', sg('Bash', { command: "sed -i 's|^# PROVED: .*|# PROVED: " + FUT + "|' x.sh" }), 2);
  check('PowerShell command writing a future stamp: refused', sg('PowerShell', { command: "Add-Content x.md '" + FUT + "'" }), 2);
  check('control: Bash without a stamp passes', sg('Bash', { command: 'git status && date' }), 0);
  check('control: Bash with a past stamp passes', sg('Bash', { command: 'echo ' + PAST }), 0);
  check('control: garbage on stdin (fail-open)', spawnSync(process.execPath, [SG], { input: '{not json', encoding: 'utf8' }).status, 0);
  // v3 (2026-11-14): штамп в ИМЕНИ файла — голосовые файлы `voice/<ГГГГ-ММ-ДД_ЧЧ-ММ-СС>_<смысл>.txt` двух чатов подряд названы по ощущению
  // времени, до 77 минут впереди часов («13-00-00» записан в 11:43); содержимое без штампа, хук смотрел только текст
  const nameStamp = (s) => s.slice(0, 10) + '_' + s.slice(11, 13) + '-' + s.slice(14, 16) + '-00';
  check('Write to a file named with a future stamp: refused', sg('Write', { file_path: 'D:/w/KUMM/voice/' + nameStamp(FUT) + '_x.txt', content: 'фраза' }), 2);
  check('Write to a file named with a past stamp: passes', sg('Write', { file_path: 'D:/w/KUMM/voice/' + nameStamp(PAST) + '_x.txt', content: 'фраза' }), 0);
  check('control: a file named with a future stamp of TOMORROW (a plan): passes', sg('Write', { file_path: 'D:/w/KUMM/voice/' + TOMORROW.slice(0, 10) + '_23-59-00_x.txt', content: 'фраза' }), 0);
  check('Write to a Windows path (backslashes) named with a future stamp: refused', sg('Write', { file_path: 'D:\\w\\KUMM\\voice\\' + nameStamp(FUT) + '_x.txt', content: 'фраза' }), 2);
  check('control: Edit of an already named file with a future stamp passes (the name is fixed by a rename)', sg('Edit', { file_path: 'D:/w/KUMM/voice/' + nameStamp(FUT) + '_x.txt', old_string: 'a', new_string: 'b' }), 0);
  check('control: a name with impossible minutes is not a stamp', sg('Write', { file_path: 'D:/w/KUMM/voice/' + FUT.slice(0, 10) + '_23-99-00_x.txt', content: 'фраза' }), 0);
} catch (e) {
  check('part G ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- H. the no-permission-question hook (Stop): the turn does not end with «shall I do my own next step?»
// (2026-10-08: «Запустить эту проверку сейчас?» — владелец: «продолжаешь задавать эти ненужные вопросы»; правило в памяти не держало)
console.log('H. no-permission-question');
try {
  const NPQ = resolve(ROOT, 'tools/hooks/no-permission-question.mjs');
  const dir = newTmp();
  const run = (text, extra = {}) => {
    const tp = join(dir, 't' + total + '.jsonl');
    const lines = [
      JSON.stringify({ type: 'user', message: { content: 'вопрос' } }),
      JSON.stringify({ type: 'assistant', message: { content: [{ type: 'text', text }] } }),
      JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', name: 'Bash' }] } }),
    ];
    writeFileSync(tp, lines.join(NL) + NL);
    const r = spawnSync(process.execPath, [NPQ], { input: JSON.stringify({ hook_event_name: 'Stop', transcript_path: tp, stop_hook_active: false, ...extra }), encoding: 'utf8' });
    return /"decision":"block"/.test(r.stdout || '') ? 'block' : 'pass';
  };
  check('«Запустить эту проверку сейчас?» (verbatim 2026-10-08): blocked', run('Проверка в три шага.' + NL + NL + 'Запустить эту проверку сейчас?'), 'block');
  check('bold «**Сделать это сейчас?**»: blocked', run('Итог.' + NL + '**Сделать это сейчас?**'), 'block');
  check('«Хотите, чтобы я перезапустил игру?»: blocked', run('Готово. Хотите, чтобы я перезапустил игру?'), 'block');
  check('«Shall I run it now?»: blocked', run('Done. Shall I run it now?'), 'block');
  check('«Продолжаю?»: blocked', run('Шаг 1 готов.' + NL + 'Продолжаю?'), 'block');
  check('report ending with a full stop: passes', run('Руль работает. Отчёт в testcases/reports/.'), 'pass');
  check('question in the middle, statement last: passes', run('Нужен ли свет? Нет.' + NL + 'Делаю шаг 2.'), 'pass');
  check('a question about the owner\'s taste with the marker: passes', run('Какой вариант вам ближе — А или Б? <!-- owner-decision -->'), 'pass');
  check('stop_hook_active (already continued): passes', run('Запустить эту проверку сейчас?', { stop_hook_active: true }), 'pass');
  check('last_assistant_message field is honoured', (() => {
    const r = spawnSync(process.execPath, [NPQ], { input: JSON.stringify({ hook_event_name: 'Stop', last_assistant_message: 'Запустить?', stop_hook_active: false }), encoding: 'utf8' });
    return /"decision":"block"/.test(r.stdout || '') ? 'block' : 'pass';
  })(), 'block');
  check('control: garbage on stdin (fail-open)', spawnSync(process.execPath, [NPQ], { input: '{not json', encoding: 'utf8' }).status, 0);
} catch (e) {
  check('part H ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- I. the test-after-code hook (PostToolUse + Stop): written code is a debt until a run of its kind
// (2026-10-25: перенесён из Unliminium словом владельца «возьми оттуда хук в KUMM про цикл код - тесты - правки»)
console.log('I. test-after-code');
try {
  const TAC = resolve(ROOT, 'tools/hooks/test-after-code.mjs');
  const st = spawnSync(process.execPath, [TAC, '--selftest'], { encoding: 'utf8' });
  check('its own selftest (14 steps) is green', st.status === 0 && /selftest OK/.test(st.stdout || '') ? 'green' : 'red: ' + (st.stdout || '').slice(0, 120), 'green');
  check('control: garbage on stdin (fail-open)', spawnSync(process.execPath, [TAC], { input: '{not json', encoding: 'utf8' }).status, 0);
  // 2026-12-22: several sessions in one folder, each answers for its own code. TEST_HOOK=<old copy> is the red proof of these cases
  const several = spawnSync(process.execPath, [resolve(ROOT, 'tools/guard-sessions-cases.mjs'), process.env.TEST_HOOK || TAC], { encoding: 'utf8' }).stdout || '';
  const lines = several.split(/\r?\n/).filter((l) => /^(green|RED) /.test(l));
  for (const l of lines) check('sessions: ' + l.replace(/^(green|RED)\s+/, '').split(' | ')[0], /^green/.test(l) ? 'green' : l.split(' | ')[1], 'green');
  check('sessions: all ten cases ran', lines.length, 10);
} catch (e) {
  check('part I ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- J. the farewell-capture hook (Stop): the closing turn's last message replaces FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md
// (2026-10-30: владелец каждый раз копировал прощание руками в новый чат — «а так оно будет автоматически в файл собираться»)
console.log('J. farewell-capture');
try {
  // FAREWELL_HOOK=<old copy> runs part J against another version of the hook — the red proof of a new case (bug 200)
  const FC = process.env.FAREWELL_HOOK || resolve(ROOT, 'tools/hooks/farewell-capture.mjs');
  const dir = newTmp();
  const out = join(dir, 'FAREWELL.md');
  const U = (content, extra = {}) => JSON.stringify({ type: 'user', message: { content }, ...extra });
  const A = (...content) => JSON.stringify({ type: 'assistant', message: { content } });
  let skillN = 0;
  const skill = (name, id) => ({ type: 'tool_use', id: id || 'tu-' + (++skillN), name: 'Skill', input: { skill: name } });
  const result = U([{ type: 'tool_result', content: 'ok' }]);
  // lastOut — what the hook printed on the last stop (bug 200: the block of a closing turn); name — one transcript for several stops of one chat
  let lastOut = '';
  const run = (lines, extra = {}, name = '') => {
    const tp = join(dir, (name || 't' + total) + '.jsonl');
    writeFileSync(tp, lines.join(NL) + NL);
    lastOut = spawnSync(process.execPath, [FC, '--out', out], { input: JSON.stringify({ hook_event_name: 'Stop', transcript_path: tp, ...extra }), encoding: 'utf8' }).stdout || '';
    try { return readFileSync(out, 'utf8'); } catch { return '(none)'; }
  };
  // bug 200: the first unmarked stop of a closure writes the file as before AND is refused once; the next stop is the agent's answer — the
  // refusal's feedback record (isMeta, as Claude Code writes it, transcript 0bf6d7be) and a NEW unmarked line — and must neither be refused
  // nor overwrite the file. The legacy cases below walk both stops: «NO-BLOCK:» / «BLOCKED-AGAIN:» in front of the file name the failure.
  const blocked = () => /"decision":"block"/.test(lastOut);
  const FEEDBACK = U('Stop hook feedback:' + NL + 'farewell-capture (bug 200): …', { isMeta: true });
  const run2 = (lines, extra = {}) => {
    const name = 'two' + total;
    run(lines, extra, name);
    const first = blocked();
    const file = run([...lines, FEEDBACK, A({ type: 'text', text: 'Новых знаний нет.' })], { ...extra, last_assistant_message: 'Новых знаний нет.' }, name);
    return (first ? '' : 'NO-BLOCK:') + (blocked() ? 'BLOCKED-AGAIN:' : '') + file;
  };
  writeFileSync(out, 'OLD' + NL);
  check('a turn without closure leaves the file alone', run([U('сделай X'), A({ type: 'text', text: 'Сделал X.' })]), 'OLD' + NL);
  check('/end-chat-soft by the Skill tool: the last text replaces the file whole', run2([
    U('закрывай чат'), A({ type: 'text', text: 'Закрываю.' }, skill('end-chat-soft')), result, A({ type: 'text', text: 'Чат закрыт. Итог: …' }),
  ]), 'Чат закрыт. Итог: …' + NL);
  check('/end-chat-force typed by the owner as a command', run2([
    U('<command-name>/end-chat-force</command-name>'), A({ type: 'text', text: 'Срочно закрыто.' }),
  ]), 'Срочно закрыто.' + NL);
  check('text before the last tool call is not part of the farewell', run2([
    U('закрывай'), A(skill('end-chat-soft')), result, A({ type: 'text', text: 'черновик' }, { type: 'tool_use', name: 'Bash', input: {} }), result,
    A({ type: 'text', text: 'Первая часть.' }), A({ type: 'text', text: 'Вторая часть.' }),
  ]), 'Первая часть.' + NL + NL + 'Вторая часть.' + NL);
  check('last_assistant_message field wins over the transcript', run2([U('закрывай'), A(skill('end-chat-soft')), result, A({ type: 'text', text: 'из журнала' })],
    { last_assistant_message: 'из поля' }), 'из поля' + NL);
  check('«спасибо» after the farewell does not overwrite it', run([
    U('закрывай'), A(skill('end-chat-soft')), result, A({ type: 'text', text: 'Прощание.' }), U('спасибо'), A({ type: 'text', text: 'Пожалуйста.' }),
  ]), 'из поля' + NL);
  check('the skill body (isMeta) is not an owner prompt: closure still seen', run2([
    U('закрывай'), A(skill('end-chat-force')), result, U('Base directory for this skill: …', { isMeta: true }), A({ type: 'text', text: 'Закрыто по навыку.' }),
  ]), 'Закрыто по навыку.' + NL);
  // bug 200: the first unmarked stop still writes (even with stop_hook_active — an earlier hook blocked in that turn) and is refused once
  const closing = [U('закрывай'), A(skill('end-chat-soft', 'tu-same')), result, A({ type: 'text', text: 'Прощание целиком.' })];
  check('the FIRST stop after a closure writes the farewell even with stop_hook_active (an earlier hook blocked in that turn)', run(closing, { stop_hook_active: true }, 'same'), 'Прощание целиком.' + NL);
  check('bug 200: …and that unmarked stop is refused once', blocked(), true);
  check('a second stop of the same closure (the knowledge-hook answer after the refusal) keeps the farewell', run([...closing, FEEDBACK, A({ type: 'text', text: 'Новых знаний нет.' })],
    { stop_hook_active: true, last_assistant_message: 'Новых знаний нет.' }, 'same'), 'Прощание целиком.' + NL);
  check('bug 200: …and is not refused again (no loop)', blocked(), false);
  check('control: another skill (resume) is not a closure', run([U('resume'), A(skill('resume')), result, A({ type: 'text', text: 'Начинаю.' })]), 'Прощание целиком.' + NL);
  // 2026-11-14 22:4x (the judge): the context-budget gate refuses /end-chat-force below 92 % — a refused call must not count as a closure
  const refused = (id) => U([{ type: 'tool_result', tool_use_id: id, is_error: true, content: 'context-budget: окно 86.0 % — меньше 92 %: срочное закрытие рано.' }]);
  check('a refused /end-chat-force is not a closure: the farewell stays', run([
    U('работай'), A(skill('end-chat-force', 'tu-ref')), refused('tu-ref'), A({ type: 'text', text: 'Хук отклонил срочное закрытие.' }),
  ]), 'Прощание целиком.' + NL);
  check('a refused force, then an accepted soft closure: the farewell is written', run2([
    U('работай'), A(skill('end-chat-force', 'tu-ref2')), refused('tu-ref2'), A(skill('end-chat-soft', 'tu-ok2')),
    U([{ type: 'tool_result', tool_use_id: 'tu-ok2', content: 'Launching skill: end-chat-soft' }]), A({ type: 'text', text: 'Мягкое прощание.' }),
  ]), 'Мягкое прощание.' + NL);
  // judge round 3: two closure calls in one batch (one assistant record each, the results after) — the accepted one stands
  check('a parallel batch: soft accepted + force refused, results after both calls → the farewell is written', run2([
    U('работай'), A(skill('end-chat-soft', 'tu-p1')), A(skill('end-chat-force', 'tu-p2')),
    U([{ type: 'tool_result', tool_use_id: 'tu-p1', content: 'Launching skill: end-chat-soft' }]), refused('tu-p2'), A({ type: 'text', text: 'Прощание пачкой.' }),
  ]), 'Прощание пачкой.' + NL);
  // judge round 2: a refusal clears only its own call — an accepted soft closure followed by a refused force is still the closure
  check('an accepted soft closure, then a refused force: still a closure, the farewell is written', run2([
    U('работай'), A(skill('end-chat-soft', 'tu-ok3')), U([{ type: 'tool_result', tool_use_id: 'tu-ok3', content: 'Launching skill: end-chat-soft' }]),
    A(skill('end-chat-force', 'tu-ref3')), refused('tu-ref3'), A({ type: 'text', text: 'Прощание после отказа срочного.' }),
  ]), 'Прощание после отказа срочного.' + NL);
  // bug 103 (2026-11-17): the closure skills end the farewell with the hidden line «<!-- farewell -->», and the hook writes that message whatever came before
  // it in the turn. The record shapes are the real ones (transcripts b9342015, ea639d79, b50f4e05): a queued attachment for a notification, a hand-back or the
  // owner's words typed mid-turn (origin task-notification / peer / human), a «<task-notification>» user record after a turn that already ended.
  const MARK = NL + '<!-- farewell -->';
  const Q = (prompt, kind) => JSON.stringify({ type: 'attachment', attachment: { type: 'queued_command', prompt, origin: { kind } } });
  const NOTE = '<task-notification>' + NL + '<status>completed</status>' + NL + '</task-notification>';
  // the result carries the call's id, as every real tool_result does (closedEver matches the accepted call by it)
  const cl = (id) => [U('закрывай'), A(skill('end-chat-soft', id)), U([{ type: 'tool_result', tool_use_id: id, content: 'Launching skill: end-chat-soft' }])];
  // one transcript per chat ('m1'): the stops of one closure share it, as in a real chat (judge 2026-12-19, finding 3 — fresh names hid the state)
  run([...cl('tu-m1'), A({ type: 'text', text: 'Жду итог судьи.' })], {}, 'm1');
  check('bug 103: the marked farewell replaces the waiting line of the same closure', run([...cl('tu-m1'), A({ type: 'text', text: 'Жду итог судьи.' }), result,
    A({ type: 'text', text: 'Прощание M1.' + MARK })], { last_assistant_message: 'Прощание M1.' + MARK }, 'm1'), 'Прощание M1.' + NL);
  check('bug 103: a later, LONGER unmarked stop of that closure keeps the marked farewell', run([...cl('tu-m1'), A({ type: 'text', text: 'Прощание M1.' + MARK }),
    A({ type: 'text', text: 'Длинный ответ после прощания, он не прощание и не должен его затереть.' })],
    { last_assistant_message: 'Длинный ответ после прощания, он не прощание и не должен его затереть.' }, 'm1'), 'Прощание M1.' + NL);
  check('bug 103: …kept by the state of that closure, not by a refusal', blocked(), false);
  check('bug 103: the marked farewell after a «<task-notification>» user record (the turn split) is written', run([...cl('tu-m2'), A({ type: 'text', text: 'Жду.' }),
    U(NOTE), A({ type: 'text', text: 'Прощание M2.' + MARK })], { last_assistant_message: 'Прощание M2.' + MARK }), 'Прощание M2.' + NL);
  check('bug 103: the marked farewell after the owner\'s words typed mid-closure (queued, origin human) is written', run([...cl('tu-m3'), A({ type: 'text', text: 'Жду.' }),
    Q([{ type: 'text', text: 'я играл, прости' }], 'human'), A({ type: 'text', text: 'Прощание M3.' + MARK })], { last_assistant_message: 'Прощание M3.' + MARK }), 'Прощание M3.' + NL);
  check('bug 103: the marked farewell after a hand-back (queued, origin peer) is written', run([...cl('tu-m4'), A({ type: 'text', text: 'Жду.' }),
    Q('<agent-message from="j">report</agent-message>', 'peer'), A({ type: 'text', text: 'Прощание M4.' + MARK })], { last_assistant_message: 'Прощание M4.' + MARK }), 'Прощание M4.' + NL);
  // judge round 1 of the mark (2026-11-17): a fresh state, the mark only at the END, only in a chat with an accepted closure; each control starts from a known file
  writeFileSync(out + '.state', '{}');
  const STOPREC = JSON.stringify({ type: 'system', subtype: 'stop_hook_summary', hookCount: 7 });
  const m0 = [...cl('tu-m0'), A({ type: 'text', text: 'Прощание M0.' + MARK })];
  check('bug 103: a marked farewell as the FIRST stop of a closure is written (fresh state)', run(m0, { last_assistant_message: 'Прощание M0.' + MARK }, 'm0'), 'Прощание M0.' + NL);
  check('bug 103: …then the next stop (a hook answer) keeps it — the marked path wrote the closure into the state', run([...m0, STOPREC,
    A({ type: 'text', text: 'Новых знаний нет.' })], { last_assistant_message: 'Новых знаний нет.' }, 'm0'), 'Прощание M0.' + NL);
  check('bug 103: …and is not refused', blocked(), false);
  writeFileSync(out, 'KEEP' + NL);
  check('bug 103: control — the mark mid-line (quoted in a sentence) is not a farewell mark', run([U('что за метка?'), A({ type: 'text', text: 'Метка <!-- farewell --> ставится в конце.' })],
    { last_assistant_message: 'Метка <!-- farewell --> ставится в конце.' }), 'KEEP' + NL);
  check('bug 103: control — a message ending with the mark in a chat with NO closure leaves the file alone', run([U('покажи соглашение'),
    A({ type: 'text', text: 'Пример прощания:' + MARK })], { last_assistant_message: 'Пример прощания:' + MARK }), 'KEEP' + NL);
  check('bug 103: the mark after the last words on the same line is a mark (stripped)', run([...cl('tu-m5'), A({ type: 'text', text: 'Пока. <!-- farewell -->' })],
    { last_assistant_message: 'Пока. <!-- farewell -->' }), 'Пока.' + NL);
  check('bug 103: a code block that merely SHOWS the mark mid-message is not a mark', run([U('как пишут метку?'), A({ type: 'text', text: 'x' })],
    { last_assistant_message: 'Метку пишут так:' + NL + '```' + NL + '<!-- farewell -->' + NL + '```' + NL + 'и всё.' }), 'Пока.' + NL);
  // bug 200 (2026-12-19): the shape of transcript a80b4904 — the closure accepted, a background judge launched (Agent), folders cleaned, the turn stopped on a
  // waiting line. The old hook wrote that line into the file and printed nothing; now the stop is refused and the file keeps the previous farewell.
  const tool = (name, id) => ({ type: 'tool_use', id, name, input: { description: name } });
  const done = (id) => U([{ type: 'tool_result', tool_use_id: id, content: 'ok' }]);
  const wait = 'Отработанные копии сохранений удалены. Жду отчёта проверяющего, отправка коммитов будет после него.';
  const shape200 = [...cl('tu-200'), A(tool('Bash', 'b1')), done('b1'), A(tool('Agent', 'g1')), done('g1'), A(tool('Bash', 'b2')), done('b2'), A({ type: 'text', text: wait })];
  check('bug 200: a closing turn that stops on the waiting line after a background judge still writes it (as before)', run(shape200, { last_assistant_message: wait }, 's200'), wait + NL);
  check('bug 200: …and is refused: the Stop block', blocked(), true);
  check('bug 200: the refusal names the mark and forbids waiting', /farewell -->/.test(lastOut) && /do not end a closing turn on a waiting/.test(lastOut), true);
  check('bug 200: an unmarked answer to another hook after the refusal does not overwrite the file', run([...shape200, FEEDBACK, A({ type: 'text', text: 'Новых знаний нет.' })],
    { last_assistant_message: 'Новых знаний нет.' }, 's200'), wait + NL);
  check('bug 200: the marked farewell that follows the refusal is written', run([...shape200, FEEDBACK, A({ type: 'text', text: 'Прощание 200.' + MARK })],
    { last_assistant_message: 'Прощание 200.' + MARK }, 's200'), 'Прощание 200.' + NL);
  check('bug 200: …and is not refused', blocked(), false);
  // judge 2026-12-19, finding 4: a second closure later in the same chat is written and refused like the first, not silenced by the first farewell
  const second = [...shape200, FEEDBACK, A({ type: 'text', text: 'Прощание 200.' + MARK }), U('ещё одно, потом закрывай'), A(skill('end-chat-soft', 'tu-202')),
    U([{ type: 'tool_result', tool_use_id: 'tu-202', content: 'Launching skill: end-chat-soft' }]), A({ type: 'text', text: 'Жду судью.' })];
  check('bug 200: a second closure in the same chat that stops on a waiting line is written', run(second, { last_assistant_message: 'Жду судью.' }, 's200'), 'Жду судью.' + NL);
  check('bug 200: …and refused', blocked(), true);
  // finding 5: two chats closing at once each get exactly one refusal (the refusals are kept per transcript)
  const chatA = [...cl('tu-ca'), A({ type: 'text', text: 'Жду A.' })], chatB = [...cl('tu-cb'), A({ type: 'text', text: 'Жду B.' })];
  const both = [run(chatA, { last_assistant_message: 'Жду A.' }, 'ca') && blocked(), run(chatB, { last_assistant_message: 'Жду B.' }, 'cb') && blocked(),
    run([...chatA, FEEDBACK, A({ type: 'text', text: 'Ответ A.' })], { last_assistant_message: 'Ответ A.' }, 'ca') && blocked(),
    run([...chatB, FEEDBACK, A({ type: 'text', text: 'Ответ B.' })], { last_assistant_message: 'Ответ B.' }, 'cb') && blocked()];
  check('bug 200: two chats closing at once — refused once each (A, B), then neither again', both.join(' '), 'true true false false');
  check('bug 200: control — a turn without a closure is never refused', (run([U('дальше'), A({ type: 'text', text: 'Жду сборку.' })]), blocked()), false);
  check('bug 200: control — a marked farewell as the first stop of a closure is not refused', (run([...cl('tu-201'), A({ type: 'text', text: 'Пока 201.' + MARK })],
    { last_assistant_message: 'Пока 201.' + MARK }, 's201'), blocked()), false);
  check('control: garbage on stdin (fail-open)', spawnSync(process.execPath, [FC, '--out', out], { input: '{not json', encoding: 'utf8' }).status, 0);
} catch (e) {
  check('part J ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- K. the autonomy-guard hook (UserPromptSubmit + Stop): «работай автономно» holds through the cut and handover
// (2026-10-30: агент сам кончил ход при 68 % окна, не вошёл в /dayloop, и чат так и не закрылся — владелец: «Почему так не сработало?»)
console.log('K. autonomy-guard');
try {
  const AG = resolve(ROOT, 'tools/hooks/autonomy-guard.mjs');
  const dir = newTmp();
  const st = join(dir, 'autonomy.json');
  const tp = (pct, lines = []) => {
    const f = join(dir, 'k' + total + '.jsonl');
    const tok = Math.round(10000 * pct);   // CONTEXT_BUDGET_WINDOW 1 000 000 below
    writeFileSync(f, [JSON.stringify({ type: 'user', message: { content: 'дальше' } }), ...lines,
      JSON.stringify({ type: 'assistant', message: { content: [{ type: 'text', text: 'Отчёт.' }], usage: { input_tokens: 1, cache_read_input_tokens: tok, cache_creation_input_tokens: 0 } } })].join(NL) + NL);
    return f;
  };
  const env = { ...process.env, CONTEXT_BUDGET_WINDOW: '1000000' };
  const prompt = (p) => spawnSync(process.execPath, [AG, '--state', st], { input: JSON.stringify({ hook_event_name: 'UserPromptSubmit', prompt: p }), encoding: 'utf8', env });
  const stop = (pct, extra = {}, lines) => {
    const r = spawnSync(process.execPath, [AG, '--state', st], { input: JSON.stringify({ hook_event_name: 'Stop', transcript_path: tp(pct, lines), ...extra }), encoding: 'utf8', env });
    const m = /"reason":"([^"]{0,200})/.exec(r.stdout || '');
    // the class names the skill too (judge round 2): a soft-zone block that named /end-chat-force would loop the agent between the guard and the gate
    return m ? (m[1].includes('/end-chat-force') && !m[1].includes('/end-chat-soft') ? 'block-force'
      : m[1].includes('/end-chat-soft') && !m[1].includes('/end-chat-force') ? 'block-close'
      : /end-chat/.test(m[1]) ? 'block-mixed' : m[1].includes('до логического среза') ? 'block-cut' : 'block-work') : 'pass';
  };
  check('no marker: the stop passes', stop(50), 'pass');
  prompt('работай автономно');
  check('«работай автономно» → a stop at 68 % is blocked: work on', stop(68), 'block-work');
  // 2026-10-31 21:26 the owner: «на 70 и 75 я просил лишь предупреждать, а не закрываться» — 76 % is still work.
  // KUMM's Claude policy: finish the current work at 80%, soft closure at 85%, and force closure at 92%.
  check('at 76 % the stop is blocked: work on (75 % only warns)', stop(76), 'block-work');
  check('at 79.9 % the stop is blocked: still work on', stop(79.9), 'block-work');
  check('at 80.0 % the stop is blocked: finish the current work', stop(80), 'block-cut');
  check('at 84.9 % the stop is blocked: only finish the current work', stop(84.9), 'block-cut');
  check('at 85.0 % the stop is blocked: start soft closure', stop(85), 'block-close');
  check('at 86 % the stop is blocked: still the soft closure, not the force one', stop(86), 'block-close');
  check('at 91.9 % the stop is blocked: still the soft closure', stop(91.9), 'block-close');
  check('at 92.0 % the stop is blocked: close the chat by force', stop(92), 'block-force');
  check('a declared autonomy-pause passes', stop(68, { last_assistant_message: 'Всё ждёт владельца. <!-- autonomy-pause: нужен его вход в Steam -->' }), 'pass');
  // 2026-12-27 20:22, EXP-0915: the excuse that passed eleven times in one evening, word for word, then its neighbours
  check('a pause that waits for a letter is refused: work on', stop(18, { last_assistant_message: 'Жду. <!-- autonomy-pause: сборка d5 ждёт письма «игра закрыта» от координатора 26 -->' }), 'block-work');
  check('…two letters too', stop(18, { last_assistant_message: '<!-- autonomy-pause: сборка d5 ждёт двух писем, от координатора и от modpage23 -->' }), 'block-work');
  check('a chat without any work left says so and passes', stop(18, { last_assistant_message: '<!-- autonomy-pause: свободен, STATUS.md и баги просмотрены, жду письма координатора -->' }), 'pass');
  check('a closed chat passes', stop(18, { last_assistant_message: '<!-- autonomy-pause: чат закрыт по слову Николая, работу ведёт координатор 26 -->' }), 'pass');
  check('a refused closure (the gate denied /end-chat-force) keeps the mode on and blocks', stop(86, {}, [
    JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', id: 'tu-k-ref', name: 'Skill', input: { skill: 'end-chat-force' } }] } }),
    JSON.stringify({ type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 'tu-k-ref', is_error: true, content: 'context-budget: окно 86.0 % — меньше 92 %' }] } })]), 'block-close');
  check('an accepted soft closure, then a refused force: the stop passes (the closure stands)', stop(88, {}, [
    JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', id: 'tu-k-ok', name: 'Skill', input: { skill: 'end-chat-soft' } }] } }),
    JSON.stringify({ type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 'tu-k-ok', content: 'Launching skill: end-chat-soft' }] } }),
    JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', id: 'tu-k-ref2', name: 'Skill', input: { skill: 'end-chat-force' } }] } }),
    JSON.stringify({ type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 'tu-k-ref2', is_error: true, content: 'context-budget: окно 88.0 % — меньше 92 %' }] } })]), 'pass');
  prompt('работай автономно');
  check('a parallel batch (soft accepted, force refused): the stop passes', stop(86, {}, [
    JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', id: 'tu-k-p1', name: 'Skill', input: { skill: 'end-chat-soft' } }] } }),
    JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', id: 'tu-k-p2', name: 'Skill', input: { skill: 'end-chat-force' } }] } }),
    JSON.stringify({ type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 'tu-k-p1', content: 'Launching skill: end-chat-soft' }] } }),
    JSON.stringify({ type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 'tu-k-p2', is_error: true, content: 'context-budget: окно 86.0 % — меньше 92 %' }] } })]), 'pass');
  prompt('работай автономно');
  // bug 103 (2026-11-17): a notification after the closure splits the turn (a «<task-notification>» user record); the farewell that ENDS with the mark is the
  // closure all the same — the guard must not order a second ceremony
  check('bug 103: a marked farewell after a notification split the turn → the stop passes (the closure)', stop(85, { last_assistant_message: 'Прощание.\n<!-- farewell -->' }, [
    JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', id: 'tu-k-m', name: 'Skill', input: { skill: 'end-chat-soft' } }] } }),
    JSON.stringify({ type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 'tu-k-m', content: 'Launching skill: end-chat-soft' }] } }),
    JSON.stringify({ type: 'user', message: { content: '<task-notification>\n<status>completed</status>\n</task-notification>' } })]), 'pass');
  prompt('работай автономно');
  check('control: the same split turn WITHOUT the mark → blocked (finish and close softly)', stop(85, { last_assistant_message: 'Прощание без метки.' }, [
    JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', id: 'tu-k-m2', name: 'Skill', input: { skill: 'end-chat-soft' } }] } }),
    JSON.stringify({ type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 'tu-k-m2', content: 'Launching skill: end-chat-soft' }] } }),
    JSON.stringify({ type: 'user', message: { content: '<task-notification>\n<status>completed</status>\n</task-notification>' } })]), 'block-close');
  check('the «work on» block below 80 % carries no closing word', (() => {
    const r = spawnSync(process.execPath, [AG, '--state', st], { input: JSON.stringify({ hook_event_name: 'Stop', transcript_path: tp(76) }), encoding: 'utf8', env });
    return /закры|доде|сверн|мягк|end-chat/i.test(JSON.parse(r.stdout || '{}').reason || 'закры') ? 'closing word' : 'clean';
  })(), 'clean');
  check('a turn that ran /end-chat-soft passes', stop(85, {}, [JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', name: 'Skill', input: { skill: 'end-chat-soft' } }] } })]), 'pass');
  check('…and the closure switched the mode off', stop(68), 'pass');
  prompt('работай автономно');
  check('an accepted slash-prefixed close releases the Stop guard', stop(85, {}, [
    JSON.stringify({ type: 'assistant', message: { content: [{ type: 'tool_use', id: 'tu-k-slash', name: 'Skill', input: { skill: '/end-chat-soft' } }] } }),
    JSON.stringify({ type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 'tu-k-slash', is_error: false, content: 'Launching skill: end-chat-soft' }] } }),
  ]), 'pass');
  check('…and the slash-prefixed close switched the mode off', stop(68), 'pass');
  prompt('работай сам, я занят');
  prompt('а почему так вышло?');
  check('a question mid-autonomy keeps the mode on', stop(60), 'block-work');
  prompt('стоп');
  check('«стоп» switches the mode off', stop(60), 'pass');
  // 2026-10-30 ≈16:00: the owner's «гоу автономно, делаем дальше сборку» was not caught (the pattern knew only «работай автономно / сам»,
  // «автопилот»), the mode stayed off, the agent ended its turn: `[OWNER]` «а чего ты стал? … или я не говорил работать автономно?»
  prompt('гоу автономно, делаем дальше сборку');
  check('«гоу автономно» (the owner\'s own words) → the mode is on', stop(60), 'block-work');
  prompt('стоп');
  prompt('давай автономно дальше');
  check('«давай автономно» → the mode is on', stop(60), 'block-work');
  prompt('стоп');
  prompt('не работай автономно, жди меня');
  check('«не работай автономно» does not switch the mode on', stop(60), 'pass');
  check('control: garbage on stdin (fail-open)', spawnSync(process.execPath, [AG, '--state', st], { input: '{not json', encoding: 'utf8' }).status, 0);
} catch (e) {
  check('part K ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- L. the scratch-sweep hook (SessionStart): scratchpads of past sessions idle > 24 h are removed, the current one never
// (2026-10-30: 168 ГБ черновиков закрытых сессий и 8 ГБ свободных на D: — владелец: «как-то нужно, чтобы ИИ агенты сами за собой прибирались»)
console.log('L. scratch-sweep');
try {
  const SW = resolve(ROOT, 'tools/hooks/scratch-sweep.mjs');
  const root = join(tmpdir(), 'claude', 'kumm-test-scratch-sweep-' + process.pid);
  mkdirSync(root, { recursive: true });
  const old = Date.now() / 1000 - 3 * 86400;
  const mk = (id, age) => {
    const d = join(root, id, 'scratchpad', 'deep'); mkdirSync(d, { recursive: true });
    const f = join(d, 'work.bin'); writeFileSync(f, 'x'.repeat(1000));
    if (age === 'old') for (const p of [f, d, join(root, id, 'scratchpad'), join(root, id)]) utimesSync(p, old, old);
  };
  mk('old-session', 'old'); mk('fresh-session', 'fresh'); mk('current-session', 'old');
  const run = (...args) => spawnSync(process.execPath, [SW, '--root', root, '--session', 'current-session', ...args], { encoding: 'utf8' });
  const dry = run('--dry-run');
  check('dry run names the old session and deletes nothing', /ушло бы[^\n]*— 1 \(1 файлов/.test(dry.stdout) && existsSync(join(root, 'old-session')), true);
  const r = run();
  check('the old session is removed', existsSync(join(root, 'old-session')), false);
  check('the fresh session stays', existsSync(join(root, 'fresh-session', 'scratchpad', 'deep', 'work.bin')), true);
  check('the current session stays even when idle', existsSync(join(root, 'current-session', 'scratchpad', 'deep', 'work.bin')), true);
  check('the report reaches the agent', /убрано[^\n]*— 1 /.test(r.stdout), true);
  check('a drive that runs full is named with the way out', /свободно 39 ГБ[^\n]*work_inventory\.py/.test(run('--free-gb', '39').stdout), true);
  check('control: a drive with room is not named', /свободно/.test(run('--free-gb', '230').stdout), false);
  const outside = newTmp(); mkdirSync(join(outside, 'x'), { recursive: true }); utimesSync(join(outside, 'x'), old, old);
  const ref = spawnSync(process.execPath, [SW, '--root', outside, '--session', 's'], { encoding: 'utf8' });
  check('a root outside <TEMP>/claude is refused', /отказ/.test(ref.stdout) && existsSync(join(outside, 'x')), true);
  check('control: garbage on stdin (fail-open)', spawnSync(process.execPath, [SW], { input: '{not json', encoding: 'utf8' }).status, 0);
  // the fixture root lives under <TEMP>/claude, outside the suite's temp — removed here, file by file
  const wipe = (d) => { for (const e of readdirSync(d, { withFileTypes: true })) { const p = join(d, e.name); if (e.isDirectory()) wipe(p); else unlinkSync(p); } rmdirSync(d); };
  wipe(root);
} catch (e) {
  check('part L ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- M. the owner-presence hook (PreToolUse): the game comes to the front while the owner types ONLY on his own fresh ask
// (2026-11-13 16:05 the owner: «я тебя явно попросил запустить мне игру, а хук тупой не понимает этого!»; judge round 1 16:2x: the first pass took hook feedback for
// his word, missed his mid-turn messages, covered whole compound commands and matched «игр» anywhere — every case below is one of those findings)
console.log('M. owner-presence');
try {
  const OP = resolve(ROOT, 'tools/hooks/owner-presence.mjs');
  const dir = newTmp();
  mkdirSync(join(dir, 'tools', 'hooks'), { recursive: true });
  const ask = join(dir, 'tools', 'hooks', '.owner-ask.txt');
  const busy = join(dir, 'busy.ps1'), free = join(dir, 'free.ps1');
  writeFileSync(busy, "Write-Output 'BUSY idle 0,0 s (stub)'; exit 5" + CRLF);
  writeFileSync(free, "Write-Output 'FREE idle 99 s (stub)'; exit 0" + CRLF);
  const ago = (min) => new Date(Date.now() - min * 60000).toISOString();
  // the real record shapes (judge round 2, 2026-11-13: 60 transcripts): a typed prompt — type user, origin human, content an array of text blocks
  const said = (text, min = 1) => JSON.stringify({ type: 'user', origin: { kind: 'human' }, turnOrigin: 'human', timestamp: ago(min), message: { role: 'user', content: [{ type: 'text', text }] } });
  const image = (min = 0.3) => JSON.stringify({ type: 'user', origin: { kind: 'human' }, timestamp: ago(min), message: { role: 'user', content: [{ type: 'image', source: { type: 'base64', data: 'AA==' } }] } });
  const queued = (text, min = 0.5) => JSON.stringify({ type: 'attachment', timestamp: ago(min), attachment: { type: 'queued_command', prompt: [{ type: 'text', text }], origin: { kind: 'human' } } });
  const peer = (text) => JSON.stringify({ type: 'attachment', timestamp: ago(0.2), attachment: { type: 'queued_command', prompt: text, origin: { kind: 'peer' }, isMeta: true } });
  const wakeup = (text) => JSON.stringify({ type: 'user', wakeupSource: 'loop_wakeup', turnOrigin: 'scheduled', timestamp: ago(0.2), message: { role: 'user', content: text } });
  const meta = (text) => JSON.stringify({ type: 'user', isMeta: true, timestamp: ago(0.2), message: { role: 'user', content: [{ type: 'text', text }] } });
  const interrupt = JSON.stringify({ type: 'user', timestamp: ago(0.2), message: { role: 'user', content: [{ type: 'text', text: '[Request interrupted by user]' }] } });
  const tool = JSON.stringify({ type: 'user', timestamp: ago(0.1), message: { role: 'user', content: [{ type: 'tool_result', tool_use_id: 't1', content: 'ok' }] } });
  // a task-notification / a peer turn start: a typed-text user record whose origin is not human (judge 2026-11-13, finding 1)
  const notice = (text, kind = 'task-notification', min = 0.2) => JSON.stringify({ type: 'user', origin: { kind }, timestamp: ago(min), message: { role: 'user', content: [{ type: 'text', text }] } });
  const run = (cmd, recs, { quote = 'запусти мне игру', extra = {}, probe = busy, write = true, quoteAgoMin = 0 } = {}) => {
    if (quote == null) { if (existsSync(ask)) unlinkSync(ask); } else if (write) writeFileSync(ask, quote + NL);
    if (quoteAgoMin && existsSync(ask)) { const t = new Date(Date.now() - quoteAgoMin * 60000); utimesSync(ask, t, t); }
    const f = join(dir, 'm' + total + '.jsonl');
    writeFileSync(f, recs.join(NL) + NL);
    const r = spawnSync(process.execPath, [OP], { input: JSON.stringify({ tool_name: 'Bash', tool_input: { command: cmd }, transcript_path: f, ...extra }), encoding: 'utf8',
      env: { ...process.env, OWNER_PRESENCE_PROBE: probe, CLAUDE_PROJECT_DIR: dir } });   // the project dir is the temp one: the real note stamp is never touched
    return r.status === 0 ? 'pass' : r.status === 2 ? 'refused' : 'exit ' + r.status;
  };
  const FRONT = 'powershell -File _config/game-front.ps1 -OwnerAsked';
  check('his words «запусти мне игру» quoted, his last message → the game comes forward while he types', run(FRONT, [said('ну запусти мне игру, посмотрю'), tool]), 'pass');
  check('control: the same without the -OwnerAsked mark → refused', run('powershell -File _config/game-front.ps1', [said('запусти мне игру')]), 'refused');
  check('control: no quote file → refused', run(FRONT, [said('запусти мне игру')], { quote: null }), 'refused');
  check('the quote is not in his last message («чини тень») → refused', run(FRONT, [said('чини тень'), tool]), 'refused');
  check('a quote of 2 letters («го») → refused', run(FRONT, [said('го')], { quote: 'го' }), 'refused');
  // judge 2026-11-13 (round 3 of the hook): one case per finding
  check('F1: his ask 15 min ago, then a loop wake-up turn (no words) → refused', run(FRONT, [said('запусти мне игру', 15), tool, wakeup('/dayloop')]), 'refused');
  check('F1: his ask, then a task-notification turn → refused', run(FRONT, [said('запусти мне игру', 10), tool, notice('<task-notification>done</task-notification>')]), 'refused');
  check('F1: his ask, then a peer-message turn → refused', run(FRONT, [said('запусти мне игру', 10), tool, notice('KCCP: ok', 'peer')]), 'refused');
  check('F1 control: a tool result after his ask is inside the turn → pass', run(FRONT, [said('запусти мне игру', 3), tool, tool]), 'pass');
  check('F2: git log $(<mouse-seq>) → refused', run('git log $(powershell -File _config/mouse-seq.ps1 -Seq lclick)', [said('чини тень')]), 'refused');
  check('F2: git -c alias.x="!<mouse-seq>" x → refused', run('git -c alias.x="!powershell -File _config/mouse-seq.ps1" x', [said('чини тень')]), 'refused');
  check('F2: git status + a lone CR + <mouse-seq> → refused', run('git status\r./_config/mouse-seq.ps1', [said('чини тень')]), 'refused');
  check('F5: the quote is one-shot — a pass deletes it, the next launch is refused', [run(FRONT, [said('запусти мне игру')]), run(FRONT, [said('запусти мне игру')], { write: false })].join(' then '), 'pass then refused');
  check('F5: a quote written before his last message (an old ask) → refused', run(FRONT, [said('ну запусти мне игру', 1)], { quoteAgoMin: 10 }), 'refused');
  check('F6: «не запускай игру, я печатаю» with the quote «запускай игру» → refused', run(FRONT, [said('не запускай игру, я печатаю')], { quote: 'запускай игру' }), 'refused');
  check('F7: «запусти, пожалуйста, игру» with the quote «запусти пожалуйста игру» → pass', run(FRONT, [said('запусти, пожалуйста, игру')], { quote: 'запусти пожалуйста игру' }), 'pass');
  check('F7: a word boundary — «перезапусти мне игру» does not hold the quote «запусти мне игру» → refused', run(FRONT, [said('перезапусти мне игру')]), 'refused');
  check('F8: a lone reader naming the tool (grep -n launch-fg STATUS.md) while he types → pass', run('grep -n launch-fg STATUS.md', [said('чини тень')]), 'pass');
  check('F8: cat _config/launch-fg.ps1 while he types → pass', run('cat _config/launch-fg.ps1', [said('чини тень')]), 'pass');
  check('F11: the extension-less ./_config/input -Key Space → refused', run('& ./_config/input -Key Space', [said('чини тень')]), 'refused');
  check('F11: powershell -EncodedCommand … → refused', run('powershell -EncodedCommand AAAA', [said('чини тень')]), 'refused');
  check('F11: SvarogsDream/tools/keys.ps1 → refused', run('powershell -File SvarogsDream/tools/keys.ps1 -Key E', [said('чини тень')]), 'refused');
  // judge D (round 4): the REAL shape of a peer / system turn start — isMeta true + a non-human turnOrigin
  const metaTurn = (text, turnOrigin) => JSON.stringify({ type: 'user', isMeta: true, turnOrigin, origin: { kind: turnOrigin === 'peer' ? 'peer' : 'system' }, timestamp: ago(0.2), message: { role: 'user', content: [{ type: 'text', text }] } });
  check('A1: his ask, then a peer hand-back turn (isMeta, turnOrigin peer) → refused', run(FRONT, [said('запусти мне игру', 10), tool, metaTurn('[Subagent hand-back] done', 'peer')]), 'refused');
  check('A1: his ask, then «Continue from where you left off.» (isMeta, turnOrigin system) → refused', run(FRONT, [said('запусти мне игру', 10), tool, metaTurn('Continue from where you left off.', 'system')]), 'refused');
  check('A1 control: Stop-hook feedback (isMeta, no turnOrigin) after his ask stays inside the turn → pass', run(FRONT, [said('запусти мне игру', 2), meta('knowledge-hook · note')]), 'pass');
  check('A2: git -c "alias.x=!<mouse-seq>" x → refused', run('git -c "alias.x=!powershell -File _config/mouse-seq.ps1" x', [said('чини тень')]), 'refused');
  check('A2: git rebase --exec "<mouse-seq>" → refused', run('git rebase --exec "powershell -File _config/mouse-seq.ps1" HEAD~1', [said('чини тень')]), 'refused');
  check('A2: rg --pre _config/mouse-seq.ps1 x . → refused', run('rg --pre _config/mouse-seq.ps1 x .', [said('чини тень')]), 'refused');
  check('A2: sed -n "1e <mouse-seq>" f → refused (sed is not a reader any more)', run("sed -n '1e powershell -File _config/mouse-seq.ps1' f", [said('чини тень')]), 'refused');
  check('A2: powershell -e AAAA → refused', run('powershell -e AAAA', [said('чини тень')]), 'refused');
  // 2026-11-13 21:1x: the encoded switch is a powershell / pwsh switch only — `grep -E` was refused twice while he typed (a false hit)
  check('E1: grep -E pattern file while he types → pass', run("grep -E 'a|b' plans/53.md", [said('чини тень')]), 'pass');
  check('E1: ls dir | grep -i -E x while he types → pass', run("ls games/ | grep -i -E 'legit|storage'", [said('чини тень')]), 'pass');
  check('E1: powershell -NoProfile -enc AAAA → refused', run('powershell -NoProfile -enc AAAA', [said('чини тень')]), 'refused');
  check('E1: pwsh.exe /ec AAAA → refused', run('pwsh.exe /ec AAAA', [said('чини тень')]), 'refused');
  check('E1 control: powershell -ExecutionPolicy Bypass -File tools/x.ps1 → pass', run('powershell -ExecutionPolicy Bypass -File tools/x.ps1', [said('чини тень')]), 'pass');
  // judge 2026-11-13 21:3x: -Encoding is not -EncodedCommand; a continued line, a quote, an en dash, a $VAR do not hide it; a pipe ends the powershell call
  check('E2: powershell -Command "Get-Content a.txt -Encoding utf8" → pass', run('powershell -NoProfile -Command "Get-Content a.txt -Encoding utf8"', [said('чини тень')]), 'pass');
  check('E2: pwsh -File tools/x.ps1 | grep -E ok → pass', run("pwsh -File tools/x.ps1 | grep -E 'ok|FAIL'", [said('чини тень')]), 'pass');
  check('E2: powershell -NoProfile \\⏎ -EncodedCommand AAAA → refused', run('powershell -NoProfile \\\n -EncodedCommand AAAA', [said('чини тень')]), 'refused');
  check('E2: powershell -NoProfile `⏎ -enc AAAA → refused', run('powershell -NoProfile `\r\n -enc AAAA', [said('чини тень')]), 'refused');
  check('E2: powershell "-enc" AAAA → refused', run('powershell "-enc" AAAA', [said('чини тень')]), 'refused');
  check('E2: Start-Process powershell -ArgumentList "-enc AAAA" → refused', run('Start-Process powershell -ArgumentList "-enc AAAA"', [said('чини тень')]), 'refused');
  check('E2: powershell –enc AAAA (an en dash) → refused', run('powershell –enc AAAA', [said('чини тень')]), 'refused');
  check('E2 control: [ -e "$f" ] in bash → pass', run('if [ -e "$f" ]; then echo y; fi', [said('чини тень')]), 'pass');
  // judge round 2: no `$VAR` branch (it refused these while he typed); a comma or a bracket before the switch
  check('E3: robocopy $src $dst /E /NFL → pass', run('robocopy $src $dst /E /NFL', [said('чини тень')]), 'pass');
  check('E3: [ -n "$x" -a -e "$f" ] && echo y → pass', run('[ -n "$x" -a -e "$f" ] && echo y', [said('чини тень')]), 'pass');
  check('E3: & $node -e "1" → pass', run('& $node -e "1"', [said('чини тень')]), 'pass');
  check("E3: rg -n -e '$env:TEMP' -e GetTempPath tools/ → pass", run("rg -n -e '$env:TEMP' -e GetTempPath tools/", [said('чини тень')]), 'pass');
  check("E3: Start-Process powershell -ArgumentList '-NoProfile','-enc',$b → refused", run("Start-Process powershell -ArgumentList '-NoProfile','-enc',$b", [said('чини тень')]), 'refused');
  check("E3: powershell @('-enc', $b) → refused", run("powershell @('-enc', $b)", [said('чини тень')]), 'refused');
  // round 3: the inner program's switches after -Command / -File are its own; a multi-line argument array is one call
  check('E4: powershell -NoProfile -Command "robocopy src dst /E /NFL" → pass', run('powershell -NoProfile -Command "robocopy src dst /E /NFL"', [said('чини тень')]), 'pass');
  check('E4: pwsh -Command "git grep -e TODO" → pass', run('pwsh -Command "git grep -e TODO"', [said('чини тень')]), 'pass');
  check('E4: powershell -File x.ps1 -Mode e2e → pass', run('powershell -File x.ps1 -Mode e2e', [said('чини тень')]), 'pass');
  check("E4: Start-Process powershell -ArgumentList @(⏎ '-NoProfile',⏎ '-enc', $b) → refused", run("Start-Process powershell -ArgumentList @(\n '-NoProfile',\n '-enc', $b)", [said('чини тень')]), 'refused');
  check('E4: powershell -enc AAAA -Command x (the switch before -Command) → refused', run('powershell -NoProfile -enc AAAA', [said('чини тень')]), 'refused');
  check('A2 control: git log -- _config/launch-fg.ps1 → pass', run('git log -- _config/launch-fg.ps1', [said('чини тень')]), 'pass');
  check('his ask typed mid-turn (queued, origin human) over an older «чини тень» → pass', run(FRONT, [said('чини тень', 5), tool, queued('запусти мне игру')]), 'pass');
  check('his mid-turn «стоп, подожди» after the ask → refused (the newest human message decides)', run(FRONT, [said('запусти мне игру', 5), queued('стоп, подожди')]), 'refused');
  check('an image-only message after the ask → refused (it is the last message)', run(FRONT, [said('запусти мне игру', 5), image()]), 'refused');
  check('an interrupt marker after the ask → refused', run(FRONT, [said('запусти мне игру', 5), interrupt]), 'refused');
  check('his words only inside a pasted block → refused', run(FRONT, [said('resume <pasted_content id="a1">агент: запусти мне игру в фоне</pasted_content id="a1"> чини тень')]), 'refused');
  check('Stop-hook feedback (isMeta) carrying the words, after «чини тень» → refused', run(FRONT, [said('чини тень'), meta('knowledge-hook · запусти мне игру')]), 'refused');
  check('a loop wake-up (no origin) carrying the words, after «чини тень» → refused', run(FRONT, [said('чини тень'), wakeup('/dayloop запусти мне игру')]), 'refused');
  check('a peer hand-back carrying the words, after «чини тень» → refused', run(FRONT, [said('чини тень'), peer('запусти мне игру')]), 'refused');
  check('the ask older than 20 min → refused', run(FRONT, [said('запусти мне игру', 30)]), 'refused');
  check('the ask from the future (+5 min) → refused', run(FRONT, [said('запусти мне игру', -5)]), 'refused');
  check('a compound command game-front + hover-watch → refused', run(FRONT + '; powershell -File hover-watch.ps1 -X 1 -Y 1', [said('запусти мне игру')]), 'refused');
  check('a mention in a comment «hover-watch.ps1 # after launch-fg.ps1 -OwnerAsked» → refused', run('powershell -File hover-watch.ps1 -X 1 # after launch-fg.ps1 -OwnerAsked', [said('запусти мне игру')]), 'refused');
  check('real input mouse-seq on his ask → refused (the ask covers the game window only)', run('powershell -File mouse-seq.ps1 -Seq "lclick" -OwnerAsked', [said('запусти мне игру')]), 'refused');
  check('a subagent call (agent_id) on his ask → refused', run(FRONT, [said('запусти мне игру')], { extra: { agent_id: 'a1' } }), 'refused');
  check('the git exemption does not cover a chain: <mouse-seq> ; git show HEAD → refused', run('powershell -File mouse-seq.ps1 -Seq "lclick"; git show HEAD', [said('чини тень')]), 'refused');
  check('the git exemption does not cover a chain: git status && <launch-fg> → refused', run('git status && powershell -File _config/launch-fg.ps1', [said('чини тень')]), 'refused');
  check('enter-world-focused (ALT + click, no guard of its own) while he types → refused', run('powershell -File _config/enter-world-focused.ps1', [said('чини тень')]), 'refused');
  check('the extension-less launch & ./_config/launch-fg -OwnerAsked on his ask → pass', run('& ./_config/launch-fg -OwnerAsked', [said('запусти мне игру')]), 'pass');
  check('a torn transcript line after his ask is skipped → pass', run(FRONT, [said('запусти мне игру'), '{"type":"user", torn']), 'pass');
  check('control: a lone git command naming the tool → pass', run('git add _config/mouse-seq.ps1', [said('чини тень')]), 'pass');
  check('control: a free PC, no ask → pass', run('powershell -File _config/game-front.ps1', [said('чини тень')], { quote: null, probe: free }), 'pass');
  check('control: an ordinary command → pass', run('node --check kumm.mjs', [said('чини тень')]), 'pass');
} catch (e) {
  check('part M ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

// ---------- N. voice-reminder, the «always» mode (2026-11-13 21:30: regular voice comments during all work — HOUSE_RULES rule 13): the newest
// voice/*.txt is the last spoken phrase; silent longer than --after → the reminder, at most once per --every; the game mode stays as it was
console.log('N. voice-reminder --always');
try {
  const VR = resolve(ROOT, 'tools/hooks/voice-reminder.mjs');
  const d = newTmp();
  const voice = join(d, 'voice'); mkdirSync(voice);
  const mark = join(d, 'voice-reminder.mark');
  const ago = (p, s) => { const t = Date.now() / 1000 - s; utimesSync(p, t, t); };
  const phrase = (name, s) => { const f = join(voice, name); writeFileSync(f, 'Николай, это проверка.'); ago(f, s); };
  const vr = (...extra) => spawnSync(process.execPath, [VR, '--always', '--voice-dir', voice, '--mark', mark, '--after', '300', '--every', '120', ...extra], { encoding: 'utf8' }).stdout;
  const said = (out) => (/VOICE \(HOUSE_RULES rule 13\)/.test(out) ? 'reminded' : 'silent');
  const first = vr();   // one run, both facts read from it (judge 2026-11-13, finding 7: the old check could not fail on «the whole session»)
  check('no phrase at all → reminded («the whole session»)', said(first) + (/the whole session/.test(first) ? '' : ' (no «the whole session»)'), 'reminded');
  unlinkSync(mark);
  phrase('2026-11-13_21-00-00_old.txt', 600);
  check('the newest phrase 10 min old → reminded', said(vr()), 'reminded');
  check('again within --every → silent (no spam)', said(vr()), 'silent');
  ago(mark, 200);
  check('the mark older than --every → reminded again', said(vr()), 'reminded');
  unlinkSync(mark);
  phrase('2026-11-13_21-09-00_fresh.txt', 60);
  check('a phrase 1 min old among old ones → silent', said(vr()), 'silent');
  check('a non-txt file does not count as a phrase', (() => { unlinkSync(join(voice, '2026-11-13_21-09-00_fresh.txt')); writeFileSync(join(voice, 'x.wav'), 'w'); return said(vr()); })(), 'reminded');
  unlinkSync(mark);
  check('control: without --always and without --log → off', said(spawnSync(process.execPath, [VR, '--voice-dir', voice, '--mark', mark, '--after', '300'], { encoding: 'utf8' }).stdout), 'silent');
  const log = join(d, 'game.log'); writeFileSync(log, 'x'); ago(log, 600);
  // any VOICE wording counts here — `said` knows only the rule-13 one, and a fresh log prints the game one (judge round 2, finding 1)
  check('control: the game mode with a stale game log → silent', /VOICE/.test(spawnSync(process.execPath, [VR, '--log', log, '--voice-dir', voice, '--mark', mark, '--after', '300'], { encoding: 'utf8' }).stdout) ? 'spoke' : 'silent', 'silent');
  writeFileSync(log, 'x');
  check('control of the control: the same with a FRESH game log → a VOICE line', /VOICE/.test(spawnSync(process.execPath, [VR, '--log', log, '--voice-dir', voice, '--mark', join(d, 'm3.mark'), '--after', '300'], { encoding: 'utf8' }).stdout) ? 'spoke' : 'silent', 'spoke');
  ago(log, 600);
  check('a subagent tool call (agent_id on stdin) → silent, the mark untouched', (() => {
    const m4 = join(d, 'm4.mark');
    const out = spawnSync(process.execPath, [VR, '--always', '--voice-dir', voice, '--mark', m4, '--after', '300'], { input: JSON.stringify({ agent_id: 'a1', tool_name: 'Bash' }), encoding: 'utf8' }).stdout;
    return said(out) + (existsSync(m4) ? ' (mark written)' : '');
  })(), 'silent');
  // the positive control of the subagent case: the REAL hook always gets an event JSON — the main session's (no agent_id) must still be reminded (round 3, gap 5)
  check('a main-session event JSON (no agent_id) on stdin → reminded', (() => {
    const out = spawnSync(process.execPath, [VR, '--always', '--voice-dir', voice, '--mark', join(d, 'm6.mark'), '--after', '300'], { input: JSON.stringify({ session_id: 's', tool_name: 'Bash', hook_event_name: 'PostToolUse' }), encoding: 'utf8' }).stdout;
    return said(out);
  })(), 'reminded');
  check('a FILE given as --voice-dir → silent', said(spawnSync(process.execPath, [VR, '--always', '--voice-dir', log, '--mark', join(d, 'm5.mark'), '--after', '300'], { encoding: 'utf8' }).stdout), 'silent');
  // the REAL game-mode wiring of settings.local.json (Svarog): --log <fresh> --stamp <stale> --after 90 → its own wording, its mark at <stamp>.reminded (finding 9)
  const stamp = join(d, 'voice-last.stamp'); writeFileSync(stamp, ''); ago(stamp, 200); writeFileSync(log, 'x');
  const game = spawnSync(process.execPath, [VR, '--log', log, '--stamp', stamp, '--after', '90'], { encoding: 'utf8' }).stdout;
  check('game mode: fresh log + stamp 200 s old → the game wording, mark beside the stamp',
    (/^\{.*VOICE: the game is open/.test(game) && !/say\.py/.test(game) && existsSync(stamp + '.reminded')) ? 'ok' : game.slice(0, 80), 'ok');
  check('a missing --voice-dir → silent (never a reminder every --every)', said(spawnSync(process.execPath, [VR, '--always', '--voice-dir', join(d, 'no-such'), '--mark', join(d, 'm2.mark'), '--after', '300'], { encoding: 'utf8' }).stdout), 'silent');
  const deep = join(d, 'fresh-clone', '.work', 'voice-reminder.mark');
  check('the mark folder missing (a fresh clone) → still reminded, the folder made', said(spawnSync(process.execPath, [VR, '--always', '--voice-dir', voice, '--mark', deep, '--after', '300'], { encoding: 'utf8' }).stdout) + (existsSync(deep) ? '' : ' (no mark)'), 'reminded');
  check('control: no arguments → exit 0, silent', (() => { const r = spawnSync(process.execPath, [VR], { encoding: 'utf8' }); return `${r.status} ${said(r.stdout)}`; })(), '0 silent');
} catch (e) {
  check('part N ran to the end', 'crashed: ' + String(e && e.message).split(NL)[0].slice(0, 80), 'completed');
}

for (const d of tmps) { try { removeByEnumeration(d); } catch (e) { console.log(`note: temp left at ${d} (${e.code || e.message})`); } }
console.log(`-- ${total - bad} of ${total} as expected`);
process.exit(bad ? 1 : 0);
