# Run report · what Alchemy counts with today, read in the code and in the running game

> **Created:** 2026-12-24 22:18 +03:00 · seat alchemy047, session 611b1a5f
> **Parent:** [cases of Alchemy](../TC_komp_alchemy.md) · [epic 176](../../../OblivionRemastered/plans/176_EPIC_skills_without_end.md) · [research 201](../../../OblivionRemastered/researches/201_skills_beyond_100.md)
> **Status:** 22 numbers of the running game agree with the files, the formula of a potion agrees with the code of the game. No potion was brewed

## Work

The three questions to Nikolai need numbers that are true: strength and duration of a potion, the bottles of today, the brews for a level, what a save keeps. The basis is the executable, the plugins of the pack and one open game. Cases B1, B2, B4 and the save half of A6.

## Contour

Full RU 0.4.6, candidate c2, Steam 1.512.105.0, run b32uc of the seat game046l with the script of graphics of build 32 over it. The hero has Alchemy 35, no elixir. The game was read from outside, nothing was written, no key was pressed. The files are those of the same installation.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-24 22:14 +03:00, by game046l | `python -B -X utf8 testcases/tools/komp_alchemy_numbers.py` | exit 0, 22 of 22, «all as in the files» |
| 2 | 2026-12-24 22:14 to 22:17 +03:00 | `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_alchemy_model.py check` | exit 0, 47 effects of herbs, 9870 numbers, worst difference 1.5e-07 |
| 3 | the same | `… komp_alchemy_model.py check broken` | exit 1, as it has to: the settings of the vanilla game in the code, those of the pack in the formula |
| 4 | the same | `… komp_alchemy_model.py talk` and `table` | the tables of [plan 185](../../../OblivionRemastered/plans/185_epic176_alchemy.md) |
| 5 | 2026-12-24 22:12 +03:00 | `python -B -X utf8 testcases/tools/komp_save_globals.py <quicksave.sav> SkillMax GameHour TimeScale` | 1088 globals in the save, 1088 named, `SkillMaxAlchemy` 100 among them |

## Checks

Hygiene: runs 2 and 3, the routines of the game file run in Unicorn, only `powf` is ours. Run 5 believes its reading only when four of five pairs are globals of the plugins, all were.
Functional run: run 1, the open game with a loaded hero, 22 numbers read in its memory. What a player sees of them was not looked at.

| Case | Status | Seen |
|---|---|---|
| B1 numbers of the running game | pass | 14 settings of the old core and 8 numbers of the class VOblivionInitialSettings are those of the files |
| B2 the chance of a second bottle | pass, and our records were wrong | 25, 25, 100 and 100 %, the numbers of the game itself. Mod 3776 with 10, 20, 30 and 40 % is in no pack |
| B4 formula of strength and duration | pass | three kinds of effects, research 201 |
| A6, the save | half | a save keeps all globals, so 32767 in the plugin does not reach a hero on his way. That the load puts the number back was not seen in the game |

## Found

- 🔴 **Epic 176 told Nikolai 10, 20, 30 and 40 % for the second bottle.** The game gives a master two bottles every time. His chain gives 1.72 at 100, so between 75 and about 125 it is fewer bottles than today. He has to hear this before the code.
- **A side effect of two mods, for epic 180:** Better Enchanting lowers `fMagicDurMagBaseCostMult` from 0.1 to 0.0095 for its enchantments. Effects without a strength divide by it alone, so a potion of invisibility of a master lasts 296 s and not 28, a poison of paralysis 25 s and not 2.4, with a mortar of 50. Read and counted, not seen on a brewed bottle, case B5.

## Traces

`.work/alchemy047/live1.txt`, the output of run 1. The stands are in `testcases/tools`: `komp_alchemy_numbers.py`, `komp_alchemy_model.py`, `komp_alchemy_effects.py`, `komp_save_globals.py`.

## Verdict

pass for the numbers and the formula, partial for the whole: a bottle brewed in the game is case A3 and B5.
