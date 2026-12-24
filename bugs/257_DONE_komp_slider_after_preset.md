# Bug 257 — after a quality level is changed, the slider shows a value the game does not use

> ✅ **DONE, public since pack 0.4.2, KrinikOblivionGraphics build 9.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 fixed in build 9, [passed in the game](../testcases/reports/2026-12-22_komp042_levels_game.md), closes with the release of 0.4.2 · **Severity:** S2, the level loses its effect at the next visit to Graphics
**Version/build:** candidate 0.4.2 `711e5202f989`, KrinikOblivionGraphics 1.0.0 build 5, Full RU · **When/context:** 2026-12-22 18:56 +03:00, case G7 of [TC_komp042_options](../testcases/TC_komp042_options.md)
**Fixing:** done, candidate cd5a8feb0185

## Symptom

The slider and the engine disagree until Graphics is opened again. The player sees 1,15 and gets the grass of the quality level.

## Repro (deterministic)

1. Options, Graphics. Move «Плотность травы» from 0,8 to 1,15.
2. Move «Качество листвы» left, right, right, left (Medium, High, Ultra, High).
3. Apply, leave, open Graphics again.

| Step | Engine `grass.DensityScale` | Slider |
|---|---:|---:|
| slider moved | 1.15 | 1,15 |
| Foliage Medium / High / Ultra / High | 0.4 / 0.8 / 1.0 / 0.8 | 1,15 every time |
| after Apply, and in the world | 0.8 | 1,15 |
| Graphics opened again, nothing touched | 1.15 | 1,15 |

`foliage.DensityScale` moves the same way, its slider stays at 0,8. The settings file keeps 1.15.

**Expected:** the slider shows the value that is in force, or the level leaves the value of the slider alone. **Actual:** the number is wrong until the next visit, and that visit changes the picture without a word.

## Hypotheses

The game sets the variables of a scalability group itself and tells only the row that was clicked. `KrinikOblivionGraphics` reads the engine value only when a slider is drawn or moved (`layout`, `sync`). The sliders of a group would have to be read again after its level changes. Every slider whose variable belongs to a group is concerned: grass and shrub density, grass, object and shadow distance, sun shadow rays.

## Cause

Read from the blueprints of the stock rows on 22 December (`WBP_Modern_Settings_StepsWidget`, `StepsBox`, `SliderWidget`). A click on a level ends in `VModernSettingWidget:ApplyNewValue` of its own row. The game then sets the variables of the group, and no slider row is told. The saved number of the slider stays old and comes back at the next visit. So a player who picks Low gets the dense grass again after the next visit, with no slider ever touched.

## Fix

`follow` and `levelChanged` in `KrinikOblivionGraphics/Scripts/main.lua`: two frames after a level or a preset changed, each of our sliders whose engine value differs calls `ApplyNewValue` with it, the call a drag ends in. The last choice of the player wins, the number, the engine and the saved setting are equal.

- A level outside the track moves the slider to the nearest end: shrubs 0 on Low become 0.1, Nanite 2 on Low becomes 1.5.
- The distance of lights stays at the player's number, 3 by default. It is a feature of the pack, the shadow level of the game would set it to 1.
- Applying the level that is already set is no choice: the numbers of the sliders go back into the engine, as after «Сбросить».

Offline replay: `lua testcases/tools/komp_level257.lua <main.lua> [broken]`, the repro above and ten more checks, 14 broken versions and the scripts of builds 5, 7 and 8 fail. In the game (run r1, 22 December 19:17, build 7): `GetCurrentWidgetValue` returns the level before the change, «Сбросить» takes the level and its sliders back, own numbers survive two visits. **The first version failed on a later visit:** grass 0.2 and shrubs 0.1 instead of 0.4. Rows of pages that were closed before stay in memory without a parent. They answer to a changed variable with the value 0 of their lost row, the slider clamps it to its lower end and writes it into the engine. The trace is in `.work/slider257/trace.py`, five copies of the grass row after four visits. Build 8 uses only rows with a parent, for `layout` as well. In run r2 it failed on the overall preset: `ApplyNewValue` leaves the engine alone when the row already holds the number, so Nanite stayed at 2 on Low, the light distance at 0.9, and at 1 after «Сбросить». Build 9 sets such a variable with the console command that `layout` already used, and a level applied once more puts the numbers of the sliders back. Run r3, build 9: preset to Low and Ultra, one group down, «Сбросить», restart, all equal in engine and label.

[OWNER] 22 December 2026 19:31 Minsk, watching the run: «И почему груповые сводные параметры крутят отдельные ползунковые параметры?» · 19:34, after the answer with both ways: «Ага, по ползункам понял». The choice between the two ways was mine, he did not object: the level moves the sliders. The other way keeps the number of the slider at any level, then Low no longer thins out the grass.

TWINS: searched the eleven variables in the quality groups of the inventory of 21 December. Eight belong to a group (grass and shrub density, grass, object, light and shadow distance, sun rays, Nanite), three light values belong to none.

## Links

[Plan 166](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · frames `G7_group.webp`, `G7_applied.webp` in `.work/komp042/_work/runs/o1`

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: after a change of the level the slider takes the number the engine has.
- Where: public since pack 0.4.2, KrinikOblivionGraphics build 9.
- How verified: G7 and G10 to G13 in [the run of the levels](../testcases/reports/2026-12-22_komp042_levels_game.md), label and engine equal on three visits and after a restart.
