# Run report · Alchemy without an end, the old save, three and four herbs, the way above 100

> **Created:** 2026-12-25 14:31 +03:00 · the coordinator of 25 December 2026, from 14:04
> **Parent:** [plan 185](../../../OblivionRemastered/plans/185_epic176_alchemy.md) · [cases](../TC_komp_alchemy.md) C3 to C10 · [the run before](2026-12-25_komp_brew_module.md)
> **Status:** C3 to C10 hold in the game with the repaired module

## Work

KrinikOblivionHeroLeveling 0.1.0 with the repair of the price of a level, public 1ee820e, SHA-256 of the module 99dee2d25f30, and the plugin with the limit of Alchemy taken off, private 0fd929f. Basis: the four answers of interview 062, plan 185.

## Contour

Full RU 0.4.6 with water by rays, both files put in for the starts `low` and `high` alone and taken out again, test saves, a hidden desktop, Luck 50, one mortar of quality 50. Alchemy is a major skill of this hero.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-25 14:11 to 14:14 +03:00 | `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_brew_rest.py old kumm-coord .work/alchemy047/dll2` | all pass, no module, the save of a hero of 0.4.6 with 100 in the record |
| 2 | 2026-12-25 14:14 to 14:23 +03:00 | the same with `low` | two red cases, both of the stand, see Found |
| 3 | 2026-12-25 14:23 to 14:31 +03:00 | the same with `high` | all pass |
| 4 | 2026-12-25 14:31 to 14:33 +03:00 | the same with `back` | all pass |

## Checks

Hygiene: `komp_alchemy_dll.py` beside the code of the game, 1316 numbers and the new case N4, which was red on the module of run m1357.
Functional run: the window opened, herbs put in, «Создать» pressed, strength, seconds and price read from the page, bottles counted in the bag, points and the need of a level read from the hero.

| Case | Status | Seen |
|---|---|---|
| C3 | pass | every raise asks for the price of the new level, right after the brew and a second later: 20.15 at 21, 100.37 at 54, 290.99 at 101, and so on to 105. In run m1357 it was that of the level before |
| C4 | pass | the save with 100 in the record loads as 99 and 1, eight brews of four herbs give 520 points and a level. Right after the load the need read 281.26, the price of 99, one level behind as expected. After the hood had been put on and off it read 286.11, before any brew |
| C5 | pass | 60 brews from 101 to 105: 109 bottles, the chain says 105.5. 20 brews from 50 to 54: 30, the chain says 26.3. Five brews at 20 to 22: one bottle each |
| C6 | pass | one herb 5 points for a bottle, two 10, three 20, four 40, always for every bottle: 45, 1090, 100, 240 and 520 points |
| C7 | pass | the hood of the druid gives +5 by its enchantment and +5 by an ability, both count: 201 s of invisibility at 50, as at 60. A ring of the game +10: 201 s. On a master the hood brews with 110, 317 s, and taken off with 100, 296 s, nothing stays behind |
| C8 | pass | without the module Invisibility at 50 lasts 164 s as in 0.4.6 |
| C9 | pass | the 20 other skills keep the price of the game, the blades go to 99 and 11. A blow, a spell and the hammer were not tried: their code is not touched, case I3 of the stand |
| C10 | pass | the save of run 3 loads without the module: 99 and 6 stand, the 13 bottles of four herbs are in the bag. Their strength on 0.4.6 was not read |

## Found

- The cause of C3: the script of Simple Uncapped Skills sets the own skill back before it raises the part beyond, the game counts the need in between, [research 201](../../../OblivionRemastered/researches/201_skills_beyond_100.md).
- The game takes one «Создать» in a frame, five asked at once made one brew. A matter of the stand, corrected behind run 2.
- The robe 005FDD of RobesUnlocker does nothing for Alchemy, seen twice. By the records its enchantment AnAppGatherer of Oblivion.esm is one of a weapon, on touch, and four more robes of that mod carry the same one. A small fault for the player, to be written into the card of the mod.

## Traces

`.work/brew_module/rest`: `old1411.out`, `low1414.out`, `high1423.out`, the logs of the module and the stills beside them.

## Verdict

pass for C3 to C10. A film of one brew for the page of 0.4.7 is owed.
