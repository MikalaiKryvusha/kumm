# Game exited after the second quickload in actor223

> ✅ **DONE, a crash of a trial build of creatures, no player had it, the stand was replaced.** The section at the end says how it was verified, the status lines below are history.

18:56–18:58 Minsk. [Cold Continue from the exact slot](../.work/komp112/actor223b/weather.log) restored all three actors, including 394/400 on the ogre. Normal exit, protected files verified. The crash on the second F9 remains unexplained. No evidence that this save was unreadable.

Open · high test priority. 15 December 18:54 Minsk. Full RU ac7dd6c7c5c5. The first F9 of the [ogre, imp and wolf trial](../testcases/reports/2026-12-15_komp040_actor223.md) restored all three. Changed the test hero from 1 to 40 without saving. The second F9 finished the SDK load event at 18:54:24.206, then process 24588 exited 3. No new remote action during that reload. Crash UECC-Windows-4BA571EE49E996D64AA65E95AAF0E5C2_0000, read violation, game +f56e5f, UE4SS +b3add9, +b3ad74, +b09ed3. This stack alone does not identify a mod. [Remote](../.work/komp112/actor223/weather.log), [MSPR](../.work/komp112/actor223/mspr.log), [UE4SS](../.work/komp112/actor223/runtime.log). Окно отчёта о падении закрыто, PID 1588. No report sent. The save slot matched 6c7b4ff3152a8b924a474e6a73c96d627888297cdd090b43d051044c31605e72. All 58 originals and 772 installation paths verified after exit.

Isolate a cold load of the exact slot, without changing the hero. Require one subject per UID with the saved properties and no new modifier. Compare the observed timing and callback registrations. Preserve the crash as unresolved unless the cause is established.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:19 +03:00)

- What was done: the trial of 15 December with three creatures placed by hand gave way to the native generator, plans 135 to 140 of the pack.
- Where: a crash of a trial build of creatures, no player had it, the stand was replaced.
- How verified: the same save loaded cold with all three creatures, above. Ten of ten starts with Continue passed on the pack of 23 December, [run](../testcases/reports/2026-12-23_komp202_loads.md).
- Not covered: the cause. A hang or a fall at a load of a public pack belongs to [bug 202](202_komp_load_hang.md).
