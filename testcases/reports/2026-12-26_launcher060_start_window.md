# Test run report — launcher 0.6.0, the window that stays while the game starts

> **Created:** 2026-12-26 23:28 +03:00 Minsk · coordinator 15
> **Parent:** [the cases](../TC_komp060_start.md) · [epic 84](../../plans/84_EPIC_launcher060.md)
> **Version:** branch feature/launcher-dead-ends 0e499e0. Stands on 917960182c12, the real game on c134fcab882e, the same sources built from a clean export of the commit (the embedded Cyrodiil.txt has other line ends)

## Work

The window that stays after «Играть», «Отмена», the sheet «Игра не запустилась», and the three repairs of the stopped second review. Basis: the words of the owner in epic 84, the start of the real game in [three measured starts](2026-12-26_launcher060_start_watch.md).

## Contour

Private Windows desktops, made-up game folders with the small packs, a stand-in that opens the windows of the game. Then the installed Full RU combined25 bf1faf29d40e on a hidden desktop. REAL WORLD: accumulated — his installation, its receipt and a save from Bruma, his saves guarded, 64 of 64 verified after the run; data and machine — his machine; path — the button «Играть» of the built launcher. Not verified there: the hand-over of the front to the game on the visible desktop, the hidden one has no front.

## Runs

| Moment | Command | Outcome |
|---|---|---|
| 2026-12-26 22:54 | `komp060_plate.py <sources> .work/coord15/plate` | 300 lines, both languages, 100, 150 and 300 percent: one or two rows |
| 2026-12-26 22:59 | `komp060_ways_back.py <sources>`, the reviewer's `undo_matrix.py`, `undo_more.py`, `folders.py` | 6 of 6 · 258 states, no original lost · the folder is told behind a junction and a letter |
| 2026-12-26 23:01 to 23:10 | `komp060_start.py .work/coord15/pics S1,S2,S3,S4,S5,S6,S7,S9` | pass in both languages, after two repairs of the stand itself |
| 2026-12-26 23:10 to 23:15 | `komp060_start.py .work/coord15/pics8 S8 288` | pass, 5.8 and 6.9 % of one core during two minutes at 300 percent with snow |
| 2026-12-26 23:15 to 23:18 | `komp060_window.py .work/coord15/picsH` · `komp060_failed_start.py` | 16 of 16 · 16 of 16 |
| 2026-12-26 23:20 to 23:24 | `komp060_film.py .work/coord15/film` | the two films, 211 and 214 frames in 9.0 s, and the two stills, looked at |
| 2026-12-26 23:26 to 23:27 | `run15.py real15 world` in .work/coord15/start_watch | the plate from the press on, «окно игры появилось через 32,8 с», the launcher ends a second later with 0, menu, the world of Bruma, game exit 0 |

## Checks

- Hygiene: the build of a clean export.
- Functional run: every button of the start by clicks on a hidden desktop in both languages, then the real game from «Играть» to the world · read: the pictures of every case, the log of the launcher, the list of processes, the frame of the world.

S1 to S9, P, H1 to H5, F5, G1, G2 and R: pass.

## Found

- Stand, repaired: a click on the button under a paper sheet is dropped by Windows Forms, the case pressed the covered «Отзыв».
- Stand, repaired: the window is gone a moment before its process.
- The game shows its window five to nine seconds before the first picture, black meanwhile. The launcher closes with the window. Not a defect of the launcher, to be told to the owner.

## Traces

`.work/coord15`: pics, pics8, picsH, plate, `*.txt`, start_watch/real15 · `.work/sliders8/runs/real15`

## Verdict

**pass** on the stands and on the real game, the independent review is still at work
