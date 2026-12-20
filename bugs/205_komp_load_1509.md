# Bug 205 · Access violation during load before Quickbar trial

**Status:** OPEN · S2 · 2026-12-20 15:09:54 +03:00, PID 27404, backup74. Fixing during the 0.4.1 load checks. Do not deliberately reproduce the crash.

## Evidence

An owner-selected load started at 15:09:53.440. The remote status read completed at 15:09:53.309. Expected world entry, actual crash at game +0x48C4D94 on a read of 0x96, exit 3. No Quickbar setting had been changed. I closed CrashReportClient PID 27504. The game minidump and MSPR report crash-20261220-150954 agree. No SDK mod was named on the fault stack. Four earlier failures had the same offset and invalid read (EXP-0702). This does not identify the save file or prove the cause.

The quicksave matched backup73 and backup74. The owner selected another load on a fresh guarded start, backup75. The game reported load complete at 15:11:25.655. Keep all player saves and wait for load completion before any remote call.
