# Camera 176 · paired measurement plan

[Scope](../../bugs/176_DONE_komp_camera_callbacks.md). Compare 70336665c9c7 with a fresh control (4da2f2f26403) derived from that exact deployment with only PlayerCamera/scripts/main.lua set to its pinned input. Match profile, UE4SS, clock start, player and room. Desktop Play and a new protected copy of the same test data for each run. One process per sample. Active / control / control / active. Only change the camera script via the installer and leave the active recipe on exit.

Enter the sewer and stabilize in first person, no input, effects or capture tools except PresentMon during a measured interval. Check view, position and focus before and after each window. Reject drift. Record median CPU busy, median and p99 frame intervals and intervals above max(40 ms, 2 × median). Treat a difference within run variation as inconclusive. Record a failure if the budget in rule 7 is not met. Verify the 58 originals after each run and the installation again at end.
## 15 December, 05:20 Minsk · measurements

Evidence under .work/komp112/perf176. The installed Full RU is the active recipe 70336665c9c7. The fresh control 4da2f2f26403 differed only in PlayerCamera/scripts/main.lua, sourced from inventory116. The launcher verified one replacement each way. Both recipes passed the 771-file digest check. Each run restored all 58 protected files. Primary monitor at 3840 × 2160, first person in the sewer, positions (5487, −2921, 9923) and (5492.6, −2920.8, 9998.9), yaw −180°. Identical before and after readbacks. No calls during the 30 s PresentMon windows. Each window had one swap chain, the correct process ID and foreground at both boundaries. The script does not prove uninterrupted focus between samples. No voice or other agent tasks in the measured interval.

| Run | Camera | Frames | FPS | Median frame ms | Median CPU busy ms | p99 frame ms | Worst ms | Hitches |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| a3 | current | 3079 | 102.71 | 9.736 | 9.394 | 11.446 | 13.260 | 0 |
| b3 | original | 3017 | 100.66 | 9.877 | 9.548 | 13.423 | 24.228 | 0 |
| b2 | original | 3021 | 100.82 | 9.847 | 9.520 | 13.251 | 22.554 | 0 |
| a2 | current | 3041 | 101.40 | 9.848 | 9.481 | 12.300 | 18.233 | 0 |

All four runs exited 0. Recheck with python -B -I -X utf8 .work/komp112/perf176/measure.py. Total 12,158 intervals. Pooled FPS across each pair 102.05 vs 100.74. Mean per-run median MsCPUBusy 9.4376 vs 9.53415 ms. The two current medians were below both controls. No measured regression for this scene. The small difference is not a general speed guarantee. No estimate for combat, wide outdoor scenes or the effect of other changes. The first current sample preceded a long launch interruption, the second followed the two controls.

Excluded launches are documented in [187](../../bugs/187_komp_benchmark_startup.md). None supplied frames. After adding a gate on the current menu readiness log and a responsive window, both controls and the final current run completed normally. No evidence that callback collection by itself caused a hang.
