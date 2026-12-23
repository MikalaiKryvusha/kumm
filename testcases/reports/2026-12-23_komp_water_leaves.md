# Test run report — water by rays: leaves in the water without long frames

**Created:** 2026-12-23 06:57 +03:00 · **Run by:** Claude Opus 5.6, coordinator, chat 2 of the relay, e8a542 · **Version/build:** Steam 1.512.105.0, published 0.4.2 Full RU (7c3aec8f4fc7), nothing installed besides, console variables only

## 1. Work

[Plan 143](../../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md), step «the leaves without the true meshes». Basis: [OWNER] 23 December 2026 03:08 Minsk, the order of the night to the coordinator, in [STATUS.md](../../STATUS.md). Claim under test: with `r.RayTracing.Nanite.CutError 40` the trees keep their leaves in the water and the long frames of the true meshes go away. It would be refuted by bare trunks, by frames over 100 ms in a fresh game, or by a fresh game that runs smoothly with 0 as well.

## 2. Contour

RTX 5070 Ti, driver 621.40, 3840x2160 with DLSS as in his settings, the game in front, idle camera off, creatures calmed, hero immortal in flight. Places: above the Niben bridge, his save at the lake Rumare, the flight of the LTSharpe kit around the lake. Tools: `testcases/tools/komp-water/rays.py`, `flight.py`.

REAL WORLD: accumulated — his save, settings and shader cache; data and machine — his; path — the view and the flight are set by the remote, nobody walked. The variants are not installed anywhere, a player cannot reach them.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 06:26 +03:00 | b4: `rays.py … look` for today, simplified trees and `true_meshes cut=5` above the bridge | exit 0, leaves are back |
| 2 | 2026-12-23 06:28 +03:00 | b4: `.work/water143/cuts.py`, `cut=5`, `40`, `200`, one crop and 5 s each | exit 0, crowns at every value |
| 3 | 2026-12-23 06:29 +03:00 | b4: `flight.py … c40 part=0:50 stock land` with 40 | exit 0 |
| 4 | 2026-12-23 06:33 +03:00 | b4: the buffers `StreamOut.Max…` smaller | exit 1, the game does not take them. The refused values stayed in the stock file and spoiled two starts, repaired |
| 5 | 2026-12-23 06:34 +03:00 | b4: control with 0, then 40 and today again | exit 0, smooth with 0 too, so run 3 had proven nothing about the cause |
| 6 | 2026-12-23 06:40 +03:00 | b4: `rays.py … series above4`, `series lake4` | exit 0 |
| 7 | 2026-12-23 06:45 +03:00 | b5, fresh game: `true_meshes cut=0`, then `flight.py … part=10:64 land` twice | exit 0, long frames both times |
| 8 | 2026-12-23 06:51 +03:00 | b6, fresh game: the same with `cut=40` | exit 0, none over 100 ms |
| 9 | 2026-12-23 06:56 +03:00 | b7, fresh game: `.work/water143/last.py b7 start city under film bow stop` with 40 | exit 0 at 07:09 |

Each game ended with exit 0, 64 saves and settings verified.

## 4. Checks

Hygiene: `rays.py` and `page.py` compile, `rays.py` refuses a moved view, a dead hero, a changed stock state and a value the game did not take
Functional run: the installed game at two places and in flight · read: the frames in 4K, frame times of PresentMon

| Case | Status | Observation |
|---|---|---|
| Leaves above the Niben bridge | pass | the bare trunks of the simplified trees are crowns again with 5, 40 and 200, at 200 the outline is coarser |
| Leaves at the lake | pass | both trees on the left shore, the far inlet green |
| Long frames, fresh game, detail 0 | fail, as expected | worst 307 and 203 ms, 13 and 7 frames over 100 ms, 46.4 and 46.9 FPS |
| Long frames, fresh game, coarse 40 | pass | worst 62 and 42 ms, none over 100 ms, one over 50, 51.3 and 51.1 FPS |
| Today's water, the same way | reference | b3 61.9 FPS and 63 ms, b4 66.1 and 64.0 FPS, 44 and 34 ms |
| Cost at the lake | pass | video card 13.9 today, 17.1 ms · 71 and 58 FPS |
| Cost above the bridge | pass | 14.7 and 17.8 ms · 67 and 55 FPS |
| A street without water, Market District, 14:00 | pass | video card 17.4 and 19.3 ms · 55 and 49 FPS, the picture is the same, paving stones equal within 0.2 of 255 |
| Undergrounds, UndertowCavern and ImperialSewerSystemN01 | partial | +0.3 and 0.0 ms. No water came into the picture at either entrance |
| The bow over the water, flight and slow turn | pass | today the bow tears a bright wedge into the mirrored forest, with rays the forest is whole. Seen in single frames of the films, Nikolai has not looked |
| Hang of the driver | pass | the coarseness changed seven times, always with the rays off, no hang |

## 5. Found

- none in the product, nothing is built yet
- Not covered: water underground, polished metal and floors (the roughness limit goes from 0.4 to 0.1 for everything), cards with 8 or 12 GB, another card than this one
- A trap of the measurement: meshes that were built coarse stay so, a game that has flown with 40 is smooth with 0 as well. Compare in fresh games
- My mistakes: after run 3 I wrote in the chat that the setting had taken the long frames away, the control of run 5 took that back, runs 7 and 8 proved it · a refused value went into the stock file

## 6. Traces

Page `OblivionRemastered/releases/0.5.0/comparison/water/rays23_3/index.html` with four frames and three films. `KUMM/.work/water143/runs/b4` to `b7`, sheets `b4/cuts_sheet.webp` and `b4/lake4_pair.webp`. Not in git.

## 7. Verdict

pass for the claim — the leaves are in the water and the long frames are gone. Whether players get it is Nikolai's decision, the page waits for him. Before a release: the cases under «Not covered».
