# Bug 289 — From graphics to another page, the menu closed there, and no menu of the game opens any more

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** ✅ repaired in the code that goes into 0.4.6, the menu «Графика» calls the freeze with `false`. Seven ways out of the window after the menu, 24 December 2026 13:13 to 13:15, run g3: the stack of menus is 0 each time and the window opens again, [report](../testcases/reports/2026-12-24_komp046_menu_hand.md). No released pack ever had the fault. The file gets its DONE when 0.4.6 is out
**Severity:** S1 for 0.4.6: an ordinary way of a player, and afterwards he can neither save nor quit by the menu. The released 0.4.5 does not have this code, `iso.py plain` is fine there
**Version/build:** Full RU 0.4.5, candidate c7, game 1.512.105.0. The same with the released module of graphics and with the one of 0.4.6 · **When/context:** 2026-12-24 07:41 +03:00 Minsk, seat game045c, runs r8c and r9a
**Goal:** Avoid. However the player leaves the page of graphics and wherever he closes the window, the next menu opens.
**Fixing:** before the transparent settings reach a candidate. The code belongs to the coordinator, `still()` in `view.lua`, branch `feature/transparent-settings`.

## Symptom

- **Expected:** the action of the key opens the settings, the inventory opens by its action.
- **Actual:** the action is accepted, nothing opens. The world runs, the hero stands and looks around, no error in the log of UE4SS.

## Repro

Not reproduced on purpose. What had been done before it:

| Run | Before it |
|---|---|
| r8c, 24 December 04:54 to 05:03 | ten openings in a row did nothing. The hero was dead at 05:01:54, health -2, the game's own screen «Загрузить игру» stood, `r8c/now.webp`. Another case than this bug |
| r9a, 24 December 06:57 to 07:19 | about 25 openings were fine. Then two fights with three creatures while `tgm` was on, `killall` three times, `player.forceav health 60` and `5000`, `tcai` and `tai` off and on, a second `positionworld` to the same place, a free camera, seven dead creatures hidden. Every opening after that did nothing |
| r10b, 24 December 08:49, build 19, public dc5f15b | a fresh game, no fight, no `killall`, no second travel. The page of graphics open and living, `player.forceav health 60`, the world stood 58 ms after the bar had fallen, then `player.forceav health 5000`, quit, `tgm`. From then on nothing opened, eight visits in a row |
| r10c, 24 December 08:59, build 19 | nothing at all but page of graphics, quit, page of the saves, quit |

Run r9b: the same place, the same steps without a fight, about 30 openings, all fine.

The loss of health, the console commands and `tgm`, first taken for the cause, are out.

## Forensics, run r10b, 08:50 to 08:52

- `IsPlayerMenuClosing` of `WBP_ModernMenu_Player` is true. That is no trace of the fault: the blueprint sets it in `UpdatePlayerMenuState` at every closing and clears it in `InitPlayerMenu` at the next opening. Set to false by hand, nothing opened either.
- `InitPlayerMenu` is not reached any more, so the refusal comes before the window, `VPlayerMenuViewModel.bIsVisible` stays false.
- The model of the bar is one, its value whole again, `bIsMenuMode` false.

## Forensics, run r9a, 07:20 to 07:22

- The hero: `IsDead` false, health 73, the state of the controller `Playing`, input not ignored. The world is not paused, no layer in `VFreezeInMenuSubsystem`, `IsMenuVisible` false.
- The contexts of the input are there: Actions, Default, QuickKeys, Combat, Movement, Debug. The time of the world runs at 1.0.
- Without effect: `tcai` and `tai` off again, `wcam stop` once more, the module of the branch anew, the released module anew.
- A new start of the game was the way out, 64 saves equal before and after.

## What stands between the key and the window, read in the game file 1.512.105.0, 24 December 2026 08:55 to 08:59, seat lua046e

Addresses from the start of the exe. [TESTED in part: 24 December 2026 09:00, run r10c, the stack is the cause, 1, 0, 0 written by hand opens the menus again]

1. `VEnhancedAltarPlayerController:OpenOptionsMenuInput_Pressed`, 488EA10, asks the bridge of the input for a permission and writes the state «pressed» into it. The bridge P is the pointer at 92CE6D0. State of an action: the word P + 4 × number, 2 pressed, 4 released. Permission: the byte P + B9 + number, written once when the bridge is made, 459615A, so it cannot get stuck. Numbers: settings 1D, inventory 21, map 23.
2. The old core reads these states in its own frame, 65D74D0, and asks four things before the settings open, 65D91E7 to 65D9248: the key, no menu 414 and no menu 3EF on the screen by 65DE180, the byte +848 of the hero is 0, and his virtual function +360 with 0 says no. The hero of the core is the pointer at 941F708.
3. The manager of the menus of the core is the pointer at 941F808. Its stack of open menus is ten words at +178, empty in the world, 1 while the window is open. The one who opens the window writes into it.

