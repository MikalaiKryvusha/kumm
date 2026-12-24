# Test run report — candidate c1 of 0.4.6, Full EN in part, and bug 301 seen in the game

**Created:** 2026-12-24 20:39 +03:00 · **Run by:** Claude Opus 5.6, seat game046k ·
**Version/build:** candidate c1, recipe d3e198b4bd75, KrinikOblivionGraphics 1.0.0 build 30, private 950b268, public 17f3d4a

## 1. Work

The first candidate of 0.4.6 in its four editions, [plan 181](../../../OblivionRemastered/plans/181_DONE_komp046.md), and case L1 of [bug 301](../../bugs/301_DONE_komp_reset_slider_forgets.md). Broken off at 20:37: Nikolai told this seat to close. Only Full EN was installed. c2, b4863e85d8e1, had followed by then.

## 2. Contour

The installed game, hidden desktop, 3840 x 2160, `komp_switch.ps1` over his newest build. Steam 1.512.105.0. Copies of his saves, verified after every exit.
REAL WORLD: accumulated — his installation and his settings file; data and machine — his; path — the events of the widgets. No real hand, no mouse.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-24 20:17 to 20:20 +03:00 | `bash .work/g46k/ed.sh <c1> full en e1` | PASS, 729 files verified, 11 archives of the game back in their own form · the main menu passes · then the stand found no button «Settings» |
| 2 | 2026-12-24 20:21 to 20:22 +03:00 | the same, `c1en noinst` | the same end |
| 3 | 2026-12-24 20:23 +03:00 | the same, `c1en2 noinst` | refused by the stand, its remote had been changed by hand. Put back, digest 5a74959b92d8 |
| 4 | 2026-12-24 20:24 to 20:29 +03:00 | `komp_teacher.py guest kumm-mods045 pair` | before: pass, 2 of 2 · after: the hero was killed in the prison before she spoke, nothing seen |
| 5 | 2026-12-24 20:25 +03:00 | `komp_never_asked.py <installed ~mods>` | exit 0, no line LOOK |
| 6 | 2026-12-24 20:30 to 20:35 +03:00 | `bash .work/g46k/l1.sh en l1 8` | two starts, bug 301 is there |

## 4. Checks

Hygiene: 729 installed files against the catalogue · the Bashed Patch with the six bytes of 0.4.5 differs from the repaired one in 6 bytes and becomes it again when repaired
Functional run: the main menu, the button Feedback, the page of graphics over two starts, the lesson of a master · in the installed candidate on a hidden desktop · read: widgets, numbers of the engine, the saved settings, the log, stills

| Case | Status | Observation |
|---|---|---|
| install, Full EN over Full RU | pass | 729 of 729 |
| M1 the main menu | pass | logo, 0.4.6, «Feedback», no error |
| M2 to M4 the button | pass | one window, the second press opens no second one, the third after closing opens it anew |
| lesson, before the repair | pass | at Marksman 110 «This person cannot help you train any higher.», at 60 she teaches, 71 to 72 |
| lesson, after the repair | blocked | the hero was dead. The stand makes him unhurt now, the picture is owed on c2 |
| nothing past the game | pass | no line LOOK |
| L1, bug 301 | pass, the fault is there | before the exit 4 in row, engine and file, after the start 8 in all three, «sliders set from the quality levels: 1» |
| the page of graphics and the menu in English, N10, M20, M21 | skipped | not reached |
| the clock in English | skipped | not reached |
| the row «Text language», the load by Continue behind the main menu | skipped | not reached |
| Full RU, Fixed RU, Fixed EN | skipped | not installed |

## 5. Found

- [bugs/301](../../bugs/301_DONE_komp_reset_slider_forgets.md), L1 confirmed, its cause was read rightly.
- Faults of the stands, repaired: the English main menu says «Options», [the page of the remote](../tools/komp-scene/REMOTE.md) · `komp_teacher.py` left the hero mortal, the repair has not run yet · `komp_resource_hud.py` refused a pack with the repaired library, it takes the kept one now, only its step `make` has run since.

## 6. Traces

`.work/lua281/runs/e1/menu_en.webp`, `stuck.webp` · `.work/mods045/runs/c1en`, `l1a`, `l1b` · `.work/teacher/runs/before_2023/before_2023_above.webp`, 1920 x 1080, the English picture of before · `.work/g46k/out`

## 7. Verdict

partial — what was reached passes, bug 301 is in c1 and is repaired in c2. The page and the menu in English and three editions have not been looked at in any candidate.
