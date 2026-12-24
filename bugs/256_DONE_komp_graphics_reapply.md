# FPS after visiting graphics options · Full RU 0.4.1 development

> ✅ **DONE, public since pack 0.4.2, KrinikOblivionGraphics.** The section at the end says how it was verified, the status lines below are history.

[OWNER] 21 December 2026 19:00 Minsk · «проверь это  кейс. Загрузиться - низкий фпс. Открыть настройки графики, ничего не менять там, закрыть настройки - высокий фпс».

## Plan

- [x] Guard the latest save and graphics files. Reuse the hill view in .work/sprintfov/hill, quicksave SHA-256 0A2803FA44D7FCE4F82A1F50CC6DFB82C6420B145582BB57BE66120672E4F8C4. Do not lose later progress.
- [x] Desktop Play, wait for a fresh load marker and 30 seconds in the same still view. Measure frame intervals, GPU busy time and focus. Log camera and rendering variables outside timed intervals.
- [x] Compare the unchanged view after entering the graphics tab and leaving without edits. Check menu state, camera, weather, focus and persisted settings. Repeat on a fresh process with a non-graphics pause control. Reject any sample that lost focus or changed scene. No changes to player preferences.
- [x] Compare actual results with the reported improvement. Distinguish correlation from confirmed cause. Do not force a graphics setting on the basis of these observations.

Preliminary observation on PID 12536. r.SSR.Quality was 3 before and 1 after the owner's visit. r.Water.SingleLayer.SSR stayed 0, software Lumen remained active and DLSS scale was 66.7 percent. The camera view changed. PresentMon at 19:00 captured a background window, excluded.

## Confirmed on 21 December 2026 · baseline before the fix

Two desktop Play runs on Full RU development recipe dc44208c3700. PresentMon 2.6.0, dominant swap chain, 10 seconds per sample, process focus checked every 45 ms. Loaded through Continue, held still for 32 seconds after the load marker. First person, iron bow drawn, camera 72544.91, -103112.92, 1275.88, yaw 84.83, pitch -5.04, FOV 85.00, overcast. Game time progressed. No settings selected or applied. Directories .work/sprintfov/graphics and .work/sprintfov/pause include menu frames, raw CSV, summaries, camera state and variable reads. Exits 0. Both 64-file backups matched after exit with no additional save or config files.

| PID and stage | FPS | Mean frame ms | P99 ms | GPU busy ms |
|---|---:|---:|---:|---:|
| 39352 loaded | 39.14 | 25.552 | 29.983 | 25.278 |
| 39352 after opening Graphics and closing | 63.63 | 15.716 | 20.034 | 15.560 |
| 31360 loaded | 39.21 | 25.503 | 29.777 | 25.233 |
| 31360 after Save/Load tab only | 39.15 | 25.543 | 29.328 | 25.288 |
| 31360 after Graphics | 64.56 | 15.489 | 19.381 | 15.331 |
| 31360 replay eight Rabbit values | 39.00 | 25.639 | 29.666 | 25.372 |
| 31360 change Nanite only from that replay | 53.31 | 18.758 | 21.843 | 18.600 |
| 31360 then restore menu view distance | 53.21 | 18.795 | 22.585 | 18.637 |
| 31360 menu values plus dense grass only | 59.99 | 16.669 | 22.469 | 16.439 |
| 31360 menu values plus denser foliage only | 63.91 | 15.648 | 18.756 | 15.483 |
| 31360 recovered all 72 menu values | 63.78 | 15.679 | 18.924 | 15.512 |

The separate grass.csv sample was discarded when the idle orbit began. Restored the original camera before dense.csv. Do not add isolated FPS changes together. Changes were already present inside the graphics tab. Ordinary pause changed none of the 72 variables. Loaded graphics group values matched the player's choices throughout.

