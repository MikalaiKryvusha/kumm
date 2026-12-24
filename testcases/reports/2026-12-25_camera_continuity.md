# Camera distance across map navigation and restarting the game

> 25 December 2026 Minsk · [Plan 87, K14–K16](../../plans/87_camera_wheel.md) · [First measurements](2026-12-25_camera_wheel.md) · experimental camera 9, feature/camera-wheel-047 c46dbc3, game 1.512.105.0. Run by Codex.

## Work

Check that the map consumes wheel input and the hero's distance persists between two processes and after entering an interior. Detect both an unresponsive map and a camera change hidden by the open menu.

## Contour

Personal Full RU 0.4.6 with ray-traced water. A test save on the hidden Windows desktop and the developer remote. The only module swap is the same temporary Tweaks overlay as in the first measurements. KOMP_CALM disables AI for the test. The launcher button starts each game. Wait 32 seconds after loading. The map receives window messages. The test does not use a physical mouse or the owner's keyboard.

## Runs

From KUMM, use Python with -B -X utf8 and testcases/tools/komp-camera/continuity.py go persist1 with a fresh name for each run. The guard stops before the swap if the preference already exists. The test uses the real preference written in the first game and does not manufacture the second game's input. The first process was 23164 and the second 57704.

## Checks

K14, persist1a. One notch returned to third person at 310. Four more yielded 542.2 and a file containing 542. The active page was world map, tab 3, page 1. The minimum scale was 0.500. Three notches raised zoom to 0.675. Compared map_before.webp with map_after.webp. Closing returned to 542.2 and the file was byte-identical. The next step in the world yielded 471.5 and wrote 471. Exit 0 verified 64 files.

K15, persist1b. The module reported 471 at 00:55:53 on a new process. The test read 471 before any wheel input. The test save opens in first person. One notch returned to third person at 471.0. The next notch gave 541.7 and the file held 542. The ray module was on after the world loaded.

The first three offline checks covered a wrong map tab, a missing zoom change, a reversed zoom, both numeric boundaries, malformed preferences, a valid retry and refusal before a swap with an existing user preset.

K16, persist1b. At 00:57:04 the stand requested Wendelbek. The log recorded the world load at 00:57:17. The stand next queried the location at 00:58:23. The hero moved from (84718, -67458, 374) to (-3514, -1, 766). The requested arm still measured 541.7, the next wheel step gave 471.0 and the preference again held 471. The still shows the interior. This measures the target arm, not unobstructed physical separation from the hero.

Both processes exited normally, each save guard verified 64 files. The temporary preference moved to .work/camera_recon/persist1_distance.txt. No preference or pending script backup remained. The final independent comparison matched all 828 files and recipe 392dc2dc78ee. See .work/main047/persist1-verify.txt.

## Found

The initial camera tests moved the distance file away on every exit. The two-start case keeps the test-owned preference across processes and checks the actual view in addition to the file. The target arm is distinct from physical clearance at a wall.

## Independent review and correction

The reviewer confirmed the recorded observations and found weaknesses in the first test driver. The driver now refuses a pre-existing run folder and compares the new game.txt PID with the active game channel before requesting a quit. A numeric match alone no longer authorizes moving a setting. A matching observed file identity, timestamp and value are required, and the archive path must be free. The first restart also checks the log only once.

K14 now requires the starting zoom to equal the map minimum. K16 watches for a new load record after the travel command, then waits at least 32 seconds from observing it and 45 seconds from the command. It reads the requested distance and file before new input. The first run already met the elapsed-time requirements. The load took about 13 s and the next observation was about 66 s later. The corrected test also covers slower loads without adjusting the delay by hand.

Seven isolated checks passed, including a non-minimum map, a late arrival, different PID, early entry failure, stale folder, a valid 472 reading within tolerance, archive name collision and an unrelated replacement file. The timing control with a load after 60 seconds required a total wait of 92 seconds. The tests use simulated time and temporary files.

Cost on the first pair, from the module log. Four normal wheel calls before the map used 1 ms total and at most 1 ms in the measured action. The preference write took 1 ms. The native action reached 3 ms and other callbacks reached 4 ms. The single step after restart registered 0 ms on the coarse timer. This is not a measurement of total frame time. K9 remains open.

## Post-review repeat

persist2a and persist2b repeated the complete path on the corrected driver. Starting from the confirmed map minimum, 0.500 became 0.675 again while the saved number stayed 542. The first process ended at 01:04:43 and the second loaded 471 on startup. The Wendelbek command went out at 01:06:28. A fresh load event arrived 13.2 seconds later. The first query followed at 01:07:14. Before the first input in the dungeon the view was 1 (third person), arm 541.7 and the file held 542. One notch returned to 471.0. Both save guards verified 64 files. After exit the test preference was archived, the script was back and all 828 files matched. The machine lock was free. See .work/main047/persist2.log and persist2-verify.txt, with the corresponding persist2a/b run folders and preference.json witnesses.

## Traces

.work/camera_recon/persist1a.out and persist1b.out, runs/persist1a and runs/persist1b under .work/camera_recon, each with a separate backup, exit record, screenshots, saved hashes and game logs. The caller log is .work/main047/persist1.log.

## Verdict

Map navigation, a cold restart and the interior transition passed on this save. Same-process save reload and death are distinct cases. The previous limitations on the foreground mouse, gamepad and GPU measurements still apply.
