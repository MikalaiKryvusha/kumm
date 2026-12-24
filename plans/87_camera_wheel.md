# Plan 87 · Camera distance while turning the wheel

> 25 December 2026 Minsk · [Pack 0.4.7](../../OblivionRemastered/plans/182_komp047.md) · private 0.4.7 plans/NEW_camera_wheel.md and researches/NEW_camera_wheel.md · [first look](../testcases/reports/2026-12-22_camera_wheel_look.md)

## Goal and acceptance

Three quick notches move the camera by three steps. It stops at the requested distance without a jump or rebound. A menu owns its input. The personal build, water and original saves stay intact. Treat this as feature development.

- [x] Run the existing preflight and compare the camera module with the merged branch. K0–K10 depend on the stand recognising a notch and reading the active state.
- [x] K11. Record the arm at every frame of a short burst of three notches 90 ms apart. Use the actual enhanced input action. Check for intermediate values, no reversal or overshoot beyond one unit and the expected end distance within one unit. Report settling time relative to the final input, distinguish frame sampling from proof of the 0.3 s target. No continuous work in the mod.
- [x] K12. Repeat in reverse. Reject a missing notch, a jump, three instant steps, an overshoot, a reversal and an incomplete trace in the stand test. Keep K4 and K10 open if Windows input is unavailable or the menu is not proven open.
- [x] On a hidden desktop, run the real camera module against a test save after 32 seconds still. Check the log, controls, frames and persistence. Diagnose failures and retest. Check the restored script, saves and all installed files. One independent review of the completed batch.

- [x] K13. In w0015 through w0033 the hero disappeared at the 1000-unit end although K7 read 1000. Compare actual distance from the pawn, camera rotation and a still at 100, mid-range and 1000. Turn the view at the same spot. Distinguish an obstruction from a broken limit. Never disable wall collision.

Open follow-ups in the parent plan include walls, map, books, gamepad, mounts, reload and foreground frame time. Distances and speed remain provisional until the owner tries them.

[Run log and limits](../testcases/reports/2026-12-25_camera_wheel.md). The pre-hook and native view transitions are timed differently. Keep the 1 ms criterion open for the entire input path.

The post-review control w0044 exited normally. Its status is PARTIAL. K5 physical input and K9 whole input time still require an interactive foreground run. The camera code stays in feature/camera-wheel-047 pending that work.

## 25 December · map, persistence and travel

[Camera plan](../../OblivionRemastered/plans/182_komp047.md) · acceptance 4 and 5 in feature/camera-wheel-047 plans/NEW_camera_wheel.md. Use the existing hidden desktop, disk lock, save overlay and game remote. The clock starts only after the load. Keep the primary installation on personal 0.4.6 with rays.

- [x] K14. From third person, turn four steps away and wait for storage. Open the world map with the game's own action. From minimum zoom send window wheel input at the map, observe the actual zoom value and window, then close. The requested arm and saved value must be unchanged. If no map input is observed, report a partial result. Verify the next world step still works.
- [x] K15. Leave the actual distance file in place between two separate guarded launches. Check the log, requested arm after returning to third person without an extra zoom step and the stored number. Verify the local file belongs to this test before removing it. Abort if an existing player preset is present.
- [x] K16. Travel into Wendelbek and wait at least the 45 s remote interval and 30 s after loading. Require evidence of a location change and the retained distance. Test one step after arrival. Verify two save restorations, two normal exits, the original script and installed receipt.
- [x] Correct any observed failure, repeat the affected path and record the coverage, including map focus on a hidden desktop. Use the same maps and presets for a negative control and a retry. Independent review covers this new batch.

[Map, restart and travel evidence](../testcases/reports/2026-12-25_camera_continuity.md) · testcases/tools/komp-camera/continuity.py.
