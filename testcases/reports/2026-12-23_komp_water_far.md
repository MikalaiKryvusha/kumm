# Test run report — far water by rays and the price of the quality levels, run br1

**Created:** 2026-12-23 14:13 +03:00 +03:00 · **Run by:** Claude Opus 5.6, main agent, session eb1c91 · **Version/build:** Steam 1.512.105.0, installed pack 778cfc4772d8, KrinikOblivionGraphics build 12

## 1. Work

Basis: [OWNER] 23 December 2026 13:32 Minsk · «стою на мосту Небей, вдали вода не отражает» · «в остальном красиво, но не хватате FPS». <!-- attribution-ok: verbatim in STATUS.md, handover of session eb1c91 --> Case W9 of [TC_komp_water_rays](../TC_komp_water_rays.md), the values for W14.

## 2. Contour

His save on the Niben bridge with his settings, the switch off in the file so that `rays.py` starts from the stock state. RTX 5070 Ti, 4K, DLSS. Later the lake Rumare in the sun, reached by console. REAL WORLD: accumulated — his save and mods; data and machine — his; path — Play, console variables for the variants, the settings page with the mouse for the levels.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 13:35 +03:00 | `start_at.py br1 bridge_off`, `rays.py … look` far1, far2, fog1, fog2, `far_land.py`, `look land1` | exit 0, pictures of twelve variants |
| 2 | 2026-12-23 13:39 +03:00 | `rays.py … series cost1`, `cost2`, `cost3` | exit 0 |
| 3 | 2026-12-23 13:46 +03:00 | `levels.py`, the bridge, then the lake in the sun at 14:00 | exit 0 |
| 4 | 2026-12-23 13:48 +03:00 | `flight.py … part=36:64`, twice | exit 0, game closed 14:02, 64 saves verified |

## 4. Checks

Hygiene: `test_water_rays.lua` 16 of 16, `test_water_page.lua` 8 of 8, eight broken modules refused, all for build 13
Functional run: console variables and a probe in the installed game · read: 4K stills, frame times. The MODULE of build 13 has not been in the game

| Case | Status | Observation |
|---|---|---|
| the far shore at the bridge | pass for the values | forest, rocks and land stand in the water, no brown strip, no sky between the trunks |
| W9 the snow mountains | pass for the values | they stand in the lake with `deg1` |
| cost, standing | pass | bridge 58.6 → 57.9 FPS, lake 58.5 → 58.6, stock 70.8 and 69.9 |
| cost, flight of 28 s | pass | 53.2 → 52.0 FPS, worst frame 37 and 40 ms |
| quality levels | measured | bridge 57.9 on Ultra, 66.0 with shadows on High, 69.2 with global illumination on High too. Lake in the sun 52.6, 55.7, 55.6 |

## 5. Found

- Four causes of the far water and the mist that changes the light of the world, [notebook](../../../OblivionRemastered/researches/132_instances.md#23-december--water-by-hardware-rays-what-it-costs-and-what-it-loses).
- A page row is highlighted only after a movement of the mouse, repaired in `menu.py`.

## 6. Traces

`.work/water_menu/runs/br1`, page `OblivionRemastered/releases/0.5.0/comparison/water/far/index.html`.

## 7. Verdict

partial: the values hold, the module that sets them waits for W14 and W15.
