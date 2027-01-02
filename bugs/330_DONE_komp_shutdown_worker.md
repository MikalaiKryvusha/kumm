# 330 · Background worker crash during exit from The Broken Barrel

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

30 December 14:20 Minsk · [First acceptance](../testcases/reports/2026-12-30_coord46.md#first-acceptance) on installed Full RU d19. System Exit Game after speaking with Agni returned 0 in the same tavern, with no new crash directory and complete recovery. This covers the requested normal exit. Cause of the earlier receiver shutdown crash remains unknown. Preserve the earlier evidence without deliberate reproduction.

30 December 11:33 · [Ordinary settings exit](../testcases/reports/2026-12-30_coord44.md#menu-exit-verification) passed from the Imperial Prison on installed d17. The recorded button event was acknowledged, the original process and guard exited with code 0 and no new crash folder appeared. No remote quit followed. This differs in location, dialogue history and exit method. No conclusion about a specific mod or the original crash. Keep open through further ordinary gameplay.

30 December 2026 · Open · Severity: S2 · Fixing: diagnose from existing crash data before release. [Run and recovery](../testcases/reports/2026-12-30_coord44.md#third-entry).

## Description

**Build:** Full 0.6.0 d17, Russian text and SynthVoiceRu.
**Environment:** Steam 1.512.105.0 on Windows, protected manual test save on an isolated desktop.
**Evidence:** [Third entry](../testcases/reports/2026-12-30_coord44.md#third-entry), archived crash context and guard log.

The game acknowledged an exit request after the Agni dialogue and crashed during shutdown. The process did not terminate on its own. No loss of original data was found. There is no evidence that Agni caused this crash.

## Steps to reproduce

1. Load a manual test slot and reach the entrance to The Broken Barrel.
2. Enter through the front door.
3. Offer Agni help and decline when asked to search for Reman.
4. Speak to her again and agree to search for him.
5. After the dialogue closes, exit the game from the tavern.

Observed once. The test staged the exterior approach and issued quit through the receiver. No player menu quit observed.

## Expected result

The game exits with code zero, the guard restores the original profile and the operator verifies the installation.

## Actual result

At 10:28:46 Minsk the receiver returned. Event loop end at 10:28:49.967. The new UE crash context at 10:28:51 identifies the same PID and level, an access violation and Background Worker #6. First frame unknown, followed by game offsets 4303571, 4300DDB, 430AF92, 4302A4C and 4301AAE. The minidump was empty. No live crash reporter was found. The process remained suspended with no CPU progress. The operator terminated only that exact crashed process at 10:31:24. Its recorded exit is −1. The guard restored 64 files. The normal success check correctly refused the abnormal exit.

## Forensics

The context reports IsRequestingExit=true. Rechecked the helper's `python -B -X utf8 .work/coord44/drinks44/frame_tags44.py` against the pinned 1.512.105.0 game image. The function containing the second game frame at 4300DDB references WwiseFileHandler FWwiseFileCacheHandle::DeleteRequest. This narrows the subsystem to audio file request cleanup without identifying the faulting address, data file, voice or mod.

Only one of 60 local crash contexts contained 4303571. The first two protected visits ended normally before dialogue. Longer response times coincided with other work. No memory or module attribution follows. UE did not mark out of memory. The context reports zero for both used and available memory. Preserve private exit44.xml, logs and the retired generation in coord44 and coord33. No raw dump or machine data in Git.

## Fix plan

Use the local logs and symbols to identify the owner of the failed callback. Check shutdown ordering and any unfinished work. Preserve all features. Rule 46c excludes deliberate crash reproduction. Require a short positive run on the next validated change with ordinary play, one clean exit, no new crash report and exact recovery. Keep paired clients out of this check.

## Decisions made without the owner

Retired only the crashed test process after matching its PID, start, game marker, crash record and active guard. Kept the failure markers intact. [Independent recovery](../testcases/reports/2026-12-30_coord44.md#third-entry) is separate from successful exit.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: no change, a thread of sound fell once while the stand ended the game.
- Where: pack 0.6.0.
- How verified: the same exit from the same tavern ended with 0, [run](../testcases/reports/2026-12-30_coord46.md#first-acceptance), and no start since has shown it. Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: the cause of the one crash. A new one opens it again.
