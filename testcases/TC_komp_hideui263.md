# Test cases: Delete hides the interface

**Created:** 2026-12-22 20:51 +03:00 Minsk · **Under test:** KrinikOblivionHideUI in place of HideUI, pack 0.4.2 Full · **Run by:** the coordinator
**Results:** [report of 22 December](reports/2026-12-22_komp_hideui263.md)
**Test basis:** [bug 263](../bugs/263_DONE_komp_hideui_delete.md), the README line «Press Delete to hide the interface for a screenshot and press it again to bring it back».
**Tools:** `testcases/tools/komp-hideui/stand.py` for the trial on the development build, `cases.py` for the steps, `komp_run.ps1 -Who kumm-coordinator` for the guarded run.

One language is enough, the mod shows no text ([OWNER] 22 December 2026 20:33, [coverage](TC_komp042_options.md)).

## Choice of the route, before the mod

| # | Case | Expected if the route is good | Result |
|---|---|---|---|
| R1 | Interface visible: use a person and a door | Dialogue opens, the door leads out. The stand works | not run |
| R2 | `VAltarHud:ToggleHUDVisibility()`, then a person and a door | As R1 | dropped, the owner chose our own mod at 20:54 |
| R3 | `VUIStateSubsystem:SetGlobalVisibility(false)`, then a door | The interface stays hidden behind the door | dropped as well. The game's own writes were seen in H5 |
| R4 | `GameStack` opacity 0, then a person and a door | As R1, the interface stays hidden behind the door | pass, H4 and H5 |

## The mod

| # | Case | Expected | Result |
|---|---|---|---|
| H1 smoke | Delete in the world, first person | Compass, bars, reticle, effects and frame counter are gone, no cursor on the screen | pass |
| H2 smoke | Delete again | The same interface as before H1 | pass |
| H3 | Both transitions once more, then two presses 0.1 s apart | Each press changes the state once | pass |
| H4 | Hidden, use a person | The dialogue is complete and has a cursor. After it the interface is still hidden | pass |
| H5 | Hidden, go through a door | No stall. The interface is still hidden, one press brings it back | pass |
| H6 | Hidden, open the inventory and the pause menu, press Delete there | The menus are complete and have a cursor. Delete changes nothing there | pass after a change of the guard |
| H7 | Third person, weapon drawn, then a bow | As H1 and H2 | pass |
| H8 | Hidden, load a save | One or two presses reach both states, the log tells which | pass, one press |
| H9 | Frame counter switched off in the settings, both presses | The counter never appears | pass |
| H10 | Cost | One call per press, its time in the log. No line without a press | pass, 0 to 1 ms |
| H11 control | The same run without the mod: the old HideUI | Delete changes nothing, error in UE4SS.log. Seen on 22 December, 20:34 | fail, as reported |

## Neighbours

| # | Case | Expected | Result |
|---|---|---|---|
| N1 | The frame counter of KrinikOblivionTweaks after two presses | Place, font and number as before | pass |
| N2 | Delete in the name field of a new spell or in the console | The field gets the key, the interface stays as it is | blocked, the console did not open. The guard is covered by H6 |
| N3 | UE4SS.log of the whole run | One start line of the mod, no error, HideUI does not start | pass |

Not covered: a gamepad, it has no Delete key. Other resolutions, the mod changes no size.
