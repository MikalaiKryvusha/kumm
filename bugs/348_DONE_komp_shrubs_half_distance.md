# Bug 348 · A part of the shrubs keeps a distance the slider only passed through

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d59 and seen in the game, closed with the release · **Severity:** S2 by the audit, the promised distance stays wrong until the slider moves again or the world is loaded, and nobody is told
**Build:** KrinikOblivionGraphics, plants.lua since 05bcb34, every Full pack from 0.5.0 to d58, both languages. Fixed Vanilla does not have this module · **Found:** 2 January 2027, 07:57 Minsk, by audit77, round eight
**Fixing:** this session, coordinator 74
**Fix accepted when (observable):** «Дальность кустов» pulled away and back within the rest of the hand, while a pass is at work, leaves every group of plants on the number the slider shows

## Symptom

The slider rests on 2, a pass goes over the world. One step away and back within 200 ms: a part of the groups, 463 of 800 in the model, stands on the number in between for good.

## Root cause

The pass laid `factor`, the place of the slider at this very moment. Back on 2 `Plants.set` sees `factor == laid` and starts nothing, so nobody comes back to the groups that were laid by the way. `arrive` and `coming` looked at `factor` too: a cell that begins to play while the hand stands on 1 for a moment was left with the distance of the game.

## The fix

One number for one pass: the pass, `arrive` and `coming` go by `laid`. `factor` is the wish alone and becomes `laid` when the hand has rested.

Tests: testcases/tools/komp_plants182.lua, the new case «away and back» with a holder that comes in between, 21 broken copies refused, two of them new. The reproductions of the auditor, .work/audit77/plants77.lua, one_step.lua and arrive77.lua, find nothing any more.

- [x] seen in the game, [Full RU d59](../testcases/reports/2027-01-02_coord74.md#shrubs), 1112 groups of 1112

TWINS: searched `RetriggerableExecuteInGameThreadWithDelay` in github/mods, 2 January 07:59 — 5 other places. Grass (`sow`) and the wheel of the camera (`store`) keep one pending number and compare with the row itself, menu.lua 478 only takes a picture back. None of them goes over many things with a number that can move.

## Decisions made without the owner

None.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: every shrub gets the distance the slider stands at.
- Where: pack 0.6.0.
- How verified: 1112 groups of 1112, [Full RU d59](../testcases/reports/2027-01-02_coord74.md#shrubs). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
