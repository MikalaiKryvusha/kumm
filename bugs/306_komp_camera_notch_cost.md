# Bug 306 · spikes while turning the camera wheel

> 25 December 2026 Minsk · [Plan 87](../plans/87_camera_wheel.md) · Oblivion Remastered 1.512.105.0, personal 0.4.6 Full RU, experimental camera from feature/camera-wheel-047.

## Symptom and reproduction

K9 asks for at most 1 ms on the game thread on a notch. Run the camera row of komp_queue047.py with a fresh prefix on the hidden desktop. Wait 32 seconds after loading. The distance, attempt count and maximum cost are recorded on the next save after the wheel rests. No claim about frame rate from a hidden desktop.

## Attempts

- w0015. The module visited every state and parameter on each notch. A mixed counter that also included other actions peaked at 5 ms.
- w0020. Cached settings, reducing traversal but retaining all the reads and writes. The mixed counter still reached 4 ms.
- w0025. The game applied a row through SetCurrentCameraSetting. Listening there protected the next transition without walking all states. Wheel-only groups peaked at 2, 3, 3 and 2 ms. The callback also ran when the mod sent its own row. The intervention for the next run is ready but not verified.

## Knowledge base

- [UE4SS RegisterHook](https://docs.ue4ss.com/dev/lua-api/global-functions/registerhook.html). “Callbacks are triggered when a UFunction is executed.” The native pre-hook includes calls issued from the module itself.
- [UE4SS FindFirstOf](https://docs.ue4ss.com/dev/lua-api/global-functions/findfirstof.html). “The FindFirstOf function will find the first non-default instance of the supplied class name.” That lookup is unnecessary when the local controller was already identified on adoption.
- [MSVC clock](https://learn.microsoft.com/en-us/cpp/c-runtime-library/reference/clock?view=msvc-170). “The clock function tells how much wall-clock time has passed since the CRT initialization during process start.” The stated frequency is 1000. Treat the observed Lua millisecond values as quantized elapsed time, not processor cycles.

## Hypothesis and experiment

apply sends a row, the pre-hook receives it again and searches for the controller. In w0025 the last group had eight wheel calls and eight other callbacks. Suppress only the synchronous echo of a row already changed, release the guard even on an exception and reuse the validated controller of the current camera. Verify that native changes still reach the hook when drawing a weapon or sneaking. Compare repeat runs on the same save and log other calls separately. Keep the 1 ms criterion. No product decision is needed for this change.

## Follow-up

- w0029. Skipping the reentrant notification and retaining the last local controller gave eight calls in 1 ms total for the final movement. Groups that included a view switch still peaked at 3, 2 and 2 ms. The callback count was zero for the last two groups.
- w0033. The game itself handles First to Close and Close to First at the lower end. A press of the view action returns to Close. The normal view does not change while moving the arm. For all five groups, the module logged at most 1 ms in the wheel action. Native changes took up to 3 ms, other callbacks including the view button reached 4 ms. This is not a guarantee of 1 ms for a whole input or frame. Keep the distinction in the report. The timing resolution is 1 ms and the pre-hook is outside the wheel-action timer.

## Decisions made without the owner

Test the normal input and the action binding separately. Do not select new limits or change the owner's Enemy Threat binding without his decision.

Repeat in w0037 confirmed a maximum of 1 ms in the measured handler. The full input path and foreground frame times remain open. [Evidence](../testcases/reports/2026-12-25_camera_wheel.md).

## Review limits

[The camera report](../testcases/reports/2026-12-25_camera_wheel.md) separates K9's wheel action from the native path and foreground measurement, records the other findings and links their tests. The queue retains PARTIAL whenever a physical control or full cost was not observed.
