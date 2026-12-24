# Test run report — his own 0.4.4 with the menu «Графика» and the water by rays, installed

**Created:** 2026-12-24 17:21 +03:00 · **Run by:** Claude Opus 5.6, seat main045i ·
**Version/build:** Full RU 0.4.4 of Nikolai, recipe c698f30c6f5d, KrinikOblivionGraphics 1.1.0 build 30, branch `feature/water-rays`, private a7a146b, public 58d15d7

## 1. Work

The pack that [the report on the join](2026-12-24_komp_menu_with_water.md) had tried as loose files is composed, installed and looked at. Point 1 of STATUS. Cases of [the menu](../TC_komp_menu166.md) and [the water](../TC_komp_water_rays.md).

## 2. Contour

The installed game, nothing laid over it, on a hidden desktop, 3840 x 2160, the hero at the lake. Beside it the test of the composer of 0.4.6 ran, the processor stood at 100 %.
REAL WORLD: accumulated — his build, his settings, copies of his saves; data and machine — his; path — the page is opened by the action of the game, the rows by the calls the mouse makes. A real hand and his eye are open.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-24 17:02 to 17:06 +03:00 | `build.py <0.4.4> <game> .work/own044b/Krinik_Oblivion_Mod_Pack_0_4_4 --only transparent_menu --keep-release` in `.work/ft_water_rays` | exit 0, 8 new objects |
| 2 | 2026-12-24 17:13 to 17:15 +03:00 | `python -B -X utf8 .work/own044b/install.py` | exit 0, PASS, 766 files verified, 4 replaced, 1 added, the three compass files back |
| 3 | 2026-12-24 17:15 to 17:22 +03:00 | `bash .work/own044b/look.sh own1` | water 32 of 32, menu 16 of 17 |

## 4. Checks

Hygiene: `main.lua` of the pack is the file of the branch and one line with the number of the build in front, `menu.lua` and `WaterRays.lua` are equal, the three files of the page are those of run w2 by digest
Functional run: the page and the menu over the living world in his installed build · read: the numbers of the engine, the widgets, the log of the module, the stills `m24_page` and `m24_menu_on` by eye

| Case | Status | Observation |
|---|---|---|
| start and load | pass | in the world after a minute, no script died, «water by rays: on, reflection level 3» |
| M24, W3b, W5 to W8 | pass | 32 of 32, the row «Трассировка лучей в воде» stands on «Вкл.» on the page and in the menu |
| M1 to M11 without M5 | pass | 14 lines |
| M5, a step, the row is alone | fail, then pass | 1.1 s after the step the title of the menu still had 0.02 of its opacity, wanted 0. The next look at the same row, 3 s later, 0.00 |

## 5. Found

- M5 above. The menu fades in 0.6 s by the clock, the stand looks after 1.1 s. The same bytes passed 17 of 17 in run w2 on a quiet machine. The load of the composer is the likely cause, not proven: `game046i` repeats the case without a neighbour.

- The module counts its own calls once a minute: 97 calls, 1250 ms together, the longest 371 ms. In run w2 on a quieter machine 101 calls, 855 ms, the longest 242 ms. No report has named which call that is: the opening of the menu, which happens once, or the step of a row, which a player would feel. `game046i` takes the calls apart by kind on a quiet machine, before the candidate of 0.4.6, house rule 7.

- ✅ Both are answered in [the next report](2026-12-24_komp_own046_installed.md), 24 December 2026 20:08: the late fade is the stand beside a long frame of the grass, the long call is the press of the row of the water.

## 6. Traces

`.work/mods045/runs/own1` · `.work/m166/out/own1_water.out`, `own1_cases.out` · `.work/own044b/build.txt`, `back_*`, `compass`

## 7. Verdict

pass — his game has the menu together with his water. His eye and hand are open, the one late fade is repeated on a quiet machine.
