# Bug 333 · Crash during cell cleanup on exit

**Status:** open · **Severity:** S2 · **Fixing:** investigate the preserved dump now. Use the next ordinary exit on the corrected candidate before release.

**Goal and acceptance.** Preserve ordinary gameplay and loaded objects. The game must exit normally with no new crash report. Verify the saves, settings and installation before releasing the stand. A later successful exit alone cannot establish cause.

## Description

Full RU SynthVoiceRu d21 on Windows, Steam 1.512.105.0. [Gameplay coordinator's report](../testcases/reports/2026-12-30_coord063.md) · [diagnosis](../testcases/reports/2026-12-30_coord51.md#shutdown).

## Steps to reproduce

Observed once. The protected trial visited a random gate and Timberscar Hollow on a disposable save. The stand requested quit after the last observation. Do not deliberately reproduce a crash. This was not a System menu exit.

## Expected result

The game exits with code zero, with the original profile intact.

## Actual result

On 30 December at 21:31:30 Minsk the game exited with code 3 after acknowledging quit. The engine reported an access violation in OblivionThread during exit. The guard verified 64 originals. The affected object and cause are unknown.

## Forensics

The minidump's exception is at game offset 66581D8. The corresponding runtime function in the pinned image references TESObjectCELL::ClearRefList. This differs from [the previous audio worker](330_DONE_komp_shutdown_worker.md). An offset lower on the stack shared with a previous quit does not identify a package, cell or mod. Keep the dump and XML private.

## Decisions made without the owner

Keep the failure separate from the gameplay observations. On the next normal protected run record the exit route, place, process result and recovery. No change to gameplay or cleanup code from this stack alone.
