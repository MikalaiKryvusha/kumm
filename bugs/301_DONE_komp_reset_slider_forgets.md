# Bug 301 — A slider put back to its default takes another number at the next start of the game

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in `0.4.6`, KrinikOblivionGraphics build 31, green in the model. The run in the game is open, seat game046k
**Severity:** S2: every player of Full since 0.4.2 on Ultra, Low or Medium who presses R or sets that number himself
**Version/build:** public 0.4.2 to 0.4.5, candidate c1 of 0.4.6 · **When/context:** found by the independent reader of 0.4.6, 24 December 2026, [finding 1](../testcases/reports/2026-12-24_komp046_review.md), checked by main045j at 20:23
**Goal:** Achieve. A number the player has set stands there after every start.
**Fixing:** this session, before candidate c2.

## Symptom

- **Steps:** shadows on Ultra · «Тени от фонарей», R or 4 by hand · «Применить изменения» · leave the game, start it.
- **Expected:** 4.
- **Actual, by the model and the logs:** 8, the number of the Ultra level. Eight sliders are touched, seven of them since 0.4.2. The loss was watched in the game at 20:33 that day, case L1.

## Cause

The module gives the sliders the numbers of the quality levels once and leaves a mark, `KrinikOblivionGraphics.Levels`, among the saved settings. The game writes the mark to the disk and throws it away at the next load: it keeps only names that have a row on a page of this platform. So every start was the first one.

- `Save_Settings.sav` of his own game held `KrinikOblivionGraphics.WaterRays` before run j1, a pack without that row, and no longer after it. `FogDistance` has a row and lived.
- The line «sliders set from the quality levels» stands in the logs of own2, j1, j2 and j3. Run j3 began with a file that held the mark 2.
- A hidden row is no way out: the stock rows for other platforms, `c.Triggers.HapticsPS5`, `c.Performance.Mode`, `r.Lumen.Reflections.ScreenTraces`, are not kept in the file either.

Bug 272 had checked that the mark reaches the file, never that it comes back.

## Fix

The mark lies in a file beside the script, `ue4ss/Mods/KrinikOblivionGraphics/levels.txt`, the way the presets of the page «Облики» lie beside theirs. A player of an earlier pack is set once more, for the last time.

- Guard: `testcases/tools/komp_first272.lua` drops rowless names at every start, as the game does. The script of c1 is red in it, «the second start touched his choice», the new one passes, ten broken copies are caught.
- A mark that cannot be written leaves the behaviour of before and a line in the log.
- GAP: a player who loses his settings file and keeps the pack gets the numbers of High on every level, until he changes the level once.

TWINS: searched `AddOrUpdateSettingsToSave` in all modules — two other names of ours, `FogDistance` and `WaterRays`, both have a row and are kept.

### The second hole, case L2

Building the page of graphics the game applies the saved settings once more, the quality levels among them, and leaves out a slider that stands on the default of its table. The engine then keeps the number of the level. Run p301, 24 December 2026 21:55, Full RU of c2, shadows on Ultra, lamps on their default 4: engine 4 before the page, 8 on it, 8 after it, row and file 4 the whole time, the thirteen other sliders equal. Until 0.4.5 a restart had taken the default away, so nobody met this state behind a restart.

- Whom it meets: a slider put back to its default by R, or set to that number by hand, on a level that has another number, the sun on High as well, 16 and 4. The way out was a restart, until the page was opened again.
- Build 32: two frames after the page is built, `follow(false)` gives the engine the numbers of the rows, the same call that serves a reset. Nothing of the player is changed or saved.
- Guard: `testcases/tools/komp_level257.lua` builds a page as the game does. Build 31 is red in it, build 32 passes, 21 broken copies are caught.

## To be seen in the game

- [x] L1, the fault on c1: shadows Ultra, lamps by R, apply, restart: 8. Seen on 24 December 2026 20:33, Full EN of c1, runs l1a and l1b, seat game046k: 4 in the row, in the engine and in the file before the exit, 8 in all three before the page is opened after it, «sliders set from the quality levels: 1» in the log.
- [ ] L2, the same on build 31: 4, after two restarts too, `levels.txt` holds 2. 🔴 Red on candidate c2, 24 December 2026 21:20 and 21:22, runs l2b and l2c: the mark is 2, the file, the row and the engine hold 4 after the start, and the engine gets 8 when the page of graphics is opened, [report](../testcases/reports/2026-12-24_komp046_c2_game.md). ✅ Green with build 32 over c2, 22:12, the lamps are one of the fifteen of L6. On the installed c3 the first half passes, run c3rl2a, the number after the restart is open: `bash .work/game046l/half2.sh c3rl2e over_c3rl2b`, [report](../testcases/reports/2026-12-24_komp046_c3_game.md).
- [x] L3, a new player: no `levels.txt`, own level Low: the numbers of Low, once. Seen on candidate c2, 24 December 2026 21:27 and 21:29, runs l3b and l3c: six sliders set in the first start, none in the second, eight numbers of Low in row, text and engine both times.
- [x] L4, the launcher: update, repair and removal with that file present. Candidate c2, 24 December 2026 20:38 to 20:46, launcher 0.5.6, from 0.4.5 and 0.4.4, `.work/komp046/c2/upd45.txt`, `upd44.txt`, `upd45f.txt`: update and repair leave it as it is, the removal too. It stays behind as a file of one byte, like the presets of «Облики», and a later installation finds the numbers of the player as he left them.