**To compare in a fresh and in a stuck game:** the ten words at +178 and the byte +10 of the manager, the byte +848 of the hero, the words P + 74, P + 84, P + 8C right after a press, the byte P + B8. The first that differs is the cause. Our page closes while the core has gone on in the living world, so the stack is the first suspect.

## Repro, three steps, run r10c, 09:00

1. Open the settings, page of graphics: the world lives behind it.
2. Turn to the sound, or any other page: the module stops the world again.
3. Close the window there. The old core keeps the menu in its stack and refuses every other one.

Closed from the living page everything is well, that is why `visits` and `cases` had no failure: they always went back to graphics first. The loss of health behind the page is the same way, `danger` stops the world by `still()` too.

## Root cause

`view.lua`, `still()`: `s.freeze:Freeze(FName(name), true)` with the names the game had used itself. The first word of the stack of menus in the old core, `[game + 941F808] + 178`, found by lua046e in the executable, is 0 without a menu, 1 while it is open, and stays 4 after such a closing. Written back to 1, 0, 0 by hand the menus open again. Each step alone, `iso.py`, the released module, the window really open:

| By hand | Stack after the quit | |
|---|---|---|
| nothing | 0 | fine |
| camera of the box out and in | 0 | fine |
| layers off, not on again, camera out | 0 | fine |
| layers off and on again with their names and `true` | 4 | stuck, three times of three |
| the same with `false` | 0 | fine, the world stood |
| one layer of our own name, taken off right before the quit | 0 | fine, the world stood |
| their names with `true`, taken off right before the quit | 0 | fine, the world stood |

**What the second argument means, read in the game file on 24 December 2026 at 09:06, seat lua046e.** Its name in the reflection is `bShouldFreezeOblivion`. With `true` the native Freeze, 4958780, first sends the old core a task, 6571D70, and that task lays the number 4 into its stack of menus. UnFreeze with `true`, 4975A70, sends the task that takes the 4 out again. The game itself opens and closes its window in `MenuStateHandler::UpdateMenuState` with `false` in both calls, 47786D3 and 477864A, its window has a 1 of its own in the stack. So our `true` lays a 4 there that nobody ever takes out. The numbers agree with the measured ones, 4 after the closing.

## Every way out, build 19 is red, run r10e, 09:23

`ways.py <run> build19`, a fresh game, nothing before it. The graphics page alive each time, `frozen=false`, the camera of the hero.

| Closed from | Stack after it | |
|---|---|---|
| living graphics | 0 | pass |
| sound | 4 | fail |
| saves | 4 | fail |
| the inventory, turned to by its tab | 4 | fail |
| the map, health lost | not seen | after the inventory the repair of the stack by hand no longer opened the window, so these two and the round with the repaired copy behind them say nothing |

**The repaired copy is green, run r10f, 09:27, a fresh game:** living graphics, sound, saves, inventory, map and health lost, 6 of 6, the stack is 0 after each, the world stands behind the other pages with the camera in the box and runs again after the closing. Inventory and map looked at by eye. The patch is [289_fix.patch](289_fix.patch), `false` in Freeze and UnFreeze, two lines of `mods/KrinikOblivionGraphics/Scripts/view.lua`, from build 19, dc5f15b: `git apply` in the public worktree of `feature/transparent-settings`.

## Fix plan

- [ ] Applied in the branch by the coordinator, then a new build number and `visits`, `cases`, `danger` on it. Proven on a copy, r10f: `false` in `still()`, the smallest change, and it is the game's own way. The old core goes on holding its menu by the 1 of the window. The `true` of `UnFreeze` in the same module asks for a 4 that is not there, `false` is the pair to it, measured has been only `true`. Look that the world stands behind the sound, the inventory and the map, and in V11.
- [ ] `visits` closes from every page, as `testcases/tools/komp_view_ways.py` does. That one was red on build 19, r10e, and green on the copy, r10f.
- [ ] `arms.py` once more: open, still, loss, heal.
- [x] r8c, 04:54, had no such module when its menus stayed shut. Explained by its still of 05:01:54, looked at on 24 December 2026, 09:55, seat game045b: the hero was dead and the screen for loading a game stood, and the old core opens nothing over a menu. The hour of the death is not known, so for the first openings, 04:58, it is the likely reason and not a seen one.

## Links

[Report r9](../testcases/reports/2026-12-24_komp046_r9.md), Found 4 · [report r8](../testcases/reports/2026-12-24_komp045_c7_r8.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-27 13:37 +03:00)

- What was done: The menu «Графика» calls the freeze of the game with `false`, so nothing of ours stays in the stack of menus.
- Where: pack 0.4.6.
- How verified: Seven ways out of the window, the stack is 0 each time and the window opens again, [report](../testcases/reports/2026-12-24_komp046_menu_hand.md). No released pack ever had the fault.
