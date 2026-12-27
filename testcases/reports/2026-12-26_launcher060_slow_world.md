# Launcher 0.6.0 · real OBSE64 startup past the one-minute boundary

[Bug 304](../../bugs/304_DONE_komp_ue4ss_fault_at_start.md) · [integration plan](../../plans/86_epic84_integration.md) · [prior timer control](2026-12-25_launcher060_integration.md)

## Scope and expected result

26 December 2026, Europe/Minsk. Exercise Play on a private Windows desktop. Expect the actual loader child to receive the catalogue argument, survive a 65 s delay before the engine console, finish successfully, and let the game reach Continue and the loaded world. Require a still hold of at least 30 s, no new dump, and a verified return of the original profile. Do not induce a failure without the argument. art12a is historical failure evidence, with different conditions and no thread dump. It cannot prove the exact cause of the earlier stall.

## Actual installation

A late request named b1866ce84ae0. The current handover specified installed t24 for this test and reserved the next pack switch for the candidate with the five newer pictures. Used Full RU SynthVoiceRu 28537dfa20c5 on 1.512.105.0. No pack switch. The catalogue had the option but the old 0.5.4 installation receipt lacked it. Backed up the receipt and used komp_switch.ps1 with the 0.6.0 installation transaction. No payload files changed. The launcher reported the old state as incomplete. The same catalogue then verified as installed with launch.launchArguments containing exactly -notimeout. All 854 installation digests matched.

The installation migration at 22:00 used the binary starting B102A795F791. After the parallel rebuild the 22:04 verification and the only actual Play used the pinned 0.6.0 SHA-256 7BC6D983593BE88F338054608CFC07B8EB20DD5ECFA31CBC8FC79EB8F522F749. The checkout was feature/launcher-dead-ends at 5a620b6 with local review fixes. The executable digest identifies the tested build. An initial busy check returned before the guard or game started because a separate launcher fixture was running. Waited for the fixture to clear.

## Evidence

Local evidence under .work/coord12/slow060. The launcher was staged beside the game for this run. The guard copy retained the save overlay, backup, lock and recovery code of komp_run.ps1. It used the staged executable in place of the desktop shortcut and wrote the launcher PID before the Play click. The test did not change the shortcut. See slow.py, guard.ps1, before/installation.json, after.json, apply.log, verify-current.log, processes.json, threads.txt, timeline.log, guard.log, loader.txt and hidden.log. The game evidence is in runs/slow060a.

| Minsk time | Observation |
|---|---|
| 22:05:33.889 | Started the guard. |
| 22:05:40.585 | Launcher PID 36776, 64 backup entries. |
| 22:05:41.567 | Child obse64_loader.exe PID 31432 with -notimeout as the sole argument, also confirmed by CIM. |
| 22:05:41.660 | Game child PID 37796. |
| 22:05:41.738 | Two initial threads. Held secondary thread 43796, leaving the original OBSE suspension on main thread 29596 intact. The loader log independently identifies that primary thread. |
| 22:06:42.739 | Both processes present after 61.001 s. |
| 22:06:46.739 | Released the secondary thread after 65.000 s, previous suspend count 1. |
| 22:06:53.266 | UE4SS.log first line, Console created, 71.607 s after game creation. |
| 22:06:57.596 | Loader exited with code 0 and disappeared. Its log records completion and launch. |
| 22:07:25 | The live remote passed self-test and clicked the title screen. |
| 22:07:32.867 | Main menu reached. The Continue state was present. Captured menu.webp and notified the current coordinator. |
| 22:07:33–36 | Continue returned VMainMenuViewModel, then the confirmation returned VMessageMenuViewModel. |
| 22:07:54 | World load confirmed. |
| 22:08:26–27 | After a 32 s hold the hero was in L_Tamriel at (84718, -67458, 374), health 73, paused false. Captured world.webp. |
| 22:08:28 | Quit acknowledged by the game. |
| 22:08:38–40 | Game exit 0. Guard restored and verified 64 files. |
| 22:09:06–32 | Rechecked the profile files, unchanged dump inventory and all 854 installed digests. Returned the temporary launcher to .work and verified its hash. |

## Result

**PASS for this single guarded slow start.** Inspected the main menu and world captures. The 71.607 s interval comes from the game creation time and the first line of the saved UE4SS log. No timing inference from a synthetic timer was used. The secondary thread was identified from the two initial game threads, the OBSE parent, the game path and the primary ID in the loader log. This is a startup timing test, not a frame-time measurement.

The first summary reader attempted UTF-8 on the guard's UTF-16 exit.txt and stopped after both game and guard had already exited. The exception is preserved in hidden.log. Corrected the encoding selection and ran only finish() against the same recorded files. The guard and independent verification both read exit 0 and verified 64. No new or changed dump among the 71 baseline paths under the game binaries, saved crashes and local crash dump directories. The repeat did not start a game.

The installed edition is still t24. Its receipt now carries the switch. No existing game executable, desktop shortcut or old launcher was replaced. No publication. No conclusion about a different launcher binary, an unresponsive load, or the combined pack.
