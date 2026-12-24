# Bug 296 — A hero who dies with the shortcut wheel open recovers ten times slower until the game is started anew

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired and seen in the game, 24 December 2026 16:58, [report](../testcases/reports/2026-12-24_komp046_trials.md). The released script kept six numbers at a tenth after a death. The first repair kept the whole world at a tenth when the save was one of the same world, `ClientRestart` stays silent then. The second hears the end of every load too, all seven numbers are back. Step `wheel.py`, `feature/lua-one-thread`, closed with the release of 0.4.6
**Severity:** S2 when it holds in the game: health, magicka and fatigue come back ten times slower, after a second such death a hundred times, nothing on the screen says why
**Version/build:** Slow Motion Shortcut Wheel 0.1.3 of Xorberax, [Nexus 1201](https://www.nexusmods.com/oblivionremastered/mods/1201), the newest one, Full of both languages · **When/context:** 2026-12-24 13:15 +03:00 Minsk, the row 1201 of [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), seat lua046h
**Goal:** Avoid. No number of the game stays changed after the wheel is gone.
**Fixing:** this session, the trial in the next turn in the game. Whether it goes into 0.4.6 `main045g` decides.

## Symptom

- **Steps:** hold the key of the shortcut wheel in a fight, for example to choose a potion. The hero dies. Load a save.
- **Expected:** he recovers as before.
- **Actual, by the script:** six settings of regeneration keep a tenth of their value, and the mod takes them for the game's own ones from then on. Closing the wheel writes the tenth back again.

## Root cause

- `QuickMenuInput_Pressed` slows the world to 0.1 and writes six numbers of `Default__VOblivionInitialSettings`, each as original × 0.1. `QuickMenuInput_Released` writes original × 1.
- `PlayerController:ClientRestart` runs when the hero comes into a world and reads the six numbers again as the originals. The settings are the default object of a class, they outlive a load. With the wheel open at that moment it reads its own tenth.
- The same without a load: any other ClientRestart while the key is held, for example another body for the same controller.

## The repair

`tools/pack050/wheel.py` in `feature/lua-one-thread`, not connected. The script remembers that the numbers are the slowed ones. In ClientRestart it then writes the originals back, before it asks for the cheat manager, and lets the world go at its own speed. Nothing runs while the wheel is closed.

**Hygiene:** `test_wheel.py`, 4 tests: the released script ends wrong in 7 of 13 walks of the model, the repaired one in none, three broken repairs are seen.
**Functional run:** NONE yet. Trial `wheel`, T18 of [the trials](../testcases/TC_komp_trials180.md), once with the released script and once with the new one.

**TWINS:** searched every script under `ue4ss/Mods` for «original», `Default__` and a factor beside a value of the game — found 2 other sites, both safe: the storm of Dynamic Fog Control takes `BlendTime` only while it is 0.25, Magic Skill Leveling Fixed keeps the first reading, `initial[i] or`. The libraries of the loaders were not searched.

## Decisions made without the owner

None.

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: After a death with the wheel open health, magicka and fatigue come back at their own speed.
- Where: pack 0.4.6.
- How verified: The death in the game with the released and with the repaired script, [report](../testcases/reports/2026-12-24_komp046_trials.md).
