# Test run report — launcher 0.5.4, snow, storms, bugs 277 and 278

**Created:** 2026-12-23 17:46 +03:00 +03:00 · **Run by:** Claude Opus 5.6, seat helper5, session b3fb0620 · **Version/build:** `release/launcher-0.5.4` 7cd2968, KrinikOblivionLauncher_0.5.4.exe, 21,160,960 bytes, SHA-256 83a02c81d017f24cbfc948864d665539bc197fdee8ff4e6e9deae8478fce6be3

## 1. Work

The snow of [idea 38](../../ideas/oblivion/38_launcher_snow.md), the stronger peaks Nikolai ordered on 23 December 17:36, [bug 277](../../bugs/277_DONE_komp_launcher_snow_wakes_late.md) and [bug 278](../../bugs/278_DONE_komp_launcher_buttons_flicker.md).

## 2. Contour

The real window and the real class, compiled with the stand. `check` on a desktop of its own, `cost` in a window behind all others, 2880×1620 at 300 %, for a part of the time beside the running game. REAL WORLD: accumulated — his Windows and his scale; data and machine — his; path — everything by the stand, his own eye on the window is open.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 17:41 +03:00, the last of about ten | `python -B -X utf8 testcases/tools/komp054_snow.py check cost` | PASS twice |
| 2 | 2026-12-23 17:43 +03:00 | `komp050_review.py` and `komp052_guide.py`, `KOMP_LAUNCHER_TREE` on `.work/launcher054` | exit 0 twice |
| 3 | 2026-12-23 17:43 +03:00 | `komp054_same.py` | on 21 January the window is that of 0.5.3 pixel by pixel, only the number on the plate differs |
| 4 | 2026-12-23 17:44 +03:00 | `komp054_window.py` on the build before the repairs, a457b63 | no hole counted, so this counter proves nothing yet, see Found |
| 5 | 2026-12-23 17:45 +03:00 | `komp_defender.ps1`, `komp054_pages.py --write`, `komp_launcher_pages.py` | no threats, both pages PASS |
| 6 | 2026-12-23 18:09 +03:00, seat main043c | `komp_launcher_pages.py`, `komp_launcher_publish.py 0.5.4 draft`, `komp052_guide.py` after the merge of `main` 3cafa65 | both pages PASS, draft 494774436 equal to the tree, guide PASS |
| 7 | 2026-12-23 18:10 +03:00, seat main043c | `KOMP_PLAYER_LAUNCHER=<public 0.5.3> python -B -X utf8 testcases/tools/komp165_handoff.py` | exit 0, read: cold, warm, older and changed offer, 0.5.4 opens with Play each time, 1.2 to 4.1 s |

## 4. Checks

- Hygiene: runs 2, 3, 5
- Functional run: run 1 · read: every pixel of the window against the picture, the timer, the clock of the snow

| Case | Status | Observation |
|---|---|---|
| Days | pass | 19.12 no, 20.12, 31.12, 1.01 and 20.01 yes, 21.01 no |
| Behind the letters | pass | 2400 steps, 528 times beside the logo, none of 106,337 covered pixels touched, the picture comes back whole |
| No trail | pass | after 1700 steps and after a WM_PAINT every pixel of the window is the one of the picture |
| Price | pass | 2.0 ms of the processor a step, 2.8 ms at the peak of 332 flakes, limit 4 |
| Storms | pass by numbers | thick snow 9 % of the time, strong wind 7 %, both 5 % |
| 277 | pass on the stand | an activated window takes its next step after 3 ms |
| 278 | pass on the stand | cloaked on the way back, twenty returns: the picture is kept, no button waits to be painted when the window is shown |
| Windows without animations | pass | the flakes stand still |

## 5. Found

- A copy to the window costs 13 µs whatever its size: over 130 flakes one copy of the whole window is cheaper.
- The mark «my own WM_PAINT» was wiped by the WM_ERASEBKGND that Windows sends into the middle of it, the flakes were gone for a frame. Repaired.
- Run 4 lay down on the screen while Nikolai read the page of the release. No more scripted windows in front without his word, so there is no film after the repair.
- The build failed while the EXE was open in his window. Close the window first.

## 6. Traces

`.work/launcher_bugs`: `rec1.mp4`, his own film of both bugs, `before.mp4`.

## 7. Verdict

partial — the stand passes. Open: his eye on the storm and on both bugs, the film after the repair.
