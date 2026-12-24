# Bug 289 — No menu of the game opens any more, seen twice on the stand after a fight

**Status:** 🔴 OPEN, not looked into by the word of the coordinator, 24 December 2026 07:34 Minsk
**Severity:** S2 as long as only the stand has seen it, both times after console commands a player does not use
**Version/build:** Full RU 0.4.5, candidate c7, game 1.512.105.0. The same with the released module of graphics and with the one of 0.4.6 · **When/context:** 2026-12-24 07:41 +03:00 Minsk, seat game045c, runs r8c and r9a
**Goal:** Achieve. It is known whether a player can come into this state, and what it is.
**Fixing:** when it comes a third time, or a player reports it.

## Symptom

- **Expected:** the action of the key opens the settings, the inventory opens by its action.
- **Actual:** the action is accepted, nothing opens. The world runs, the hero stands and looks around, no error in the log of UE4SS.

## Repro

Not reproduced on purpose. What had been done before it:

| Run | Before it |
|---|---|
| r8c, 24 December 04:54 to 05:03 | the hero died soon after the load, ten openings in a row did nothing. It was laid to the dead hero |
| r9a, 24 December 06:57 to 07:19 | about 25 openings were fine. Then two fights with three creatures while `tgm` was on, `killall` three times, `player.forceav health 60` and `5000`, `tcai` and `tai` off and on, a second `positionworld` to the same place, a free camera, seven dead creatures hidden. Every opening after that did nothing |

Run r9b: the same place, the same steps without a fight, about 30 openings, all fine.

## Forensics, run r9a, 07:20 to 07:22

- The hero: `IsDead` false, health 73, the state of the controller `Playing`, input not ignored. The world is not paused, no layer in `VFreezeInMenuSubsystem`, `IsMenuVisible` false.
- The contexts of the input are there: Actions, Default, QuickKeys, Combat, Movement, Debug. The time of the world runs at 1.0.
- Without effect: `tcai` and `tai` off again, `wcam stop` once more, the module of the branch anew, the released module anew.
- A new start of the game was the way out, 64 saves equal before and after.

## Hypotheses, none checked

1. The old core refuses the menu, for it still counts the hero as fallen or dead, a state `tgm` and `forceav` have confused.
2. A window of the old core waits unseen, a message or a lesson, and every other one stands behind it.

First step when it comes back: ask the old core for its open menu and for the state of the hero before anything else, then a still.

## Links

[Report r9](../testcases/reports/2026-12-24_komp046_r9.md), Found 4 · [report r8](../testcases/reports/2026-12-24_komp045_c7_r8.md)
