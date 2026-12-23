# Test run report — water by hardware rays, cost and picture at two places of Nikolai

**Created:** 2026-12-23 03:03 +03:00 · **Run by:** Claude Opus 5.6, coordinator 2beffd · **Version/build:** Steam 1.512.105.0, published 0.4.2, Full RU (7c3aec8f4fc7), nothing installed besides, console variables only

## 1. Work

[Plan 143](../../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md), path A. [OWNER] 23 December 2026 01:40 Minsk · «Картинка мне нравится, но прожорливо. Сбей цену и сравни с SSR в двух моих местах.» Basis: the variant of 01:05, which he liked, against the stock screen trace. Variants and their settings: `testcases/tools/komp-water/rays.py`.

## 2. Contour

RTX 5070 Ti, driver 621.40, 3840x2160 with DLSS as in his settings, the game in front, idle camera off, creatures calmed. Places: his save at the lake Rumare, 11:36, overcast · the LTSharpe scenes `niben-bridge` and `niben-above`, Clear, 14:00.

REAL WORLD: accumulated — his save, settings and shader cache; data and machine — his; path — the view was set by the remote, nobody walked. The variants are not installed anywhere, a player cannot reach them.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 02:03 +03:00 | `rays.py .work/save276/runs/crab1 series lakeA ...` | void, the idle camera turned the view and another session loaded the processor |
| 2 | 2026-12-23 02:13 +03:00 | `rays.py ... look trees`, with Nanite Mode 1 and WPO 2 | the video driver hung, exit 3 |
| 3 | 2026-12-23 02:20 +03:00 | `rays.py .work/save276/runs/lake2 series lakeB`, `lakeC`, `lakeD`, `lakeE` | clean |
| 4 | 2026-12-23 02:35 +03:00 | `series bridgeA` and `look above` | void, the game had been left in `base` |
| 5 | 2026-12-23 02:37 +03:00 | `series bridge stock night base`, `series above stock night base` | clean |
| 6 | 2026-12-23 02:40 +03:00 | `rays.py ... true_meshes`, `set leaves`, then parts of the ray world off by hand | leaves are back, then the driver hung again at 02:42, exit 3 |
| 7 | 2026-12-23 02:51 +03:00 | parts of the ray world off one after the other at `niben-above`, `far_land.py`, replaced by `who_reflects.py` at 03:42 | exit 0 |
| 8 | 2026-12-23 02:57 +03:00 | `rays.py .work/save276/runs/lake3 series lake stock night base`, `bow_turn.py ... lake stock base` | exit 0 |

64 saves and settings were verified after every game.

## 4. Checks

Hygiene: none of the tools has a test of its own, `rays.py` refuses a moved view, a dead hero and a changed stock state
Functional run: the installed game at both places in three variants · read: the frames in 4K, frame times of PresentMon, the event log of Windows

| Case | Status | Observation |
|---|---|---|
| Cost at the lake | pass | video card 15.9 ms today, 20.5 as at night, 18.6 `base` · 62, 48 and 53 FPS, median, equal in two games |
| Cost at `niben-bridge` | pass | 16.0, 20.4, 18.5 ms · 62, 48, 53 FPS |
| Cost at `niben-above` | pass | 15.8, 19.5, 18.4 ms · 62, 50, 52 FPS |
| `base` looks like the variant he liked | pass | no difference found by me at any of the three views, he has not looked yet |
| Trees keep their leaves in the water | fail | two trees at the lake are bare trunks |
| Far water keeps its colour | fail | brown with a light band at the islet north of the bridge, brown in the far inlet of the lake. [OWNER] 02:44 «А что вода буреет - можно исправить?» · «И у острова отражение странное» · «Пятно какое-то» |
| The bow leaves no trace | not judged | the clip lies beside the page, single frames show none |
| Rays in play: walking, night, rain, interiors | skipped | not run |

## 5. Found

- Plan 143 — leaves missing in 25 of 44 kinds of trees, cause proven
- Plan 143 — brown far water. It is gone when the plain static meshes leave the ray world, not with landscape, instances, people or Nanite meshes. The property `bVisibleInRayTracing` set from Lua changes nothing, the walls of the city stayed too
- Two hangs of the video driver, both by switching the ray world in Nanite Mode 1 or out of it, [engine notebook](../../../OblivionRemastered/researches/132_instances.md#23-december--water-by-hardware-rays-what-it-costs-and-what-it-loses)
- My mistakes: «half as expensive» was told to Nikolai from the void series 1 and corrected in the chat at 02:22 · the hero was killed twice by the crab before the creatures were calmed

## 6. Traces

Page `OblivionRemastered/releases/0.5.0/comparison/water/rays23/index.html` with nine frames and `bow_turn_ssr_and_rays.mp4`, left today, right the rays. Series as JSON and CSV in `KUMM/.work/save276/runs/lake2` and `lake3`, the steps of run 7 in `lake3/brown`. Not in git.

## 7. Verdict

partial — the cost is known and lower by 1.9 ms at two of the three views and by 1.1 ms at the third. Two defects of the picture stand between this and an offer to players.
