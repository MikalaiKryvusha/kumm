# Bug 295 — A number typed into the field of our sliders stands in the row and changes nothing

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in `feature/transparent-settings`, KrinikOblivionGraphics build 25, seen in the game with a real keyboard, waits for the release of 0.4.6
**Severity:** S2, the row shows one number and the world has another
**Version/build:** every pack with the numeric sliders, 0.4.2 to 0.4.5, both languages · **When/context:** 24 December 2026 12:47 +03:00 Minsk, seat main045g, run g1, the hand test of the menu «Графика», case M18
**Goal:** Achieve. A typed number does what the same number on the handle does.
**Fixing:** this session

## Symptom

- **Expected:** a click on the number of «Плотность травы», 1.4, Enter: the meadow gets thicker, the handle moves, R and the arrows work.
- **Actual:** the row says 1.4, the handle stays at 0.8, the engine keeps 0.80. R and the arrows write letters into the field. With a comma, the sign the Russian game writes itself, the number is thrown away.

## Repro

The page of graphics of 0.4.5, the row of the grass, a click on 0,8, `1.4`, Enter. `komp_menu_hand.py <run> typed` does it with real keys.

## Root cause

Read from the blueprints of 1.512.105.0, the names stand in the [game map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md). The game made its sliders for whole numbers. `OnNumberChanged` writes the number into the record of the slider, `SyncSlider` moves the handle only when the whole part has changed, and only the handle reaches the engine. From 0.8 to 1.4 nothing moves. The field asks `IsNumeric`, a comma is no number there. After Enter the field keeps the keys.

## Fix

`main.lua`: at `OnNumberChanged` the module brings the number to the steps of the track and gives it to the row by the game's own `ApplyNewValue`, then `StopEditText()`. A number with a comma is read from the field itself while the player types. The frame limit has whole numbers and stays with the game.

The game fell at the first typed number of an earlier try, 12:51:10. That was the restart of the module inside the running game and not this repair, see the game map, `RestartMod`.

## Tests

- Hygiene: `lua testcases/tools/komp_sow166.lua <main.lua> [broken]`, typed numbers with the same and another whole part, beside the steps, beyond the track, with a comma, letters, an earlier comma. Three broken copies are caught.
- Functional run: 24 December 2026 12:59 and 13:02, run g2, the game in front, real keys on a Russian layout, on the page and in the menu: `1.4`, `1,4` and `0,6` reach the engine, an arrow after them makes one step, R gives 0.80. [Report](../testcases/reports/2026-12-24_komp046_menu_hand.md).
- TWINS: searched the sliders of the pack, all of them go through the same handler. The sliders of the game itself have whole numbers. The creation of a character uses the same field with whole numbers, not touched.

## Decisions made without the owner

The repair goes into the page as well, not only into the menu: it is the same row. Nothing changes in its look.

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: A number typed with a fraction reaches the world as it was typed.
- Where: pack 0.4.6.
- How verified: A real keyboard in the game, [report](../testcases/reports/2026-12-24_komp046_menu_hand.md).
