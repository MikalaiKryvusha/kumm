# Test run report — first look at the camera distance on the wheel

**Created:** 2026-12-22 18:44 +03:00 · **Run by:** Claude Opus 5.6, seat `camera` · **Version/build:** development build d88877e75c2e, Steam 1.512.105.0

## 1. Work

Questions of the research `researches/NEW_camera_wheel.md` in the branch `feature/camera-wheel` of OblivionRemastered, before any mod code. The module itself did not run in this session.

## 2. Contour

The owner's installed game, Full RU, 4K, the last save, through the launcher's Play. Saves and settings backed up and returned by `komp_run.ps1`. The remote KompScene carried the probes.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| cam1 | 2026-12-22 18:35 +03:00 | `komp_run.ps1 -Name cam1 -Who kumm-camera -Out .work/camera_recon/runs`, `komp_enter.py`, `komp_camera_probe.py … names, states, listen, wheel`, `try1.py` to `try4.py` in `.work/camera_recon` | 0 · 64 files equal · 678 installed files equal to the receipt |
| offline | 2026-12-22 18:44 +03:00 | `lua testcases/tools/komp_camera_distance.lua <module> mutants` | OK |

## 4. Checks

Hygiene: the module's check without the game, 12 cases pass and 15 broken variants fail.
Functional run: the wheel and keys were real input in the live world. Read: view, arm length and camera distance frame by frame, the log lines of the hooked events.

| Case | Status | Observation |
|---|---|---|
| A notch in the world | pass | `MouseWheelUpInput` once per notch. The game walks first person, 170, 310 and back |
| A notch with the inventory open | pass | the event does not come. Menu seen on `inventory_wheel.webp` |
| Holding the game's reaction | pass | three notches, the view unchanged, the direction read as -120 and 120 |
| A smooth move | pass | 170 → 600 in about 0.3 s after `OverrideTransitionDuration(0.4)` |
| Four quick notches and a reversal | pass | one continuous move, no step backwards |
| Sneaking, drawing and putting away the weapon at 500 | pass | the arm stays at 500 in three states |
| First person and back | pass | back at 500 in the next frame |
| Sprint | blocked | W with Shift did not change the state, the binding was not checked |
| A picture at 1000 units | blocked | the inventory was still open, only the number was read |

## 5. Found

- Writing the arm length directly makes the camera tremble, the game sets it back every frame.
- Settings sent again without a time of their own make the arm jump.
- `ToggleSneak` wants one parameter. Called without it, the probe stopped half way. The case was repeated with the real key.
- `komp_enter.py` stopped at the menu because the game was not in front. The entry was finished by `go_on.py`.

## 6. Traces

`.work/camera_recon/runs/cam1`: hashes, log, two frames. Probes in `.work/camera_recon`.

## 7. Verdict

partial — the way is found and every number the design needs was read. The module has not run in the game.
