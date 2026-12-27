# Test run report — the menu «Графика» together with the water by rays, on his own build

**Created:** 2026-12-24 16:12 +03:00 · **Run by:** Claude Opus 5.6, seat main045h ·
**Version/build:** Nikolai's own Full RU 0.4.4, recipe aed5d8c2eebe, with KrinikOblivionGraphics 1.1.0 build 29 in run w1 and build 30 in run w2 laid over his build 13, branch `feature/water-rays`

## 1. Work

The join of the transparent menu, [plan 166](../../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), with the switch of the water by rays, [plan 143](../../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md). Basis: his words of 24 December 13:58 «мы за настраивали мне графику лучами!», the [cases of the menu](../TC_komp_menu166.md) and [of the water](../TC_komp_water_rays.md), W5 to W8 of which had been open since 23 December.

## 2. Contour

The installed game on a hidden desktop, 3840 x 2160, the hero at the lake, unhurt and with calm neighbours. His settings have the water by rays on. Five files stand over his build: `main.lua`, `menu.lua`, `WaterRays.lua` and the settings package, the old ones are kept with their digests by `komp_menu166.py in`.
REAL WORLD: accumulated — his build and his settings, copies of his saves; data and machine — his; path — the page is opened by the action of the game, the rows by the calls the mouse makes. A real hand on this build is open.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-24 15:49 +03:00 | `BASE=<0.4.4> GAME=<game> python -B -X utf8 tools/pack050/test_build.py` with the joined step | 28 of 28, 277 s, build 29 |
| 2 | 2026-12-24 15:50 +03:00 | `bash .work/m166/run3.sh w1`, `bash .work/m166/m.sh w1 water`, then `probe_water.py`, `probe_water2.py`, `probe_water3.py`, `probe_water4.py` | 21 pass, 11 fail, one cause, bug 298. Exit 3 while the game closed |
| 3 | 2026-12-24 16:02 +03:00 | `bash .work/m166/run3.sh w2`, `m.sh w2 water`, `m.sh w2 cases`, `m.sh w2 ways`, `m.sh w2 early`, `names_cut.py` | 32 of 32, 17 of 17, 21 of 21, 12 of 12. Exit 0, 64 saves verified |

## 4. Checks

Hygiene: `test_water_page.lua` 11 of 11, its new case red on build 29 · `test_water_rays.lua` 16 of 16 · `komp_menu166.lua` 988 checks · `komp_level257.lua` whole and 15 broken versions, one of them had not been able to fail since build 23, repaired · `komp_first272.lua`, `komp_numeric258.lua`, `komp_sow166.lua`
Functional run: the page and the menu over the living world on his own build, hidden · read: 18 numbers of the engine after every step, the widgets, the log of the module, four stills

| Case | Status | Observation |
|---|---|---|
| M24 the row in the menu | pass | «Трассировка лучей в воде», «Вкл.», below «Качество отражений». The world behind the menu has the rays, the same 18 numbers as on the page |
| M24 «Выкл.» and «Вкл.» in the menu | pass | the row stays alone, the other rows are back after five seconds, the numbers go to the screen trace and return |
| W5 six quick clicks | pass | the last one counts |
| W6 four levels of reflection quality | pass | with the water on it stays. With the water off each level has its own numbers |
| W7 «Аппаратная трассировка лучей Lumen» on and off beside it | pass | the five parts of the light go over to rays and come back, the water stays |
| W8 R on the row | pass | «Выкл.», the water too |
| W3b leaving without «Применить изменения» | pass | the choice of before is back, in the world and on the page |
| M1 to M11, M15, M17 on this build | pass | page equal in 181 widgets, seven ways out, Escape at once |
| Frames, 6 s each, hidden, one pass | read | menu open 23.9 ms, the row alone 24.8 ms with rays and 21.8 ms without, the world with rays 17.3 ms |

## 5. Found

- [bugs/298](../../bugs/298_DONE_komp_settings_window_brings_ssr_back.md) — the window of the settings brings the trace of the screen back into the water by rays. It has been so in his game since 23 December. Repaired in build 30.
- The long names of the rows are cut on the page of the game too, «Качество глобального освещени». In the menu the list is narrower and the cut comes earlier, «освещ». Shown to him for his word.
- The exit 3 of w1 is an access violation in the game thread while the game closed, after four probes with hooks of their own. w2 without them closed with 0.

## 6. Traces

`.work/mods045/runs/w1`, `w2`, stills `m21_*.webp` and `m24_*.webp`, `cut_page.webp`, `cut_menu.webp` · `.work/m166/out/w1_*.out`, `w2_*.out`, `pw2.out` to `pw4.out`

## 7. Verdict

pass — for his own build, hidden. His eye and a real hand on it are open. Nothing of the water goes into 0.4.6, his word of 15:57.
