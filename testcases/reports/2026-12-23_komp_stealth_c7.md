# Test run report — KrinikOblivionCombat 4 and KrinikOblivionStealth 1, runs c7 and c7b

**Created:** 2026-12-23 15:41 +03:00 · **Run by:** Claude Opus 5.6, seat helper2, session e59ca89d · **Version/build:** Steam 1.512.105.0, installed pack 0dd01f716b4d, KrinikOblivionCombat 1.0.0 (4) d317dc2881cd, KrinikOblivionStealth 1.0.0 (1) 1f38b73bece5, both of 23 December 15:07:22

## 1. Work

Cases C4, C6 to C13, C18 to C23 of [TC_komp_combat](../TC_komp_combat.md). Basis: the owner's words of 23 December 14:42 to 14:54 in the plan `NEW_combat_mods.md`, «Two modules and one formula».

## 2. Contour

The installed game, both modules in place of the pack's Combat 3, the probe beside them, the save at the lake and settings of `.work/combat_src/stand`. REAL WORLD: accumulated — his hero and mods, an earlier save; data and machine — his; path — Play, the hero's own input actions, targets from the console.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 15:12 +03:00 | `python -B -X utf8 testcases/tools/komp-combat/run.py newer c7 .work/combat_src/run4 beast area tools posture rat attacks message cost again window` | exit 0, 15:20. The hero died of his own reflected spell after `tools`, six steps lost |
| 2 | 2026-12-23 15:21 +03:00 | `python -B -X utf8 testcases/tools/komp-combat/run.py newer c7b .work/combat_src/run4 area flank tools posture rat attacks message clips cost again window` | exit 0, 15:39, 64 saves verified, Combat 3 of the pack back, 36db315a4502 |
| 3 | 2026-12-23 15:39 +03:00 | `more.py check` and `stealth.cjs` over both logs | 4428 lines outside a fight, 0 differ from the game, 0 from the formula |

## 4. Checks

Hygiene: `test_stealth.py`, `test_combat_handlers.py`, `test_combat_places.py`, `test_stand.py`, `test_steps.py` pass
Functional run: the hero's shots, blows, spells and steps in the installed game · read: the lines of both modules and of the probe, the health taken, frames of the films

| Case | Status | Observation |
|---|---|---|
| C4 | pass | a bear's head 9 of 9 exactly twice, a miss changes nothing, three arrows of an archer in the hero without a line of the module. With its rotation held the bear was hit in Spine2_M, Hip_R and Root_M, x1 each. It had turned to the hero in the earlier runs |
| C8 | pass but for one part | staff x2.58 at Sneak 54 and Destruction 100, enchanted sword and healing unchanged. The reflected spell was not caught by the step |
| C9 | pass by the lines, the step is not | every detection line of both runs equals the formula, Sneak 0, 35, 44, 47, 50, 54, 88, 100, 141, 150, 198 and 247. The step itself stood in a leftover fight |
| C11 | pass | head to body 7.984 to 3.992 after both loads, the mirror 0 wrong |
| C13 | measured in part | Stealth 84 000 detection calls and 34 ms in the busiest minute, about 0.01 ms a frame, worst call 0.25 ms. One sneak hit up to 0.66 ms, one line up to 0.63 ms, one arrow up to 0.38 ms, all of run c7b. The first use after the start costs more, run c7 has each once: the line 1.17 ms, detection 0.82 ms, an arrow 0.70 ms, so the frame of the first line is over the 1 ms of all mods. Frame time with and without the modules was not compared |
| C20 | pass | bow at Sneak 96, 43, 40 and 137: x2.97, x2.52, x2.49, x3.24, the hit took the same number |
| C21 | pass but for one part | sword at 84 x2.88, dagger at 31 x6.17. The two-handed sword was not reached |
| C12, C23 | open | the log has six lines such as «Скрытная атака: урон х 2,97!», handed to the game without an error. **Nobody has seen one on the screen yet.** English not run |
| C7 | not reached | twice the area spell counted one target, the other stood 120 units beside it |
| C10, C18, C19 | not reached | the rat had the hero in view in 2 of 411 lines, grass and slope hid him. The two PASS lines of the log are empty, 0 against 0 |
| C15, C16 control, C22, K1 | not run | |

## 5. Found

- None in the modules.
- The stand: `setav health 5000` leaves 186 health, god mode is on now · a fight goes on for 40 to 60 s after the target is gone, steps in it see «nobody sneaks» · `setav sneak` lands elsewhere (5 became 96, 96 became −25), so a step has to read the Sneak it got · the hero kept the claymore of a broken step, the films clip_head and clip_shot show it and are useless, in clip_spell he was seen and the spell got no bonus.

## 6. Traces

`.work/combat_src/c7.txt`, `c7b.txt`, `runs/c7`, `runs/c7b/logs/MSPR.log`.

## 7. Verdict

partial: head shots, attacks from hiding, the formula of detection, loads and cost pass. Open: the line seen on the screen in both languages, an observer who really sees the hero, each module alone, the control without both.
