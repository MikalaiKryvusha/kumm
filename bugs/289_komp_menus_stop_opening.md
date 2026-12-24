# Bug 289 — No menu of the game opens any more after the hero has lost health behind the page of graphics

**Status:** 🔴 OPEN, seen a second time in the same order on 24 December 2026 08:49 Minsk, so it is looked into. It may be a fault of the transparent settings of 0.4.6 and stands before their release
**Severity:** S1 for 0.4.6 if a player can come into it: he could neither save nor quit by the menu. Not shown yet, both times console commands stood beside it
**Version/build:** Full RU 0.4.5, candidate c7, game 1.512.105.0. The same with the released module of graphics and with the one of 0.4.6 · **When/context:** 2026-12-24 07:41 +03:00 Minsk, seat game045c, runs r8c and r9a
**Goal:** Achieve. It is known whether a player can come into this state, and what it is.
**Fixing:** this session, run r10c, one thing at a time by `arms.py`.

## Symptom

- **Expected:** the action of the key opens the settings, the inventory opens by its action.
- **Actual:** the action is accepted, nothing opens. The world runs, the hero stands and looks around, no error in the log of UE4SS.

## Repro

Not reproduced on purpose. What had been done before it:

| Run | Before it |
|---|---|
| r8c, 24 December 04:54 to 05:03 | the hero died soon after the load, ten openings in a row did nothing. It was laid to the dead hero |
| r9a, 24 December 06:57 to 07:19 | about 25 openings were fine. Then two fights with three creatures while `tgm` was on, `killall` three times, `player.forceav health 60` and `5000`, `tcai` and `tai` off and on, a second `positionworld` to the same place, a free camera, seven dead creatures hidden. Every opening after that did nothing |
| r10b, 24 December 08:49, build 19, public dc5f15b | a fresh game, no fight, no `killall`, no second travel. The page of graphics open and living, `player.forceav health 60`, the world stood 58 ms after the bar had fallen, then `player.forceav health 5000`, quit, `tgm`. From then on nothing opened, eight visits in a row |

Run r9b: the same place, the same steps without a fight, about 30 openings, all fine.

What r9a and r10b have in common: the loss of health behind the living page, a console command behind the page that had come to stand, `tgm` in the moment of closing. The fights, `killall`, the hidden creatures and the travel of r9a are out.

## Forensics, run r10b, 08:50 to 08:52

- `IsPlayerMenuClosing` of `WBP_ModernMenu_Player` is true. That is no trace of the fault: the blueprint sets it in `UpdatePlayerMenuState` at every closing and clears it in `InitPlayerMenu` at the next opening. Set to false by hand, nothing opened either.
- `InitPlayerMenu` is not reached any more, so the refusal comes before the window, `VPlayerMenuViewModel.bIsVisible` stays false.
- The model of the bar is one, its value whole again, `bIsMenuMode` false.

## Forensics, run r9a, 07:20 to 07:22

- The hero: `IsDead` false, health 73, the state of the controller `Playing`, input not ignored. The world is not paused, no layer in `VFreezeInMenuSubsystem`, `IsMenuVisible` false.
- The contexts of the input are there: Actions, Default, QuickKeys, Combat, Movement, Debug. The time of the world runs at 1.0.
- Without effect: `tcai` and `tai` off again, `wcam stop` once more, the module of the branch anew, the released module anew.
- A new start of the game was the way out, 64 saves equal before and after.

## What stands between the key and the window, read in the game file 1.512.105.0, 24 December 2026 08:55 to 09:02, seat lua046e

Addresses from the start of the exe. [NOT-TESTED in the game, the numbers of a stuck game are still to be read]

1. `VEnhancedAltarPlayerController:OpenOptionsMenuInput_Pressed`, 488EA10, asks the bridge of the input for a permission and writes the state «pressed» into it. The bridge P is the pointer at 92CE6D0. State of an action: the word P + 4 × number, 2 pressed, 4 released. Permission: the byte P + B9 + number, written once when the bridge is made, 459615A, so it cannot get stuck. Numbers: settings 1D, inventory 21, map 23.
2. The old core reads these states in its own frame, 65D74D0, and asks four things before the settings open, 65D91E7 to 65D9248: the key, no menu 414 and no menu 3EF on the screen by 65DE180, the byte +848 of the hero is 0, and his virtual function +360 with 0 says no. The hero of the core is the pointer at 941F708.
3. The manager of the menus of the core is the pointer at 941F808. Its stack of open menus is ten words at +178, 1 alone means the world. The one who opens the window writes into it.

**To compare in a fresh and in a stuck game:** the ten words at +178 and the byte +10 of the manager, the byte +848 of the hero, the words P + 74, P + 84, P + 8C right after a press, the byte P + B8. The first that differs is the cause. Our page closes while the core has gone on in the living world, so the stack is the first suspect.

## Hypotheses, none checked

1. The old core refuses the menu, for it still counts the hero as fallen or dead, a state `tgm` and `forceav` have confused.
2. A window of the old core waits unseen, a message or a lesson, and every other one stands behind it.

First step when it comes back: ask the old core for its open menu and for the state of the hero before anything else, then a still.

## Links

[Report r9](../testcases/reports/2026-12-24_komp046_r9.md), Found 4 · [report r8](../testcases/reports/2026-12-24_komp045_c7_r8.md)
