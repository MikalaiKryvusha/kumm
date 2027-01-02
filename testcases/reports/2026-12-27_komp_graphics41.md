# Test run report — KrinikOblivionGraphics build 41, the file of the sliders and the click on the water

**Created:** 2026-12-27 21:05 +03:00 +03:00 · **Run by:** coordinator 27, Claude Opus 5.6 · **Version/build:** 1.1.0 build 41, 2026-12-27T21:04:37+03:00

## 1. Work

[Bug 318](../../bugs/318_DONE_komp_sliders_file_broke_off.md), the points 1 and 2 of the reading of life21 3, `.work/team21/life21/judge_old.md`.

## 2. Contour

Lua without the game: the maps of the settings, the file, the page and the card are modelled. The module is the file that goes into the pack, `.work/ft_060_places/github/mods/KrinikOblivionGraphics/Scripts`.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-27 21:04 +03:00 | `lua testcases/tools/komp_first272.lua <Scripts>/main.lua` and with `broken` | 0 · passed, 24 broken copies red |
| 2 | 2026-12-27 21:04 +03:00 | `lua testcases/tools/komp_level257.lua <Scripts>/main.lua` | 0 · PASS |
| 3 | 2026-12-27 21:04 +03:00 | `lua .work/ft_060_places/tools/pack050/test_water_page.lua <Scripts>` | 0 · 14 of 14 |
| 4 | 2026-12-27 21:04 +03:00 | `lua .work/ft_060_places/tools/pack050/test_water_rays.lua <Scripts>` | 0 · 22 of 22 |
| 5 | 2026-12-27 21:03 +03:00 | run 3 on the scripts of build 40 | 1 · 13 of 14, the new case is red |

## 4. Checks

Hygiene: the five runs above
Functional run: NONE yet, the next start is the trial d6

| Case | Status | Observation |
|---|---|---|
| Only the mark stands, levels 0 to 3, two starts | pass | the numbers of the level, the second start sets nothing |
| Cut in the middle of a row | pass | the whole rows come back, the rest from the level |
| The disk is full | pass | the old file stands, nothing beside it, the next visit writes |
| The game goes down between the two steps | pass | the new file is read |
| On, off, on within two frames | pass | the switch stays on |
| One click without an answer | pass | the switch goes back to off |
| An ordinary start and a visit of the page in the game, `levels.txt` written, no `.new` beside it | blocked | the game belongs to the film, the first start of d6 does it |

## 5. Found

- none

## 6. Traces

`.work/coord27/main40.lua`, `.work/coord27/s40`

## 7. Verdict

partial: green without the game, the start in the game is open.
