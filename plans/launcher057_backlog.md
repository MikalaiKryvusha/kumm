# Launcher after 0.5.6 · what waits for the next version

> **Created:** 2026-12-24 03:30 +03:00 Minsk · seat launcher056
> **Parent:** [review of the architecture](../testcases/reports/2026-12-24_komp045_architecture.md), findings 4 to 18 · [report of 0.5.6](../testcases/reports/2026-12-24_launcher056_settings.md), section 5
> **Status:** 🔧 24 December 2026 07:33: the four points a player can meet and finding 11 are repaired and checked on the built EXE, branch `feature/launcher-dead-ends` of the public repository, folder `.work/launcher057`. The window was not opened, the number of the version is open
> **Outbound:** stands `testcases/tools/komp_arch045.py` D1 and D2, `komp056_settings.py` S13

**Goal.** Avoid: no state of the game folder from which the launcher shows no way on. **Done when** D1, D2 and S13 describe a way out instead of a dead end, on the built EXE.

## First, a player can meet them

- [x] **A file changes after a power cut (finding 4, D1).** The way back refuses for good. The changed file goes into `.komp/repair-backups`, the rest goes back. The method is there since 0.5.6: `KompInstall.KeepCopy`.
- [x] **A damaged receipt (finding 5, D2).** Not from the catalogue: reading 14 GB and guessing the edition would be the heavy way. The receipt has a copy beside it, `.komp/installation.copy.json`, written after every installation. An installation made by 0.5.6 or older gets it with its next update.
- [x] **A copy in `repair-backups` that the player has changed himself (S13).** The next copy gets a number. The same edit of the same file is refused, «Файл … не совпал с образцом сборки», without a way out. A second copy under the next free name would do. `komp159_recovery.py` demands the refusal for the repair today, so its expectation changes with it.
- [x] **«Проверить» refuses without the name of the file,** D5 of `komp_arch045.py`: a folder in the place of a file, a lost original. `KompPlanner.Verify` throws the bare reason, `u.conflict` has the sentence with the name.

- [ ] 🧱 **The switches of the start come from the manifest of the pack,** [bug 304](../bugs/304_komp_ue4ss_fault_at_start.md), [OWNER] 24 December 2026 23:10 to 23:13 Minsk, his words stand there. No code yet.
  1. `KompProfile` reads `launchArguments` beside `launch`, `KrinikOblivionInstall.cs` line 286. At most eight words of the form `-letters`, anything else refuses the pack with its reason.
  2. `KompLaunch` keeps them in the receipt, lines 64, 307 and 344. A receipt without them starts as today.
  3. `Games.PlayEntry` gives the program and its words, `KompInstall.Launch` line 1061 and `Play()` of `KrinikOblivionLauncher.cs` line 1167 hand them on.
  4. The composer of 0.4.7 writes `["-notimeout"]` into every variant whose `launch` is `obse64_loader.exe`. Launchers up to 0.5.6 read by names and pass over the field: to be proven with `komp_updates_live.py` over all of them.
  5. Cases: modules held for 70 s by a stand, with the switch the main menu comes, without it the start ends. The receipt after an update from 0.4.6. `GameProcesses`, line 142: a loader with an open box is told from a running game.

## Then, for us

- [x] ✅ **Finding 11, repaired on 24 December 2026 07:33: an installation reads 2.2 times the pack, an update of 4 KB 1.2 times, a removal 1.6 times,** `KrinikOblivionDigests.cs`. The state before, measured at 07:25, `komp_arch045.py` D6, a made-up pack of 346 MB, the host of the stand calls the installer as the window does.** An installation reads 6.8 times the pack, an update of one file of 4 KB 3.4 times, a removal 9 times. The largest edition has 14.3 GB, so one small update reads about 48 GB. The writing is right, 0 MB for the 4 KB. The way: every digest is asked through `Komp.Hash`, so one memory there, by the number of the file on the volume with its size and time of writing, gives each file one reading per job. «Проверить» forgets it first, it has to read. The look before the download costs 0.4 s for 823 files and reads none.
- [ ] **A copy of the receipt that an older launcher leaves behind,** found by care047b on 24 December 2026, read and not run. 0.5.6 removes the pack and takes `installation.json` away, `installation.copy.json` it does not know. The next launcher finds the copy without a receipt and calls the pack installed. Case: install with the new EXE, remove with 0.5.6, look with the new one, the game has to be clean. A way: a copy without a receipt counts only when a file it names still lies in the game.
- [ ] Findings 6 to 10 and 12 to 14: the Conan window, the road of a single archive, guards nobody arms, names, leavings in `.komp/downloads`, comments and texts nobody uses.
- [ ] Findings 15 to 18 belong to the pack and its composer, not to the launcher.
