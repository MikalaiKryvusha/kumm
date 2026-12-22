# Bug 257 — after a quality level is changed, the slider shows a value the game does not use

**Status:** 🔧 fixed in the script, waits for case G7 and G10 to G13 in the game · **Severity:** S2, the level loses its effect at the next visit to Graphics
**Version/build:** candidate 0.4.2 `711e5202f989`, KrinikOblivionGraphics 1.0.0 build 5, Full RU · **When/context:** 2026-12-22 18:56 +03:00, case G7 of [TC_komp042_options](../testcases/TC_komp042_options.md)
**Fixing:** goes into the next candidate of 0.4.2, coordinator, 22 December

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
- Applying the level that is already set changes nothing, else a visit could replace the player's own numbers.

Offline replay: `lua testcases/tools/komp_level257.lua <main.lua> [broken]`, the repro above and ten more checks, 11 broken versions and the script of build 5 fail. **Not seen in the game yet:** what `GetCurrentWidgetValue` returns for a level row, and in which order Cancel takes a level and its sliders back.

TWINS: searched the eleven variables in the quality groups of the inventory of 21 December. Eight belong to a group (grass and shrub density, grass, object, light and shadow distance, sun rays, Nanite), three light values belong to none.

## Links

[Plan 166](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · frames `G7_group.webp`, `G7_applied.webp` in `.work/komp042/_work/runs/o1`