- [ ] L6, ✅ on Ultra with all sliders back by R: 88 of 88 over three starts, 24 December 2026 22:03 to 22:17, [report](../testcases/reports/2026-12-24_komp046_c3_game.md). Medium with own numbers and Low by R are still open. The class and not the lamps alone, for the repair of build 32: every slider of ours, fifteen, over a restart, with the page of graphics opened, the menu «Графика» opened, both left, the page opened a second time, once by way of the settings of the main menu. Three states of the player: levels on Ultra and all sliders back by R · levels on Medium and own numbers · levels on Low and all back by R. Stand `testcases/tools/komp_own_numbers.py`, in the row of runs `.work/game046l/c3.sh`, seat game046l.
- [ ] L5, 🔧 repaired in `feature/transparent-settings`, public 46f7792, green in the model and not seen in the game, for 0.4.7, found by build046k in the files, not looked at in the game: a player removes the pack, plays without it and installs it once more. The game has thrown the numbers of our sliders away meanwhile and the mark says they were set, so he gets the numbers of High on every level, until he changes the level once. It is rare, and before the repair it happened at every start, so 0.4.6 goes without it. Where to begin: the mark holds the level it was written for, or the launcher takes the file along at the removal.
  - Design of graphics047, 24 December 2026, no code yet. The file keeps the numbers, not the mark alone: first line `3   ` with blanks, so that the script of 0.4.6 still reads a number in its first four bytes, then a line `name value level` for each slider of ours that has a row. At the start, when the saved number of a name stands on the default of its table and the file has another one, the game has thrown it away: the number of the file comes back, or that of the level when the level of its group has changed meanwhile. The file is written after the first start and whenever the page may have saved: `SaveAllSettings`, `TryResetCurrent`, `TryResetAll` and `BP_OnDeactivated` of `WBP_Modern_SettingsMenu_C`, only when a number differs. So R stays R: the file then holds the default as well. The model needs `read("a")` for its file and these four functions as hooks. GAP: a player of 0.4.6, whose file is the mark alone, gets nothing back.
  - **Built by graphics047b, 24 December 2026 22:48,** simpler than the design: `levels.txt` holds the mark `3   ` and a line `name number level` for each slider of ours. `remember` writes it in the first start together with the mark, and when the page of settings has been left, `BP_OnDeactivated`, only when a number differs. At the start a slider that stands on the default of its table while the file has another number gets the number of the file, or that of the level when the level of its group is another one now.
  - 🔴 **A second way to the same loss, found by care047b in the logs of c1en, r1, r8a and r8d:** the mark goes to the disk at once, the numbers of the sliders only with the settings of the game, at «Применить» or at the exit. A first game that ends in a crash leaves the mark without the numbers. 0.4.6 has that fault. The same lines in the file close it. That is why the comparison goes by name: «all of ours are lost at once» was tried first and misses a player of 0.4.6 whose first game with 0.4.7 crashes.
  - Guard: `komp_first272.lua`, the block «Case L5», build 32 is red in it: «a first game that broke off, level 0: grass.DensityScale is 0.80, not 0.4». GAP: R on a slider and a crash before the page is left bring the number of before back. Who deletes `Save_Settings.sav` to start afresh gets his numbers back from the file.
  - [ ] In the game: own numbers, the page left, `levels.txt` read · the sliders of ours out of `Save_Settings.sav`, a start, all numbers back in row, engine and file · R on one, a restart, it stays.

## Decisions made without the owner

Case L5 waits for 0.4.7, main045k, 24 December 2026 20:49.

The place of the mark, a file beside the script in place of the settings of the game.

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The mark of the first start lies in a file beside the script, and an opened page gives the engine the numbers of its rows, builds 31 and 32.
- Where: pack 0.4.6.
- How verified: Fifteen sliders over three starts, 88 of 88, [report](../testcases/reports/2026-12-24_komp046_c3_game.md).
- Not covered: case L5 went into [bug 303](303_DONE_komp_first_start_mark_before_numbers.md), the states Medium with own numbers and Low by R of case L6 have not been run.
