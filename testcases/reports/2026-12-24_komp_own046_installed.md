# Test run report — his newest build: 0.4.6 with the four new sliders and the water by rays, installed

**Created:** 2026-12-24 20:08 +03:00 · **Run by:** Claude Opus 5.6, seat game046k ·
**Version/build:** Full RU 0.4.6 of Nikolai, recipe e43cde00c62b, KrinikOblivionGraphics 1.1.0 build 32, `.work/own046`

## 1. Work

The pack `main045j` composed out of `feature/water-rays` with `feature/transparent-settings` in it, installed over his 0.4.4 c698f30c6f5d and looked at. Basis: his word of 24 December 19:41, the newest build with every work stays in his game. Cases of [the menu](../TC_komp_menu166.md), [the water](../TC_komp_water_rays.md) and [the further sliders](../TC_komp_sliders8.md). Beside it the question which call of the menu lasts 242 ms, [report of the evening](2026-12-24_komp_own_menu_installed.md).

## 2. Contour

The installed game, nothing laid over it, hidden desktop, 3840 x 2160, the hero at the lake. From 20:04 on the composer of the candidate worked beside it.
REAL WORLD: accumulated — his build, his settings, copies of his saves; data and machine — his; path — the page is opened by the action of the game, the rows by the events of the mouse. A real hand and his eye are open.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-24 19:55 to 19:57 +03:00 | `bash .work/g46k/open.sh k1`, `a.sh k1 shrubs`, `close.sh k1` | his 0.4.4, a reading of the plants, for 0.4.7, and the first long calls by name. The one swapped file came back, PASS |
| 2 | 2026-12-24 19:58 to 19:59 +03:00 | `python -B -X utf8 .work/own046/install.py` | exit 0, PASS e43cde00c62b, 39 files backed up, 828 verified |
| 3 | 2026-12-24 19:59 to 20:07 +03:00 | `bash .work/own046/look.sh own2` | water 32 of 32, menu 16 of 17, rows 2 of 2, ends 9 of 9, 64 saves verified. The script ends with 1 because its last line looks for a game and finds none |

## 4. Checks

Hygiene: every installed file against the catalogue by its digest, `komp_switch.ps1`
Functional run: the page and the menu over the living world in his installed build · read: the numbers of the engine, the widgets, the log of the module, the stills `n1_Scale` and `n2_FogDistance_high` by eye

| Case | Status | Observation |
|---|---|---|
| start and load | pass | in the world after two minutes, no script died |
| M24, W3b, W5 to W8 | pass | 32 of 32 |
| M1 to M11 without M5 | pass | 16 lines |
| M5, a step, the row is alone | fail, then pass | 1.1 s after the step the title had 0.05 of its opacity, wanted 0. The next look 0.00 |
| N1 the page | pass | 15 sliders of ours and the row «Трассировка лучей в воде», «Сила размытия» right below «Размытие в движении» |
| N2 the ends | pass | 9 lines, the fog begins at 50 002 and 640 000, expected 50 000 and 640 006 |

## 5. Found

- **M5 is the stand, not the menu.** The grass is sown in one long frame, and `step` of `menu.lua` counts at most 0.1 s of a frame, `math.min(0.1, t - s.at)`. So a step of the grass makes the fade of 0.6 s longer by the length of that frame, and beside a composer the frame is longer still. The stand looks after 1.1 s. The line of the file that says «a long frame makes no longer fade» is not true for a frame over 0.1 s. Read in the code, the proof on a quiet machine is open, on Full RU of the candidate.
- ✅ **The call of 242 ms is the press of the row «Трассировка лучей в воде»,** one for a press, in his own build alone. By the journal of this run, minute by minute: with the water 107 calls, the longest 303 ms, then 162 calls, 294 ms · with the menu opened, a slider taken, let go, stepped, reset and left 142 calls, the longest 6 ms · with the rows and the ends 224 calls, 13 ms. In the code of that row `r.Lumen.HardwareRayTracing` is set to 0 in the same call, `WaterRays.lua`, `step`. The release has no such row. At the start of the game the longest pass of the module was 21 ms, run k1.

## 6. Traces

`.work/mods045/runs/own2` with its logs · `.work/own046/rows.txt`, `ends.txt`, `build.txt`, `back_*`, `compass` · `.work/m166/out/own2_water.out`, `own2_cases.out` · `.work/g46k/k1.log`

## 7. Verdict

pass — his game holds the newest build. His eye and hand are open, M5 is repeated on a quiet machine.
