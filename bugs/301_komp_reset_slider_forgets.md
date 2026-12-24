# Bug 301 — A slider put back to its default takes another number at the next start of the game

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

## To be seen in the game

- [x] L1, the fault on c1: shadows Ultra, lamps by R, apply, restart: 8. Seen on 24 December 2026 20:33, Full EN of c1, runs l1a and l1b, seat game046k: 4 in the row, in the engine and in the file before the exit, 8 in all three before the page is opened after it, «sliders set from the quality levels: 1» in the log.
- [ ] L2, the same on build 31: 4, after two restarts too, `levels.txt` holds 2. 🔴 Red on candidate c2, 24 December 2026 21:20 and 21:22, runs l2b and l2c: the mark is 2, the file, the row and the engine hold 4 after the start, and the engine gets 8 when the page of graphics is opened, [report](../testcases/reports/2026-12-24_komp046_c2_game.md).
- [x] L3, a new player: no `levels.txt`, own level Low: the numbers of Low, once. Seen on candidate c2, 24 December 2026 21:27 and 21:29, runs l3b and l3c: six sliders set in the first start, none in the second, eight numbers of Low in row, text and engine both times.
- [x] L4, the launcher: update, repair and removal with that file present. Candidate c2, 24 December 2026 20:38 to 20:46, launcher 0.5.6, from 0.4.5 and 0.4.4, `.work/komp046/c2/upd45.txt`, `upd44.txt`, `upd45f.txt`: update and repair leave it as it is, the removal too. It stays behind as a file of one byte, like the presets of «Облики», and a later installation finds the numbers of the player as he left them.

- [ ] L5, for 0.4.7, found by build046k in the files, not looked at in the game: a player removes the pack, plays without it and installs it once more. The game has thrown the numbers of our sliders away meanwhile and the mark says they were set, so he gets the numbers of High on every level, until he changes the level once. It is rare, and before the repair it happened at every start, so 0.4.6 goes without it. Where to begin: the mark holds the level it was written for, or the launcher takes the file along at the removal.

## Decisions made without the owner

Case L5 waits for 0.4.7, main045k, 24 December 2026 20:49.

The place of the mark, a file beside the script in place of the settings of the game.
