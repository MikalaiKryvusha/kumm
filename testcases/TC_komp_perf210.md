# OblivionPerfFix 2.1.0 in both editions of 0.5.0, and the report to its author

> **Created:** 2026-12-27 · coordinator 16
> **Parent:** [OWNER] 27 December 2026 01:17 Minsk · «Нужно бенчмарки гонять новой версии его перфоманс фикса на наших сборках 0.5.0 Полной и Пофикшенной ванили, и писать автору расширенный отчет о тестировании» · [plan 187](../../OblivionRemastered/plans/187_epic186_phase1_trial_run.md), line I
> **Status:** ✅ run on 27 December 2026, [report](reports/2026-12-27_komp_perf210.md), sent as [issue 131](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/131). Open: a full chest and a trader (B4), «Облики» (C10), his own ray traced water at the level High (E1), the walk of ten minutes (E6)
> **Before it:** [2.0.1](TC_komp_perf201.md) with [report](reports/2026-12-12_komp_perf201.md) and [issue 85](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/85) · [2.0.2](reports/2026-12-19_komp_perf202.md) with [issue 110](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/110)

**Goal, Achieve:** the author learns what 2.1.0 does on an NVIDIA card and beside a big pack with UI mods, two things he names as untried. We learn whether 0.5.0 may go out with it.

**Accepted when:** both editions have two kept pairs of flights, every row below has pass, fail or «left out, because», and one issue «Benchmark result: 2.1.0 …» stands at the author with both kit reports, read back from the page.

## Contour

Candidate p16 of 0.5.0, private 0133561, Russian text, both editions, installed by the launcher. Steam 1.512.105.0, Ryzen 7 5700G, 32 GB, RTX 5070 Ti, the driver read on the day. The author's kit 2.1.0, `.work/perf210/kit`, SHA-256 878a3cc04915a90b, as GitHub names it. His own settings, 3840 x 2160, read before every flight. Differences from the earlier rounds, to be said in the report: the pack is 0.5.0 and not 0.4.0, the hero stands 30 s in the loaded world before the flight, house rule 7.

A quiet machine: nothing heavy of ours runs, no composition, no film cutting. The screen is ours since 01:00. Hidden or in front is written down for each round, one way for all flights.

## A. Flights over the Imperial City, scenario showcase

Stock is the DLL with every switch off but FrameRateLimitAtStart, as before. Pairs alternate. A pair with a warning of the kit about other processes is flown again, both names stay in the report.

| Case | Edition | Sides | Flights |
|---|---|---|---|
| A1 | Fixed Vanilla | stock, 2.1.0 | 2 pairs |
| A2 | Full, water without rays, as in issue 110 | stock, 2.1.0 | 2 pairs |
| A3 | Fixed Vanilla | 2.1.0 with the author's list «everything 2.1.0 switched on, off again», 2.1.0 | 2 pairs |
| A4 | Full | the same two sides as A3 | 2 pairs |
| A5 | Full as Nikolai plays it, our water by rays on | the same two sides as A3 | 1 pair, a second one when they differ by more than 5 % |

A3 to A5 are the direct answer «what is new in 2.1.0» with one DLL, by `-FixIni`. The list stands in the notes of 2.1.0, «If something got worse». The two crash guards stay on. Read: fps, 1 % low, worst frame, hitches, frames of 33 ms and more, Game, Render and GPU ms.

## B. What a player feels, longest frame of the click, Full with our UI mods under UE4SS

One start with the six menu keys at 1 and one with them at 0: PauseOpenPageFirst, CharPageAhead, TabPageAhead, SettingsPagesSpread, SlateCloseFast, OldRowsSlim. In each start ten calm repeats.

| Case | Action |
|---|---|
| B1 | Escape, the menu opens |
| B2 | first and second click on «Графика», our nineteen sliders and the row of the rays are all there with their values |
| B3 | the settings close after a look at every tab |
| B4 | a full chest and a trader open |
| B5 | inventory, magic, map with all quests, character, one after the other |

## C. What has to look right

