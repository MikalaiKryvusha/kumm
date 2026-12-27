# Test run report — KOMP trailer 3 and the next Full batch

**Created:** 2026-12-12 23:58 +03:00 · **Run by:** Codex · **Version/build:** 0.4.0 Full RU

## 1. Work

[Cases](../TC_komp_trailer3.md), [shots](../../../OblivionRemastered/plans/94_trailer_3_shots.md) and [owner copy](../../../OblivionRemastered/plans/93_trailer_3_captions.md). Confirm the spectator match, camera move and composition, capture, bilingual render, candidate intake and restoration. EXP-0661 requires the actual window size. EXP-0662 requires reading the consumer of a change. EXP-0479 requires looking at recorded frames.

## 2. Contour

Windows, installed Full RU, temporary UE4SS development stand in .work/komp_research/quest_actions. Disposable characters, real game window via gfxcapture. REAL WORLD: the active remote display provided 1920×1080 SDR. Desktop scale unchanged. The older 4K films are separate. No live performance conclusions from these captures.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-12 22:45:32 +03:00 | `powershell -NoProfile -File .work/komp_research/newcontracts.ps1` | First stand, real widget text and scripted spectator match. |
| 2 | 2026-12-12 23:18:56 +03:00 | `Send-Bench 'film3 11 16 74700 -63800 6630 23 -12 88100 -37000 1270 -2 -11 3550 -1370 120'` | Island 03. |
| 3 | 2026-12-12 23:32:33 +03:00 | `Send-Bench 'film3 7 19 62787 83194 5092 286.4 -8.8 57833 88829 2480 250 -6 497 719 -314'` | Well 11. |
| 4 | 2026-12-12 23:47:37 +03:00 | `powershell -NoProfile -File tools/Run-Benchmark.ps1 -Scenario lanterns -Label lanterns -Pass perf -After keep -Session fresh -Profile own -NoWarmup -Pin -MaxRestarts 0` | From quest_actions with KOMP_PROFILE=full and direct launch. PSO wait 66 s, live rider, collision check. |
| 5 | 2026-12-12 23:53:49 +03:00 | `python -X utf8 F:/ai_sandbox/KUMM_TEMP/film3/sources/render.py master RU EN` | 0. All three outputs decoded. |
| 6 | 2026-12-12 23:55:24 +03:00 | `powershell -NoProfile -File .work/komp_research/stoptest.ps1` | Settings and two rolling saves restored. Verified the original Plugins.txt before removing the exact test ESP. |

## 4. Checks

Hygiene: Checked links, scene timings, WebP title and plates, git diff whitespace, and FFprobe metadata.

Functional run: Launched both test sessions. Read the UMG dialogue and announcer text, fighter movement, real camera and weather state, latency of streaming, overlap of lamps in game, both contact sheets from final output and PotPlayer title for the RU cut. All 647 installed files verified against the receipt after closing the stand.

* Pass. In ChorrolArena after preparing the normal spectator quest on a disposable character, both fighters moved through the opened gates and fought in arena05. The two misleading cells ICArenaSpectators and ICArena produced a creature test and an empty arena. The user path to betting and repeat champion fights was outside the capture check.
* Pass. Lake view compared at 80° and 85°. Scripted frame interpolation, independent heading and optional focus tested. IslandGlide lost distant terrain. Placing the player near the midpoint and warming the route kept the terrain visible. The guard checked World Partition, the current world's requested, loaded and visible counts, pending work, PSO, travel, loading screen, HUD and frozen state. At the well the initial 112 pending levels cleared. This does not measure texture mip residency. Preserve the angle data and source files in film3.
* Pass. 2663 frames per film, SDR matrix BT.709, identical AAC stream (SHA-256 starts b1b134290d4184d6). 14 caption intervals in each language. Viewed the five caption-free shots and both title cards. Final music tail quiet from 107.11 s. No three-frame hold detected inside the moving sequence at a mean consecutive luma change below 0.12 on the reduced frame scan.
* Partial. No visible torch carried by the mounted guard. The city bridge view does not clearly establish pedestrians. The final master does not establish 4K delivery. The 77 to 1 stall result does not verify the absolute claim retained from sheet 93.
* Partial. Source archives inspected, 22 decision notes recorded. Only the road lights were loaded temporarily. Other additions require integration and a combined smoke.

## 5. Found

- [Overlapping road lights](../../../OblivionRemastered/bugs/06_lanterns_lumiere.md) in the temporary trial. Twelve close identical-model pairs recorded, one signpost overlap verified by sight. The active installation is restored.

## 6. Traces

- `F:/ai_sandbox/KUMM_TEMP/film3/sources/` contains the separate captures, render.py, routes.json, stream-wait.ps1, stream.log, captionSample.webp, RUcheck.webp and ENcheck.webp. The camera extension is in `.work/komp_research/quest_actions/mods/ue4ss/OblvBench/Scripts/bench.lua`. Initial copy in film3/before.lua. Render again from KUMM via `python -X utf8 F:/ai_sandbox/KUMM_TEMP/film3/sources/render.py captions master RU EN`.
- `.work/komp_research/batch91/` holds 21 downloaded archives. [Decisions](../../../OblivionRemastered/researches/92_mod_report.md). [Screen evidence](../../../OblivionRemastered/releases/0.4.0/comparison/lanterns91/overlap5.webp).
- `F:/ai_sandbox/KUMM_TEMP/film3/films/third/` contains the local cuts and previews. Earlier films untouched.

## 7. Verdict

partial — the three local films pass decode and composition checks. Final owner review, the full batch and its light compatibility work remain open.
