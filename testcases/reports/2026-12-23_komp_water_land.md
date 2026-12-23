# Test run report — water by rays: brown far water, missing leaves, long flight

**Created:** 2026-12-23 03:53 +03:00 · **Run by:** Claude Opus 5.6, coordinator 1b5a33 · **Version/build:** Steam 1.512.105.0, trial pack 0.4.3 without voices, Full RU (ca4293952ad1), nothing installed besides, console variables only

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

The game was closed by its window at 03:41, exit 0, 64 saves and settings verified.

## 4. Checks

Hygiene: the Lua parts compile, the point behind a pixel was checked against three known geometries
Functional run: the installed game at both places · read: the frames in 4K, frame times of PresentMon, the list of the models at the pixel

| Case | Status | Observation |
|---|---|---|
| Far water keeps its colour, the lake | pass | the inlet is dark green with trees, as in today's picture |
| Far water keeps its colour, `niben-above` | pass | blue water, the islet stands in it with rocks and trees, no light band |
| Trees keep their leaves, `niben-above` | pass | every tree on the shore, true meshes, limit 43 000 per frame |
| Trees keep their leaves, the lake | not run | second game |
| Cost, the lake | pass | video card 15.0 ms today, 17.6 brown, 18.4 with the true land · 66, 56 and 53 FPS |
| Cost, `niben-above` | pass | 14.7, 17.4, 17.8, with leaves 18.0 ms · 67, 57, 55 and 55 FPS |
| No hang while the world streams | not run | second game, a flight of 110 s over the lake |
| Memory of the card | open | 13.4 GB with simplified meshes, 14.1 with the true ones, 15.0 of 16 near Anvil. Today's picture at the same place is not measured |

## 5. Found

- The light «walls of the city» in the water of last night were an error of the coarse far copies, not a gain of the rays. Corrected in the engine notebook
- My mistakes: two places of run 7 were flown by a dead hero before I looked at the frame · the remote was asked to quit within 45 s after a travel and blocked itself, the game was closed by its window

## 6. Traces

Frames and series in `KUMM/.work/water143/runs/b1`, single models in `b1/who`. Not in git.

## 7. Verdict

partial — both defects of the picture are gone at the views where he saw them. The long flight, the memory beside today's picture and the lake with leaves are open.
