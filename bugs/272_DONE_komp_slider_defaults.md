# 272 · The first start with sliders overrides the player's quality levels

**Status:** ✅ DONE · Severity S2 · found 2026-12-22 21:15 Minsk by the independent review of pack 0.4.2, before any release
**Parent:** [epic 169](../../OblivionRemastered/plans/169_DONE_EPIC_komp042.md) · **Neighbour:** [bug 257](257_DONE_komp_slider_after_preset.md)
**Fixed in:** KrinikOblivionGraphics build 11, public 49ded4c

[OWNER] 21:26 «Релиз делаем». The repair goes in first, because players on Low would lose frames right after the update.

## Symptom

A player updates from 0.4.1 with the levels on Low. After the first start of 0.4.2 grass density is 0.8 and not 0.4, object distance 0.8 and not 0.2, shadow distance 1 and not 0.6, sun rays 16 and not 4. The game saves these numbers. On Ultra the picture gets poorer (grass, shrubs, objects 0.8, Nanite 1.5). The notes promise the opposite. Nikolai's levels (2, 2, 2, 3) equal the defaults, so no earlier run could show it.

## Cause

The settings table has one default per slider, the number of the High level. `AltarGameUserSetting` adds a missing key with that default at the start and applies all saved settings in order: first the quality groups, then the sliders. Observed in run low1: at the script's start there is no settings object, on the first tick of the game thread (1.4 s) all 88 settings are there, `Altar.GraphicsOptions.FoliageQuality` 0 beside `grass.DensityScale` 0.80, and the engine holds 0.80.

## Repair

On the first tick `adoptLevels()` gives every slider that still holds its default the number of the player's level, through the game's own `AddOrUpdateSettingsToSave` and one `ApplyAltarCVARSettings(false)` (1 ms). A mark, `KrinikOblivionGraphics.Levels`, lies among the saved settings and goes to the disk with them. Numbers per level measured in the game, `.work/hideui/levels.txt`. A player who starts the game for the first time has no levels yet, then the first world decides.

## Checks

- Offline: `lua testcases/tools/komp_first272.lua <main.lua> broken`, four levels, own numbers, second start, very first start, eight broken copies caught. `komp_level257.lua` and `komp_numeric258.lua` still pass.
- In the game, run low2, 21:29, the settings of run e2 with all levels on 0 and no slider keys: «sliders set from the quality levels: 6», engine 0.40, 0.10, 0.20, 1.50, 0.60, 4 and light distance 3. Run low1 without the repair: 0.80, 0.80, 0.80, 1.50, 1.00, 16.
- The mark reached the settings file at the exit of run low1.
- In the game, run fresh15, 21:32, candidate 7c3aec8f4fc7 without any settings file: the game chose Ultra for all groups, «sliders set from the quality levels: 4», engine and saved settings 1.00, 1.00, 1.00, 16, 1.00. [Report](../testcases/reports/2026-12-22_komp042_final.md).
- Not run in the game: Medium. The replay covers it.

`TWINS:` searched the table of the pack for other controls with one default for all levels: found the seven repaired here. The three lighting controls and the light distance belong to the pack and are the same on every level by design.

## Open, from the same review

- Reset can lose an own number that equals the number of the level just chosen (`follow`, needs an exact coincidence). Not in 0.4.2.
- `verify()` of build.py accepts a pack with swapped language tables, an emptied Lua module or a wrong DLL. The candidate was checked by hand and is right. Repair before the next build.

## Decisions made without the owner

Shrubs 0 and Nanite 2 of the Low level lie outside the tracks. The nearest end stands for them, as already in bug 257.
