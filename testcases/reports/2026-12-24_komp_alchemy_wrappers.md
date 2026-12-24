# Run report · the changes of Alchemy beside the code of the game, before the module

> **Created:** 2026-12-24 22:50 +03:00 · seat alchemy047b, session 39f3694b
> **Parent:** [plan 185](../../../OblivionRemastered/plans/185_epic176_alchemy.md), step 3 · [cases](../TC_komp_alchemy.md), «The wrappers before the module»
> **Status:** all wrappers give the numbers they have to give, fast brewing above 100 lost points and does not any more. No game was started, no line of the module exists

## Work

Plan 185 names the places where the module will change the game. Before any code of it the places themselves are tried: do the wrappers get what they need there, do the numbers of the page that lies with Nikolai come out of the menu of the game, are the bottles that are paid those that are given.

## Contour

The executable of the installed game, Steam 1.512.105.0, read from the disk, its own machine code in Unicorn 2.1.4 at its own addresses, settings of Full 0.4.6. The hero, his class and the raise of a level are stand-ins by what research 201 has read. His four answers are open, so both ways of the duration are built, and the bottles go by his chain, answer A of the page.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-24 22:47 +03:00, again 22:49 | `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_alchemy_wrappers.py check` | exit 0, 1394 numbers, 5 s |
| 2 | 2026-12-24 22:47 +03:00 | `… check broken` | exit 0, six of six spoilt wrappers found |
| 3 | 2026-12-24 22:47 +03:00 | `… quick` | points are lost at three brews a second and faster |
| 4 | 2026-12-24 22:57 +03:00, with the skill set back before a brew | `… check` | exit 0, 1694 numbers |
| 5 | 2026-12-24 22:59 +03:00 | `… check broken` | exit 0, seven of seven spoilt wrappers found, the new one by Q1 |
| 6 | 2026-12-24 22:59 +03:00 | `… quick`, twelve runs for each pace | the numbers of «Found» |

## Checks

Hygiene: runs 1 to 6, the code of the game in an emulator. Seven broken variants, each found by the case that names its fault.
Functional run: NONE, the game was not started. The cases C1 to C10 are the functional run, they want the module.

| Case | Status | Seen |
|---|---|---|
| P1 | pass | the page: Restore Health 5, 9, 16, 25, 37 for 34 s, or 5 for 11 to 37 for 79, Invisibility 95, 296, 687 s |
| P2, P3, P4 | pass | every effect of a herb, six heroes, both answers. At 100 with Luck 50 nothing changes against today |
| E1, E2, E3 | pass | 5, 10, 20, 40 for every bottle, the window counts the bottles the bag gets |
| N1, N2 | pass | a level at 200 asks for the price of 200, the 20 other skills as before |
| W1, W2 | pass | 205 brews of four herbs from 25 to 100, the page says 202 |
| Q1 | fail in run 3, pass in run 4 | see below |

## Found

- **The price of a level sits better one call earlier.** 68A2CF0 is told neither the skill nor the hero, 65AEF60 in front of it is told both. Plan 185, row 6, is corrected.
- **The place of the experience does not know the menu.** The herbs are counted there, so 26 bytes are written anew instead of one call. Row 5 is corrected.
- ⚠️ **Fast brewing above 100 loses points.** After a raise the own skill stands at 100 until the script of Simple Uncapped Skills sets it back, up to half a second, and the game gives nothing in that time. Of 300 brews 18 are lost on the mean at three a second, from 12 to 25, and 34 at five a second, none at two. ✏️ The first writing said 13, one run with one throw of the dice, the same pace gave 7 the next time. Repaired on the stand: the wrapper sets the skill back itself before a brew, no brew is lost at any of the three paces.
- Luck counts as plan 185 says: with Luck 100 a skill of 100 brews like one of 120, so such a hero gets a better potion than today at once.

## Traces

`testcases/tools/komp_alchemy_wrappers.py`, the output is short and stands above.

## Verdict

partial: the places and the numbers hold in the code of the game, a bottle brewed by the module is a matter of the cases C.
