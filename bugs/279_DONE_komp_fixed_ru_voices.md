# Bug 279 · Fixed Vanilla stayed behind Full: old Russian voices, Performance Fix, UE4SS and menu module

> ✅ **DONE, pack 0.4.4.** The section at the end says how it was verified, the status lines below are history.

> ✅ **DONE, pack 0.4.4.** The section at the end says how it was verified, the status lines below are history.

> ✅ **DONE, public since pack 0.4.4.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 2026-12-23 18:00 +03:00 Minsk · **Updated:** 2026-12-23 18:15 +03:00 +03:00 · **Severity:** S1, the owner's trust and every player of Fixed Vanilla
> **Parent:** [epic 175, pack 0.4.3](../../OblivionRemastered/plans/175_EPIC_komp043.md)
> **Status:** ✅ released in pack 0.4.4 on 23 December 2026, 20:30. Both languages of Fixed ran in the game, four updates by the public launcher pass, [runs](../testcases/reports/2026-12-23_komp044_fixed.md). `tools/editions.py` refuses an edition that is behind
> **Outbound:** [voice notes](../ideas/oblivion/russian-voice-coverage.md) · [house rules 46h and 46i](../HOUSE_RULES.md) · [bug 275](275_DONE_komp_lost_texts.md)

## The words of the owner, 23 December 2026, Minsk

- 17:58, to helper6 · «а мы полный русский 0.4.3 сделали для исправленной ванили?» · «если нет, то это будет шедевральный проеб» · «так как русский язык важно поставлять для исправленной ванили тоже».
- 18:03, to the coordinator · «да, посвящаем 0.4.4 русскому в исправленной ванили» · «и перфоманс фикс последний должен поставляться во все сборки».
- 18:09, to the coordinator · «возьми себе за правило, что то, что обновляем в полноцй - и оно есть часть исправленной ванили - автоматически и для исправленной ванили обновляем.»
- 18:13 and 18:14, to the coordinator, at the main menu of the first run · «а что это за ужас?» · «ну так а чего в исправленной ванили не наш последний МОД!!!!!!!!».

- 19:03, to the coordinator, who had asked whether the mod of Russian names goes into Fixed Vanilla with the next release · «lj,fdkztv ctqxfc», typed in the English layout, «добавляем сейчас».

## Symptom

The published 0.4.3, both text languages. Read from the catalogue 27e3cdfa1144, `.work/fixed044/shared.py`.

| What both editions have | Full | Fixed in 0.4.3 | What the player of Fixed misses |
|---|---|---|---|
| Russian voices | GarikGrea, moving lips | SynthVoiceRu of 0.4.2 | 43,271 lines still in English, no Russian lip sync |
| OblivionPerfFix | 2.0.2 | 2.0.1, 41 settings fewer | shorter pauses at the map and the menus |
| UE4SS with its loader and settings | the newer core | 3.0.1, Git 437a8ff | the core our menu module is written for |
| KrinikOblivionManager | event driven, 13,874 bytes | 8,081 bytes with three timers, one every 20 ms, no `version.png`, no `version.json` | the number of the pack under the logo, no polling |

Not lost: the Russian texts. The walk of bug 275 over the plugins of Fixed finds nothing to repair, and of 58,557 keys that both editions have 34 differ, all of them names a mod of Full gives to houses and to the Deadlands, `.work/fixed044/tables.py`.

## Root cause

`tools/pack043/voices/step.py` put the voices into the two Full variants only, `tools/pack040/menu121.py` had left the old core «for Fixed» in December, `tools/pack041/hotfix.py` updated the Performance Fix in Full only. Each time the reason was the freeze of house rule 46, made on 11 December for new MODS. Nobody told the owner what the players of Fixed would not get, and no check compared the two editions with each other.

## The repair

- [x] `tools/pack044/build.py`, `shared()`: a file with the same path in both editions is the file of Full, a part that Fixed has comes whole. 
- [x] The guard for the class, `together()` in the same file: any difference between the editions without a reason in the list `APART` stops the build, a missing piece of a shared part too, and a reason that is no longer needed. THREAT: an edition is released behind the other one. PROVED-AGAINST: the published 0.4.3 as a whole, then each of its ten left-behind files alone. GAP: it looks at files, not at what a mod of Full changes in the game. ON-REAL-PATH: candidate 3 of 0.4.4.
- [x] `testcases/tools/komp_perffix_latest.py <pack>`: is the Performance Fix of every edition the latest of its author. Red on 0.4.3.
- [x] The game, [run](../testcases/reports/2026-12-23_komp044_fixed.md): Fixed RU and Fixed EN, the main menu beside the one of Full, the prison scene with Russian speech and lips, a minute of play.
- [x] The launcher, public 0.5.4: Fixed RU, Fixed EN and Full RU from 0.4.3 pass, section 8 of the run. From 0.4.0 too, 11.47 GB fetched and one dropped file.
- [ ] **KrinikOblivionRussianNames goes into both Fixed languages, candidate 5,** his word of 19:03. The design is the coordinator's, first point of [STATUS](../STATUS.md): the native half becomes a library that `main.lua` loads through UE4SS, OBSE stays out of Fixed. `test_fixed_gets_no_mod` and `expected()` of `tools/pack044` forbid a new module now, the notes in `.work/pages044/pages.py` say that the mods stay the same. The save that ended the game for the run: `.work/fixed044/overlay_en2`.
- [x] README, notes, guide and thanks name one author of the Russian voices for both editions.
- [ ] Publication only on his word.

TWINS: searched every shared path of all four Fixed variants against Full — found 9 files behind and 3 missing, all in the table above.

## Decisions made without the owner

[AI] The names in conversations without a dark plate (KrinikOblivionDialogueNames) stay in Full, a mod of its own. The Russian name of the hero stayed out of candidates 1 to 4 too, until he decided at 19:03. A hero named in Russian in Full ends the game when his named save is loaded in Fixed, [bug 205](205_DONE_komp_load_1509.md). To be told to him.

## ✅ STATUS: DONE (2026-12-24 22:13 +03:00)

- What was done: Fixed Vanilla has the Russian voices, the newest OblivionPerfFix, UE4SS and menu module, and `tools/editions.py` refuses an edition that stays behind.
- Where: public since pack 0.4.4.
- How verified: both languages in the game and four updates by the public launcher, [run](../testcases/reports/2026-12-23_komp044_fixed.md).

## ✅ STATUS: DONE (2026-12-27 13:37 +03:00)

- What was done: Fixed Vanilla has the Russian voices, the Performance Fix, UE4SS and the menu module of Full, and `tools/editions.py` refuses an edition that falls behind.
- Where: pack 0.4.4.
- How verified: Both languages ran in the game for 0.4.4, [runs](../testcases/reports/2026-12-23_komp044_fixed.md). On 27 December 2026 both Fixed editions of 0.5.0 were installed and started, [report](../testcases/reports/2026-12-27_komp050_morning.md).

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: Fixed Vanilla has the Russian voices, the Performance Fix, UE4SS and the menu module of Full, tools/editions.py refuses an edition that falls behind.
- Where: pack 0.4.4.
- How verified: both languages in the game, [runs](../testcases/reports/2026-12-23_komp044_fixed.md).
