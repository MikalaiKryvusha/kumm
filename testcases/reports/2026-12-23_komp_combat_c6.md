# Test run report — KrinikOblivionCombat, run c6, broken off by the stand

**Created:** 2026-12-23 14:14 +03:00 +03:00 · **Run by:** Claude Opus 5.6, main agent, session eb1c91 · **Version/build:** Steam 1.512.105.0, installed pack 778cfc4772d8, KrinikOblivionCombat 1.0.0 build 3, 36db315a4502

## 1. Work

Cases C4, C6 to C13, C18 of [TC_komp_combat](../TC_komp_combat.md).

## 2. Contour

The installed game, the save at the lake and settings without rays from `.work/combat_src/stand`. REAL WORLD: accumulated — his hero and mods, an earlier save; data and machine — his; path — Play, the hero's own input actions, creatures from the console.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 14:02 +03:00 | `run.py go c6 .work/combat_src/run3 beast spells tools posture rat message again cost` | exit 1 at `again`, 14:11 |
| 2 | 2026-12-23 14:13 +03:00 | the window closed, `stand.py remove` | exit 0, 64 saves verified, both DLLs out |

## 4. Checks

Hygiene: `test_build.py` of 0.4.3 takes the module in, 16 of 16
Functional run: the hero's own shots and spells · read: the lines of the module and of the probe, one still of the screen

| Case | Status | Observation |
|---|---|---|
| C4 the head of a bear | pass | 8 of 8 exactly twice |
| C4 the body of a bear | not reached | every aim at the body ended in the head |
| C4 a miss | pass | no hit, no line |
| C4 an archer's arrow in the hero | not reached | nobody shot |
| C6 touch · over five seconds · fire and frost at once | pass | x2.5 on every effect, 73 → 182.5, 18 → 45 and 45 → 112.5, 22 → 55 and 18 → 45 |
| C7 an area spell | not reached | only the one who saw the hero was hit, x1 |
| C8, C9, C10, C11, C12, C13, C18 | not run | the world stood still from `tools` on |

## 5. Found

- **The staff 000E944B that `tools` gives the hero ends the quest «Посох мага».** Its window pauses the world, every step after it failed: «the posture did not change», «the target still sees the hero», «Load menu is not open». Another staff, and a step that finds a quest window has to close it. EXP-0769.
- No fault of the module.

## 6. Traces

`.work/combat_src/c6.txt`, `.work/combat_src/runs/c6/look1.webp`.

## 7. Verdict

partial: what was reached passes. Play `tools posture rat message again cost` again with another staff, `beast` with an aim at the bear's flank.
