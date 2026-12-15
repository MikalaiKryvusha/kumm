# Repeated player camera assignments and registrations

Priority medium. [Reproduction and acceptance](../testcases/reports/komp040_kiss78.md). The callback writes four values each frame, even when the target has not changed. Two restarts produced two callbacks in the replay. Measure actual registrations in the game and protect correction after external camera changes before accepting an edit.

INTENT: the original code registers another player tick at each restart and writes four flags each time. Plan 78 requires unchanged values to incur zero writes and external changes to be repaired. Keep the existing player event, check the actual flags and retain compass logic. Test the cooked control with two restarts, player replacement, stable frames and an external mutation. On the player path check both POVs, pose transitions, an ordinary door and a reload where safe.

See [live test scope, observations and limits](../testcases/reports/2026-12-15_komp040_camera_editor.md) on 15 December. Keep cross-locale and performance acceptance separate.

[Paired measurement](../testcases/reports/2026-12-15_komp040_camera_perf.md) passed for the indoor stand, 12,158 intervals.