| Variable | Startup | Graphics tab | Rabbit main.lua line |
|---|---:|---:|---:|
| foliage.DensityScale | 1 | 0.8 | 17 |
| grass.DensityScale | 2.4 | 0.8 | 18 |
| r.AmbientOcclusionLevels | 3 | -1 | 23 |
| r.AmbientOcclusionRadiusScale | 1 | 1.5 | 24 |
| r.AmbientOcclusionMaxQuality | 77 | 30 | 25 |
| r.Nanite.MaxPixelsPerEdge | 0.5 | 1.5 | 43 |
| r.Streaming.LimitPoolSizeToVRAM | 1 | 0 | 47 |
| r.ViewDistanceScale | 5 | 0.8 | 55 |
| r.SSR.Quality | 3 | 1 | independent |

The first eight are literal startup writes in RabbitsRealLightsAndLandscapes/scripts/main.lua. Replaying only those eight reproduced the slow state with SSR still at 1. Reapplying the menu values recovered the higher rate. Evaluate removing the conflicting overrides in a test build, keeping the mod's lighting changes. Recheck both languages, more than one graphics preset, a second scene and the same camera before release. No evidence that this explains every FPS drop.

## Local fix · [GitHub issue 2](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/2)

[OWNER] 21 December 2026 19:29 Minsk · «и заводи issue в github - это проблема что мод неконтролируемо переопределяет графику». Opened the issue in KOMP and verified its body. [Plan and decisions](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · [verified results](../testcases/reports/2026-12-21_komp_graphics257.md). The startup override conflict is fixed in the local development install. The independent SSR difference remains. Keep the public issue open for release verification.

## Ultra reference · 21 December 19:22 Minsk

[OWNER] 19:23 Minsk · «мы вообще можем переопределять модами то, что икра считает Ультра, Высоко и так далее - цифры, которые задаются этими уставками». Feasibility question only. [Epic scalability groups](https://dev.epicgames.com/documentation/unreal-engine/scalability-reference-for-unreal-engine) support per-level settings. [Oblivion example](https://www.nexusmods.com/oblivionremastered/mods/3585) and [packaged Windows override](https://www.nexusmods.com/oblivionremastered/mods/3031?tab=docs). Test the user Scalability.ini layer or one composed override for the pinned Windows configuration. Resolve competing startup writes before measuring, test each group independently, reload and reopen the graphics menu. No new preset values approved or installed.

Read the installed OblivionRemastered-Windows.pak in order, Engine/Config/BaseScalability.ini, OblivionRemastered/Config/DefaultScalability.ini and OblivionRemastered/Platforms/Windows/Config/WindowsScalability.ini. No additional Scalability.ini found in mod paks. At quality group index 3, ViewDistanceScale is 1, foliage and grass density are both 1, Nanite.MaxPixelsPerEdge is 1 (Effects), the three AO settings are -1, 1 and 30 (Levels, RadiusScale, MaxQuality) and LimitPoolSizeToVRAM is 0. DefaultScalability overrides the engine's generic AO cap of 100. These are configuration values. The timed runs above used a mixture of levels 2 and 3. They do not measure Ultra FPS.

## Close only after release

[OWNER] 21 December 2026 22:19 Minsk · «оставляем открытой, да, когда релиз с фиксом выпустим, тогда закроем только» · «это будет нескоро». Keep [issue 2](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/2) open until a published mod pack contains the fix. No date assigned. Verify persisted settings, pause control, the unchanged Graphics visit, restarts, quality levels, both Full localizations and Fixed before closing. A local fix alone does not close it.

## 22 December · 0.4.2 candidate

Equal frame rate before and after the Graphics page on the hill, in Bruma and at the pond. 72 variables read, only the independent r.SSR.Quality changes. [Report](../testcases/reports/2026-12-22_komp042_game.md). A second quality level is open.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the lighting mod that wrote eight numbers of the graphics at every start is replaced by a module of our own.
- Where: public since pack 0.4.2, KrinikOblivionGraphics.
- How verified: the same frame rate before and after the page of graphics on the hill, in Bruma and at the pond, 72 numbers compared, [Full RU](../testcases/reports/2026-12-22_komp042_game.md), and on Low in [Full EN](../testcases/reports/2026-12-22_komp042_game_en.md). Public issue 2 is closed, [release](../testcases/reports/2026-12-22_komp042_final.md).
