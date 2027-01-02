# Bug 303 — The mark of the first start outlives the numbers it stands for

> ✅ **DONE, pack 0.5.0.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 2026-12-24 22:48 +03:00 +03:00 Minsk · seat care047b, found by the judge pass over the works of 24 December, [report](../testcases/reports/2026-12-24_judge_outside_046.md), finding 1
> **Parent:** [bug 301](301_DONE_komp_reset_slider_forgets.md), its case L5 moved here · [plan 182](../../OblivionRemastered/plans/182_komp047.md), pack 0.4.7

**Status:** 🔧 the repair is public in pack 0.5.0. C1 and C2 pass in the model. [Full RU d13](../testcases/reports/2026-12-28_coord35.md#first-start-and-a-reset) passed the lost exit save scenario and C4 in the game. A real interrupted process was not tested.
**Severity:** S3 by its reach, a wrong picture and no harm to a save, but it stays until the player changes a level of quality
**Version/build:** KrinikOblivionGraphics build 31 and 32, pack 0.4.6. Packs 0.4.2 to 0.4.5 do not have it, they set the numbers anew at every start, that was bug 301
**Fixing:** by graphics047b together with L5, branch `feature/transparent-settings`, before 0.4.7

**Goal:** Avoid. No state in which the module believes that the numbers of the quality levels were set and the game does not have them.
**Done when** the model has a first start that breaks off before the game has saved, build 32 is red in it, the repair is green, and one run in the game shows the same.

## Way A, the first game ends in a crash

- **Steps:** a new player, quality levels on Ultra, Low or Medium · the pack is installed · the first game after it crashes or is ended by the task manager, before «Применить изменения» was pressed · start the game again.
- **Expected:** the sliders of the pack hold the numbers of his level.
- **Actual, by the code and the files of the runs:** all sliders hold the numbers of High, on Low that is heavier than it should be, on Ultra poorer. Who comes from 0.4.5 has the seven older numbers in his file already, only «Тени от фонарей» can go this way.
- **The way out for the player:** change the level of quality once and apply it.

## Way B, the pack is removed and installed again, case L5

A player removes the pack, plays without it and installs it once more. The game has thrown the numbers of our sliders away meanwhile, the mark says they were set. Found by build046k in the files on 24 December, not looked at in the game.

## Evidence

`adoptLevels` in `main.lua` writes the mark `levels.txt` at once. The numbers go into the map `SavedSettings` by `AddOrUpdateSettingsToSave`, that changes the memory only, game map, «Write one value». Until build 30 the mark lay in the same map and went to the disk together with them.

When the game writes `Save_Settings.sav`, from the runs in `.work/mods045/runs` that ended with a code other than 0:

| Run | The file was written | The script had set its numbers | The game went on until |
|---|---|---|---|
| r1 | 00:27:08.304 | 00:27:08.706 | 00:38:57 |
| r8a | 04:21:46.285 | 04:21:46.934 | 04:38:17 |
| r8d | 05:03:48.737 | 05:03:49.187 | 05:05:45 |
| c1en | 20:22:03.878 | 20:22:04.267 | 20:22:41 |

So the game writes the file right before the first call of the script and not again by itself. In five more runs of this kind, g1, g2, g3, g10 and r8b, it was written later. In ordinary runs it is written at the exit, l3b and l3c.

**Not observed:** the loss itself. In these four runs the script had 0 numbers to set.

## Repair

The design of graphics047 in bug 301, L5, closes both ways: the file keeps the numbers beside the mark, one line «name value level» for each slider. At the start a number that stands on the default of its table and has another one in the file comes back. Condition for way A: these lines are written together with the mark, in the first start already, not at the first visit of the page.

- GAP named by graphics047: a player of 0.4.6 has a file with the mark alone, he gets nothing back.

## Cases

- [x] C1, model `testcases/tools/komp_first272.lua`: first start on Low, the map is dropped before a save, second start. Build 32 is red, the repair green.
- [x] C2, the same for a removal and a new installation, way B.
- [ ] C3, game: levels on Low, no `levels.txt`, start into the world, end the process by its number, start again: the numbers of Low in row, file and engine.
  - [x] C3 alternative: start with no levels file and actual default slider values at Low. Retain the first file before Continue. Discard the exit settings and load the old settings with that file. All ten level-dependent values agreed in the menu, engine and file. Keep the original interruption case separate. Never kill the owner's running game to claim it.
- [x] C4, neighbour: native reset on a slider stays reset over two restarts, L2 of bug 301. Lamp shadows stayed at 4 under Ultra, including after opening and closing Graphics. See the [run](../testcases/reports/2026-12-28_coord35.md#first-start-and-a-reset). Physical R was not injected.

## Decisions made without the owner

It waits for 0.4.7, main045l, 24 December 2026 22:46. He tells Nikolai together with the link to the release.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the file keeps the numbers beside the mark and gives them back.
- Where: pack 0.5.0.
- How verified: a lost exit save in the game, [Full RU d13](../testcases/reports/2026-12-28_coord35.md#first-start-and-a-reset), two cases in the model.
- Not covered: a process killed between the two steps.
