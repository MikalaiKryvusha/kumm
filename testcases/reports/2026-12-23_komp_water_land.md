# Test run report — water by rays: brown far water, missing leaves, long flight

**Created:** 2026-12-23 03:53 +03:00 · **Run by:** Claude Opus 5.6, coordinator 1b5a33 · **Version/build:** Steam 1.512.105.0, run b1 on the trial pack 0.4.3 without voices (ca4293952ad1), run b2 on the published 0.4.2 (7c3aec8f4fc7), both Full RU, console variables only

## 1. Work

[Plan 143](../../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md), path A. [OWNER] 23 December 2026 03:08 Minsk · «Вода, план 143: убери бурую дальнюю воду и пятно у острова. Потом верни листву деревьям в воде, без зависаний драйвера.» Basis: the same views as in the [report of the night](2026-12-23_komp_water_rays.md), today's picture beside every variant.

## 2. Contour

RTX 5070 Ti, driver 621.40, 3840x2160 with DLSS as in his settings, the game in front, idle camera off, creatures calmed, test save without enemies. Places: his view at the lake Rumare, 11:36, overcast · `niben-above`, Clear, 14:00.

REAL WORLD: accumulated — his save, settings and shader cache; data and machine — his; path — the view was set by the remote, nobody walked. The variants are not installed anywhere, a player cannot reach them.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 03:25 +03:00 | `rays.py .work/water143/runs/b1 look lakeback ... back100 back1000 back10000 backtwo sky` | exit 0, no variant helps |
| 2 | 2026-12-23 03:27 +03:00 | `who_reflects.py ... list 1758,981`, `norays 4` | exit 0, the brown is gone with one far copy of the land |
| 3 | 2026-12-23 03:28 +03:00 | the hidden copies 2, 4 and 8 m lower, then all mips of their textures | exit 0, neither helps |
| 4 | 2026-12-23 03:30 +03:00 | `rays.py ... look lakefar stock base far600 far1300 far1300i`, `series lake1` | exit 0 |
| 5 | 2026-12-23 03:34 +03:00 | `rays.py ... look above`, `series above1 stock base far1300` | exit 0 |
| 6 | 2026-12-23 03:36 +03:00 | `rays.py ... true_meshes`, `set far1300`, `series true1 far1300 stock` | exit 0, no hang in three switches |
| 7 | 2026-12-23 03:38 +03:00 | four far places by `positionworld` with the rays on | void after the first: the hero was mortal and died near Anvil |

| 8 | 2026-12-23 03:56 +03:00 | run b2: `rays.py ... true_meshes`, `series lake2 stock far1300 cheap`, `look night`, `look rain`, `look bright` | exit 0 |
| 9 | 2026-12-23 04:01 +03:00 | `flight.py .work/water143/runs/b2 f stock cheap` | exit 0, long frames with the rays |
| 10 | 2026-12-23 04:07 +03:00 | `flight.py ... p part=36:64 cheap land budget base` | exit 0, the cause of most of them |
| 12 | 2026-12-23 06:04 +03:00 | run b3, `.work/water143/go3.sh b3`, on 0.4.2 | exit 0, the long frames belong to the true meshes |
| 11 | 2026-12-23 04:14 +03:00 | `flight.py ... f2 land`, `flight.py ... film film stock land` | exit 0 |

Run b1 was closed by its window at 03:41, run b2 by the remote at 04:23, both exit 0, 64 saves and settings verified.

## 4. Checks

Hygiene: the Lua parts compile, the point behind a pixel was checked against three known geometries
Functional run: the installed game at both places · read: the frames in 4K, frame times of PresentMon, the list of the models at the pixel

| Case | Status | Observation |
|---|---|---|
| Far water keeps its colour, the lake | pass | the inlet is dark green with trees, as in today's picture |
| Far water keeps its colour, `niben-above` | pass | blue water, the islet stands in it with rocks and trees, no light band |
| Trees keep their leaves, `niben-above` | pass | every tree on the shore, true meshes, limit 43 000 per frame |
| Trees keep their leaves, the lake | pass | both trees on the shore and those on the right slope |
| Night and rain, the lake | pass | stars and trees in the water, in rain the hill is a little darker than in the mist |
| Cost, the lake | pass | video card 15.0 ms today, 17.6 brown, 18.4 with the true land · 66, 56 and 53 FPS |
| Cost, `niben-above` | pass | 14.7, 17.4, 17.8, with leaves 18.0 ms · 67, 57, 55 and 55 FPS |
| No hang while the world streams | pass | four whole flights of 107 s and four pieces with the true meshes |
| Smooth in motion, simplified trees, run b3 | pass | 51.8 FPS against 61.9, worst frame 41 ms against 63 |
| Smooth in motion, true trees | fail | 62.6 FPS today, 46.5 with rays, 13 frames over 100 ms where today has none |
| Memory of the card | pass | the same flight: 13.6 to 14.8 GB today, 14.0 to 15.3 with rays, of 16. Cards with less are not tested |

## 5. Found

- Plan 143 — long frames in motion. The land in the ray world was built again with every step of the hero, a threshold takes that away, 120 frames over 50 ms became 45. The rest comes from the processor about every ten seconds, not traced
- The light «walls of the city» in the water of last night were an error of the coarse far copies, not a gain of the rays. Corrected in the engine notebook
- My mistakes: two places of run 7 were flown by a dead hero before I looked at the frame · the remote was asked to quit within 45 s after a travel and blocked itself, the game was closed by its window

## 6. Traces

Page with three variants at two places and both films: deleted on 23 December 10:27 on the word of Nikolai, replaced by `rays23_3`. Frames and series in `KUMM/.work/water143/runs/b1` and `b2`, single models in `b1/who`. Not in git.

## 7. Verdict

partial — both defects of the picture are gone, by day, at night and in rain, and the driver does not hang. In motion the clean far water is smooth, the true trees that bring the leaves back are not. The leaves need another way.
