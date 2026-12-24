# Camera distance · the mouse wheel and view action

> 25 December 2026 Minsk · [Plan 87](../../plans/87_camera_wheel.md) · [Cost investigation](../../bugs/306_komp_camera_notch_cost.md) · Codex. Feature work only.

## Work

Measure motion and the processing cost of the new camera. Protect menu navigation, save the requested distance and preserve the personal build.

## Contour

Steam 1.512.105.0, installed 0.4.6 Full RU personal ray build, separate test save, hidden Windows desktop. The stand prepends the camera from feature/camera-wheel-047 to the installed Tweaks script for one run and restores that script and saves afterwards. It does not replace the pack. The scene remote waits for a load and 32 seconds still. No GPU or end-to-end frame rate claim.

## Runs

The camera row of testcases/tools/komp_queue047.py ran with a new prefix each time. The module before the first run was 4a49890. The numbers below are local diagnostic revisions of KrinikCameraDistance, not release numbers.

| Prefix | Run | Module | Observation |
|---|---|---|---|
| cama | w0015 | 4 | Walked all states. A mixed clock reached 5 ms. The window message did not switch view. |
| camb | w0020 | 5 | Caching did not meet the limit. Mapped action reached the controller four times, window message zero. |
| camc | w0025 | 6 | Changed the incoming camera row and the active state. A wheel group with eight calls also produced eight settings callbacks. |
| camd | w0029 | 7 | Suppressed the synchronous echo. Wheel-action maxima 3, 2, 2, 1 ms. |
| came | w0033 | 8 | Let the game handle the native transitions at the near end. Three notches changed 310 to 471.5. Five wheel groups each peaked at 1 ms in the timed handler. |
| camf | w0037 | 8 | K13 compared world-space position and the requested arm. The same save and module were used. |
| camg | w0044 | 9 | After review. Three activated states, six timed wheel groups and both bursts passed. PARTIAL for physical input and end-to-end cost. |

## Checks

The test traced three wheel inputs 90 ms apart and the reverse direction, one target arm sample per frame. In w0033 the arm settled by 192 and 185 ms after the final input, with 52 and 60 samples. Returning to the original distance gave 326.9. The file held 327 after rest. Ctrl and the weapon key changed the active state without moving the arm. Inventory and the open shortcut wheel kept the distance. The four mapped view actions alternated first and third person. The physical button is still unproven.

The offline model initially passed 19 cases and detected 25 broken variants. After review it passed 22 cases, with the same 25 mutations. The frame reader caught missing input, a jump, three separate jumps, overshoot, reversal and truncation in both directions. The missing-button-message fixture distinguishes no game event from a broken handler. No active input or false green was substituted for a blocked physical test.

## Found

The K7 number alone is insufficient. At the requested distance of 1000 the player was absent in the original view in all five stills. K13 therefore measures actual separation at the same spot in four directions. The sample records spring arm target, horizontal separation, height, pitch, yaw and camera position. Do not disable native collision to make a number pass.

The game clock for the normal wheel handler peaked at 1 ms in w0033. The same file records native transitions separately at up to 3 ms and other callbacks at up to 4 ms. The timer around the Lua action excludes the pre-hook and time inside the original input function. A K9 pass is evidence about the measured part alone. The stand uses messages to a hidden game window for wheel input. The first middle-button message reached neither event, so the four mapped actions were tested separately. The physical button remains open even if the stand prints ALL PASS.

In w0037 the view facing away from the cave had just 69.1 horizontal units available at target 1000. Looking back towards the door placed the camera over open ground, 954.3 units from the hero horizontally. At the same pitch of -15 degrees, turning left or right gave 89.6 and 54.0 units. Checked the stills. The hero stands at the door in turned_1.webp. The live results are consistent with camera obstruction. The module does not disable collision. This location cannot be used to select the owner’s preferred distance from a single angle. The final movement and reversal settled within 192 and 181 ms. Native transitions took up to 3 ms in this run.

All seven runs had normal exits and verified 64 files after restoring the test save. The final independent comparison found all 828 files of the personal build intact. The game log recorded water by rays on after loading. The experiment is confined to the feature branch.

## Independent review and correction

- Reproduced a refused camera update at 940. The module had committed the maximum before the engine accepted it. The module now commits after a successful send and restores the active state on failure. The tests repeat a refused step at 940 and 105, check the on-disk number and the first accepted step at both limits.
- A state entered during the three-frame delay on restart had the game’s default 140 instead of the saved 620 in the model. The restart now keeps the local controller immediately. The delayed pass retries a late camera and stops after three attempts. A real death and reload still need observation.
- The reviewer supplied a trace of three instant jumps that passed the earlier test. Require intermediate frames for each step. Two supplied controls now fail in the expected way. All twelve real traces before this correction still pass.
- K3 now compares the activated states. The presence of 20 state objects did not prove 20 transitions. K5 reports physical input separately from the mapped action. K9 reads the log after both bursts and the file write. A timing boundary between samples is inconclusive. The runner and queue preserve partial outcomes and release the lock, covered by test_komp_queue047.py.

## Final control

w0044 recorded 63 and 60 samples. After the last input, the requested distance settled within 188 ms and 186 ms. K13 reproduced the four horizontal separations in w0037. The K3 log reports three activated states out of 20. The Lua action in K9 had 54 calls in six groups and a maximum of 1 ms. The native branch peaked at 3 ms, other callbacks at 3 ms. No runtime error was logged. The queue reported PARTIAL and returned 3 at 00:48:02, as required for the two unverified boundaries. The test game closed normally and restored the files. See .work/game047/camg/summary.txt and .work/camera_recon/w0044.out.

## Traces

.work/camera_recon/w*.out and .work/camera_recon/runs/<run> contain the actual trace, shots, exit.txt and verified.txt. The queue logs are under .work/game047/<prefix>. The run record is authoritative over a summary printed by the harness. Plan 87 tracks the missing scenarios.

## Verdict

The normal distance and motion tests have run. Physical middle click, gamepad, conflict with Enemy Threat, book and map input, reload, horse and foreground performance still need real cases. The owner chooses the final range and speed.