| Case | Seen |
|---|---|
| C1 | The start: main menu, no box, no new dump. The log names no fix without its place, or the report names it |
| C2 | A late main thread, `testcases/tools/komp_late_start.py`, 4 s: the menu comes. This is issue 128 in his own build |
| C3 | LoadingScreenKeepsMoving on an NVIDIA card: a load, a door, a fast travel, film of the icon with the key at 1 and at 0, no flicker, no hang |
| C4 | The clouds at the bridge with three arches, CloudEmptyLayerFix 0 and 1, camera 71400, −78500, 1100, 73°, −7°, Clear, noon, twice each. He asked for this repeat in issue 110 |
| C5 | A lake with a raised bow, WaterReflectionFogFix 0 and 1 |
| C6 | Trees at a shore in water by rays: our true meshes, his RayTracedLeavesFix, and the frame time of both. Mode and price are in `WaterRays.lua` |
| C7 | A ray traced reflection under a closed sky, RayHitCloudShade 0 and 1 |
| C8 | MenuCloseExposureFix on a road at night: brightness of the frame before the menu and 0.4 s after it |
| C9 | Chameleon with a bow behind a fast travel |
| C10 | Our own mods beside it: slow motion of the wheel and of a kill, the FPS counter, the alchemy filters, «Облики» |

## E. Experiments, more than the formal benchmark

[OWNER] 27 December 2026 01:24 Minsk · «Ну и можем не только формально его бенч погонять, а и поэкспериментировать. Поставить его свет, поставить наш свет, меню пооткрывать, сундуки пооткрывать, воду проверить, отражения в воде, тени под деревьями, наснимать ему логов, трейсов, производительности отчетов, гифок, снимков сравнения графики»

[AI] «His light» is read as his ray traced water, WaterReflectionRayTraced=1 with WaterFarTrees and RayHitSunReach, and as his repairs of the light, «our light» as our row «Трассировка лучей в воде», KrinikOblivionGraphics, WaterRays.lua. [/AI]

Never two owners of the water at once: his key at 1 only while our row is off, and the other way round. Between two states the game is started anew when a key asks for it. Same save, camera, hour, weather, 3840 x 2160, a hero who stands, 30 s before a number is taken.

| Case | Places and states | Kept for him |
|---|---|---|
| E1 water, four states | screen space · his rays · our rays · our rays with Nanite.Mode 0 and his leaves. Lake Rumare with the Imperial City at golden hour, the stone bridge, the swamp at Leyawiin, a pond under trees. With and without a raised bow | one still per state side by side with letters, the GPU ms of each, one loop of 5 s where the hero turns with the bow |
| E2 shadows under trees | a pine wood and a birch wood at noon, «Lumen Hardware RT» on, RayTracedLeavesFix 0 and 1. The same with the software light, where nothing may change | two stills and the difference in brightness by number, he says 6 to 8 % |
| E3 a closed sky | shore with trees under heavy clouds, RayHitCloudShade 0 and 1, wet stone and armour too | stills |
| E4 menus and chests | cases B1 to B5, filmed | one loop for a menu that got faster or broke, the table of longest frames |
| E5 loading screens | C3 | one loop at key 1 and one at 0, the stops in ms |
| E6 a walk of ten minutes | Imperial City, a wood, a lake, a dungeon, one fight, one conversation, both editions. The way a player plays | the frame log of his mod, the PresentMon CSV, every hitch over 50 ms with its place |

**What goes to him:** `OblivionPerfFix.log` of each kept start, `OblivionPerfFix-gpu.txt`, a crash or hang report if one came, the frame logs and PresentMon CSV, both kit reports with `result-*.json`, stack samples of a flight by `-Stacks` when a hitch has no name, the comparison sheets, the loops. Trace: Unreal Insights first tried with `-trace=cpu,gpu,frame`, a shipping build may refuse it, then the report says so.

**How it gets there.** GitHub takes no file through `gh issue create`, so pictures, loops and one archive lie in the public repository of the pack, `docs/perffix-2.1.0/`, and the issue links to them by commit. Before the push every text file is searched for the account name, home folders, receipts and mail, every picture is looked at in full size. A loop is a WebP of 5 MB at most, a sheet has its states written into it in English.

Order inside one start: a state is set, read back out of the game, still, number, next state. A state that could not be read back is not in the report.

## D. The report

1. One issue in English, title as before: «Benchmark result: 2.1.0 at 4K in two Krinik Oblivion Mod Pack 0.5.0 editions …».
2. First the clearest change in one sentence, then the table of both editions, the single flights, what is new against 2.0.x by A3 to A5, then the part he could not try himself: NVIDIA, UI mods, UE4SS. Then the clouds.
3. Setup, every flight left out and why, both kit reports folded, the `result-*.json` of the kept flights in one archive.
4. A fault found on the way is an issue of its own with steps, never a line inside this one.
5. No name of a folder, no account name, no receipt of ours in it. Read the page back, open every picture.
6. The numbers go into our report `testcases/reports/<date>_komp_perf210.md`, and only seen ones into the notes of 0.5.0.
