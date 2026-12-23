# Test run report — the line of the sneak attack on the screen, runs c8, c9 and c9en

**Created:** 2026-12-23 16:28 +03:00 · **Run by:** Claude Opus 5.6, seat helper4, session 744f959b · **Version/build:** Steam 1.512.105.0, installed pack 0dd01f716b4d, KrinikOblivionCombat 1.0.0 (4) d317dc2881cd, KrinikOblivionStealth 1.0.0 (1) 1f38b73bece5, the files of candidate 0.4.3

## 1. Work

Cases C12, C14 and C23 of [TC_komp_combat](../TC_komp_combat.md) and three films for the release notes. Basis: requirement R9 there and the sentence of the guide «Множитель появляется на экране».

## 2. Contour

The installed game, both modules in place of the pack's Combat 3, the probe beside them, the save at the lake and settings of `.work/combat_src/stand`. REAL WORLD: accumulated — his hero and mods, an earlier save; data and machine — his; path — Play, the hero's own input actions, targets from the console.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 15:55 +03:00 | `python -B -X utf8 testcases/tools/komp-combat/run.py newer c8 .work/combat_src/run4 message clips` | exit 0, 16:01. `message` broke: the hero fell from a rock behind the target, it heard him and fought |
| 2 | 2026-12-23 16:19 +03:00 | `python -B -X utf8 testcases/tools/komp-combat/run.py newer c9 .work/combat_src/run4 lake message clips` | exit 0, 16:26, 64 saves verified, Combat 3 of the pack back, 36db315a4502 |
| 3 | 2026-12-23 16:26 +03:00 | `python -B -X utf8 testcases/tools/komp-combat/run.py english c9en .work/combat_src/run4 lake message` | exit 0, 16:30, 64 saves verified, Combat 3 of the pack back |
| 4 | 2026-12-23 16:28 +03:00 | `more.py check` over the logs of c8 and c9 | 640 lines outside a fight, 0 differ from the formula |

## 4. Checks

Hygiene: `test_steps.py` passes
Functional run: hidden spells and shots of the hero by day at the lake · read: the films frame by frame, two a second, and the lines of the module

| Case | Status | Observation |
|---|---|---|
| C12, C23 Russian | pass | on the screen, top left, one line for about 1.5 to 2.5 s: «Скрытная атака: урон х 2,58!» at Sneak 50 for a spell and for a shot, «урон х 2,97!» at 96, «урон х 3!» at 100. The whole number comes from the game, the module stays silent then. Never two lines |
| C12, C23 English | pass | on the screen, one line each time: «Sneak attack for 2.58x damage!» for a spell and for a shot at Sneak 50, «Sneak attack for 3x damage!» at 100 from the game |
| C14 a steel helmet | pass | the arrow stays in the face under an open steel helmet, seen from 1.2 m in run c8 |
| Films of the notes | not usable | the lake and the snowy mountains are right, but the targets of the steps before stand in the picture |

## 5. Found

- None in the modules.
- The stand: `AWAY` answered «1 moved away» five times and all five stood in the next films. It counted who was asked and not who went. It hides them now and says what the teleport answered, not yet seen in the game.

## 6. Traces

`.work/combat_src/c8.txt`, `c9.txt`, `c9en.txt`, `runs/c9/message_*.mp4`, the lines in one picture each, `.work/combat_src/t/lines_ru.webp` and `lines_en_all.webp`.

## 7. Verdict

partial: the line passes on the screen in both languages, the sentence of the guide «Множитель появляется на экране» holds. Open: the films of the notes.
