# Launcher after 0.5.6 · what waits for the next version

> **Created:** 2026-12-24 03:30 +03:00 Minsk · seat launcher056
> **Parent:** [review of the architecture](../testcases/reports/2026-12-24_komp045_architecture.md), findings 4 to 18 · [report of 0.5.6](../testcases/reports/2026-12-24_launcher056_settings.md), section 5
> **Status:** 🔧 24 December 2026 07:33: the four points a player can meet and finding 11 are repaired and checked on the built EXE, branch `feature/launcher-dead-ends` of the public repository, folder `.work/launcher057`. The window was not opened, the next launcher is [0.6.0](84_EPIC_launcher060.md)
> **Outbound:** stands `testcases/tools/komp_arch045.py` D1 and D2, `komp056_settings.py` S13

**Goal.** Avoid: no state of the game folder from which the launcher shows no way on. **Done when** D1, D2 and S13 describe a way out instead of a dead end, on the built EXE.

## First, a player can meet them

- [x] **A file changes after a power cut (finding 4, D1).** The way back refuses for good. The changed file goes into `.komp/repair-backups`, the rest goes back. The method is there since 0.5.6: `KompInstall.KeepCopy`.
- [x] **A damaged receipt (finding 5, D2).** Not from the catalogue: reading 14 GB and guessing the edition would be the heavy way. The receipt has a copy beside it, `.komp/installation.copy.json`, written after every installation. An installation made by 0.5.6 or older gets it with its next update.
- [x] **A copy in `repair-backups` that the player has changed himself (S13).** The next copy gets a number. The same edit of the same file is refused, «Файл … не совпал с образцом сборки», without a way out. A second copy under the next free name would do. `komp159_recovery.py` demands the refusal for the repair today, so its expectation changes with it.
- [x] **«Проверить» refuses without the name of the file,** D5 of `komp_arch045.py`: a folder in the place of a file, a lost original. `KompPlanner.Verify` throws the bare reason, `u.conflict` has the sentence with the name.

- [x] **Pack-defined switches and INI operations.** [Plan 85](85_epic84_manifest.md), [results](../testcases/reports/2026-12-24_launcher060_manifest.md). The catalogue selects arguments, the launcher carries them into the receipt and Play. Launcher 0.5.6 skips optional flags. Verify in 0.6.0 restores them. Required INI operations are capability-gated.
- [x] ✅ Public in 0.6.0, the loader held the real game for 76 s and a loader with an open box is told from a running game, [the repairs](../testcases/reports/2026-12-26_launcher060_repairs.md). **Integration** [Bug 304](../bugs/304_DONE_komp_ue4ss_fault_at_start.md). Prove the loader with a 70-second delay and compare the old path. Check launchers older than 0.5.6, the real Full and Fixed builds and how GameProcesses treats an open loader dialog.

- [x] ✅ Public in 0.6.0, `FeedbackReport.cs` line 123 takes both kinds, read on 27 December 2026. **The archive «Отзыв» leaves out the reports of a crash.** It takes neither `OblivionPerfFix-crash*.txt` nor `MSPR\logs\crash-*.txt`, `FeedbackReport.cs` lines 108 to 115, read on `feature/launcher-dead-ends` 13be06e by the chat of [bug 307](../bugs/307_DONE_komp_perffix_names_before_the_game.md) on 25 December 2026. With them the archive of that player would have held the stack. Done when an archive made after a crash holds both files, and one made without a crash is written as today.

## Then, for us

- [x] ✅ **Finding 11, repaired on 24 December 2026 07:33: an installation reads 2.2 times the pack, an update of 4 KB 1.2 times, a removal 1.6 times,** `KrinikOblivionDigests.cs`. The state before, measured at 07:25, `komp_arch045.py` D6, a made-up pack of 346 MB, the host of the stand calls the installer as the window does.** An installation reads 6.8 times the pack, an update of one file of 4 KB 3.4 times, a removal 9 times. The largest edition has 14.3 GB, so one small update reads about 48 GB. The writing is right, 0 MB for the 4 KB. The way: every digest is asked through `Komp.Hash`, so one memory there, by the number of the file on the volume with its size and time of writing, gives each file one reading per job. «Проверить» forgets it first, it has to read. The look before the download costs 0.4 s for 823 files and reads none.
- [x] [A copy left by an older launcher](../bugs/305_DONE_komp_orphan_receipt.md). Tested install by 0.6.0, removal by 0.5.6, a different file under a matching name, lost primary, interrupted removal, recovery and retry.
- [ ] Findings 6 to 10 and 12 to 14: the Conan window, the road of a single archive, guards nobody arms, names, leavings in `.komp/downloads`, comments and texts nobody uses.
- [ ] Findings 15 to 18 belong to the pack and its composer, not to the launcher.
