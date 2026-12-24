# Test run report — the menu «Графика» by a real hand, and the cases M6, M12 to M20

**Created:** 2026-12-24 13:15 +03:00 Minsk · **Run by:** seat main045g, session 1a4bb154, Claude Opus 5.6 ·
**Version/build:** Full 0.4.5 c7, recipe 10c362959677, with the settings package of the menu and KrinikOblivionGraphics build 25 of `feature/transparent-settings`, public 228e0c4, private 01e36a7

## 1. Work

The separate menu against [its cases](../TC_komp_menu166.md), what the [first start](2026-12-24_komp046_menu.md) had left open, and his decisions of 12:19, 13:00 and 13:03: the button works at any moment, no word about enemies, the row is called «Настроить в игре».

## 2. Contour

The installed game, 3840 x 2160, a meadow near Skingrad, 13 o'clock. Runs g1 and g2: the game in front, a real mouse, a real keyboard on a Russian layout, a virtual Xbox gamepad. Runs from g3: the hidden desktop, events and actions of the game.

REAL WORLD: accumulated — one save of the stand, not his save; data and machine — his machine; path — the button by mouse and gamepad, the way he will walk.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| g1 | 12:34 to 12:51 | `bash .work/m166/front.sh g1`, then `komp_menu166.py reset`, `komp_menu_hand.py mouse arrows keys typed reset wheel` | R explained and repaired, bug 295 found, the game fell at 12:51:10, see Found |
| g2 | 12:53 to 13:07 | `bash .work/m166/front.sh g2`, `komp_menu_hand.py typed reset`, `pad`, `wheel focus_ escape` | 7, 9 and 9 pass, the game fell at 13:07:57 after a restart of the module |
| g3 | 13:09 | `bash .work/m166/run2.sh g3 ru`, `m.sh g3 keys early ways fight reset` | below |

## 4. Checks

Hygiene: `komp_menu166.lua` 988 checks and 12 broken copies · `komp_sow166.lua` and 18 broken copies · `komp_level257.lua`, `komp_numeric258.lua`, `komp_first272.lua` on the same script
Functional run: below, on the installed game, read as numbers of the widgets, the engine, the freeze, the camera, the stack of menus, and as stills

| Case | Status | Observation |
|---|---|---|
| M6 | pass | R gives 0.80 in the row and in the engine, also in the frame of a step |
| M18 mouse | pass | the button, the handle held, pulled, let go beside the row, both arrows, a second click after 2 s |
| M18 keys | pass | one step, the key held down, the row above, R, Escape while the row is alone, Escape to the page, the next one asks about the changes as always |
| M18 typed | pass | 1.4 and 0,6, an arrow after them. Bug 295 |
| M18 wheel, focus | pass | the list moves, a foreign window in front brings the menu back and nothing stays held |
| M18 gamepad | pass, 9 of 9 | A opens, a step, LB and RB change nothing, B leads to the page, the hints say Y and B |
| button by a key | not there in the game | E turns to the next tab, Enter and Space do nothing on any button of this window |

## 5. Found

- **R left 0.20.** Not the rows of earlier visits, as the first report guessed. The game empties the record of the row and hands on 0.20, 0.20, 0.80 through the door the hand uses, and the module kept the last number back. Repaired at `RevertSettingToDefault`.
- **[Bug 295](../../bugs/295_komp_typed_fraction.md):** a typed number with a fraction changed nothing, on the page too, since 0.4.2.
- **A held T** would have reset settings the menu does not show, the resolution among them. The menu takes the key out.
- **The page stayed locked** when the button was pressed within three frames after the return, found by the model, never seen in the game.
- **Two crashes of the stand,** 12:51:10 and 13:07:57: `RestartMod` leaves the hooks on blueprints behind, EXP-0829. No file of the pack is concerned, every case since then runs in a game whose scripts were there at the start.

## 6. Traces

`.work/m166/out/g*_*.out`, stills `.work/mods045/runs/g1` to `g3`, crash records UECC-Windows-FB8C3E4C and BA4DE9BA

## 7. Verdict

partial — see the open rows of the case set
