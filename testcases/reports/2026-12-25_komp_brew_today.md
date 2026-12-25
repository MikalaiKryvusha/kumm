# Run report · the first brews in the game, before the module of Alchemy

> **Created:** 2026-12-25 13:45 +03:00 +03:00 · the coordinator of 25 December 2026
> **Parent:** [plan 185](../../../OblivionRemastered/plans/185_epic176_alchemy.md) · [cases](../TC_komp_alchemy.md) A3, A4, B3, B5, B6
> **Status:** price, points and the end at 100 are seen in the game. Strength, seconds, bottles and the ring are open, the stand read them in the wrong place

## Work

What a brew gives today, so that the module has something to be compared with.

## Contour

Nikolai's own Full RU 0.4.6 with water by rays, nothing of it changed, the test save, a hidden desktop. Luck 50, the mortar of an expert, quality 50, no other tool.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-25 13:40 to 13:45 +03:00 | `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_brew201.py guest kumm-coord` | RESULT FAILED, 13 lines pass, the game left by itself |

## Checks

Hygiene: none beside the run.
Functional run: window opened by the mortar, two herbs put in, «Создать» pressed by the view model, seven brews at 50 and 100, price and points read.

| Case | Status | Seen |
|---|---|---|
| Price | pass | 28 gold at 50, 50 gold at 100, as counted |
| Points | pass | one brew at 50 brings 5 points, twice |
| A4 | pass | five brews at 100 bring no point, 15.0 before and after |
| A3, B5, B6, strength and seconds | blocked | the stand asked `VAlchemyMenuViewModel:GetCurrentItemEffects`, that list stays empty |
| Bottles | blocked | the bag did not open: a window stood in front, `IsFreezing` stayed true after the exit |
| B3 | blocked | the same two reasons. No word about the ring follows from this run |

## Found

- The lines of the potion lie in `VAddedEffectsListViewModel:GetModernAddedItemEffectsList`, of the widget `Alchemy_Effects_List` in `WBP_ModernMenu_AlchemyMenu_C`: name, magnitude and duration as whole numbers. Read from the blueprint by mods-own. The stand is corrected.
- On the still the window of repair stands over that of alchemy, with its hammer and its footer. What opens it is not known. The stand now asks it to go.

## Traces

`.work/brew201/b1340.out`, `.work/brew201/runs/b1340`.

## Verdict

partial: price, points and the end at 100 hold, the rest waits for the corrected stand.
