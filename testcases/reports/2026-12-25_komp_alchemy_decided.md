# Run report · Alchemy by his four answers, beside the code of the game

> **Created:** 2026-12-25 13:24 +03:00 +03:00 · the coordinator of 25 December 2026
> **Parent:** [plan 185](../../../OblivionRemastered/plans/185_epic176_alchemy.md), step 2a · [cases](../TC_komp_alchemy.md) · [the run of 24 December](2026-12-24_komp_alchemy_wrappers.md)
> **Status:** the wrappers give the numbers he chose, with rings as well. No game was started, no line of the module exists

## Work

[Interview 062](../../interviews/interview_062_komp_alchemy.md) decided the mechanic: the chain alone, 10, 20, 40 and 5 points, strength and duration both by the law, a raised Alchemy in every number of a brew. The stand of 24 December was built for both ways of the open questions. It now holds the decided one alone, and rings are new in it.

## Contour

The executable of the installed game, Steam 1.512.105.0, its own machine code in Unicorn. The hero, his class and the raise of a level are stand-ins. The living value of the skill, slot 0x578, is a stand-in too: that the menu gets the raised number there is a matter of the game.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-25 13:24 +03:00 | `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_alchemy_wrappers.py check` | exit 0, 1316 numbers |
| 2 | 2026-12-25 13:24 +03:00 | `… check broken` | exit 0, eleven of eleven spoilt wrappers found |

## Checks

Hygiene: runs 1 and 2, the code of the game in an emulator.
Functional run: NONE, the module is not written. C1 to C10 are the functional run.

| Case | Status | Seen |
|---|---|---|
| P1 to P4 | pass | Restore Health 5 for 11 s, 9 for 20, 16 for 34, 25 for 54, 37 for 79, Invisibility 95, 296, 687 s |
| P5, new | pass | rings of 10, 60, 61, 122 and 549 and a skill damaged by 30 count point for point, the price in gold with them |
| E1, E2, E3 | pass | his points for every bottle, one bottle below 25 |
| E4, new | pass | 20 with a ring of 10 opens the chain. At 100 the means are 1.83, 2.51 and 9.05 bottles with 10, 61 and 549, as the page told him |
| N1, N2, N3 | pass | N3 is new: a ring makes no level dearer |
| W1, W2, Q1 | pass | 206 brews of four herbs from 25 to 100, the page says 202. No fast brew without points |

## Found

None. Four of the spoilt wrappers are new, each forgets the ring in one place, and each is found by its own case.

## Traces

`testcases/tools/komp_alchemy_wrappers.py`, the output is short and stands above.

## Verdict

partial: the numbers hold in the code of the game, a bottle brewed by the module is a matter of the cases C.
