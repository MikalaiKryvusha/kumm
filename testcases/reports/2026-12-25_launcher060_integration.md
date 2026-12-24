# Launcher 0.6.0 · interrupted settings and the 0.4.7 development snapshot

> 25 December 2026 Minsk · [Plan 86](../../plans/86_epic84_integration.md) · [First phase](2026-12-24_launcher060_manifest.md) · Codex. The owner's 00:10 and 00:11 decisions rule out release preparation. Internal test package only.

## Work

Measure an actual update, switch editions, recover two files and both receipts at process failure, and distinguish an uninstalled game from a damaged installation. Check the one-minute option boundary without inducing a crash in the owner's game.

## Contour

Windows, published 0.5.6 a73d5d472b5e67f2 and locally built 0.6.0 17a8b997840c1dca. The fixture copies stock inputs from the installation and uses a separate game root for each run. The temporary root owns the files to be installed and removed. The test package was composed by komp_candidate.py from a227bbd and 3d98aa6. Its catalogue starts with 65e28f8c88db. It lacks features still being developed, including Alchemy and clothing icons.

## Runs

The composer passed 30 checks. The eight checks of teacher and dungeon changes skipped in finished-pack mode also ran in base mode, four of four and six of six overall. The latest OblivionPerfFix check returned v2.0.2 for eight variants. The local update inventory held six new files, 8,135,342 bytes. No GitHub release was made.

- komp060_manifest.py stopped the installer process after each INI and after the main receipt changed. Play was blocked until recovery. Both original files and both receipt states matched on disk. A retry applied the configuration and new switches. The separate exception case also passed.
- komp_updates_live.py read the staged inventory with seven published 0.5.x launchers and 0.6.0. All 98 cases passed. komp_updates_install.py passed 71 of 71 with small local releases. The six cases of komp056_window.py (N1–N3 in RU and EN) passed on a private desktop. Looked at the old-files prompts and refusal dialogs. Verify and repair ran through the buttons. The window tests used small fixtures.
- komp060_full.py installed the actual development snapshot in all eight variants sequentially and checked their receipt, flags and installed digests. Fixed EN original 53, RU synthetic 136, EN synthetic 125, RU original 64. Full EN original 728, RU synthetic 826, EN synthetic 800, RU original 754.
- komp060_wait.py linked OBSE64 0.2.2 Options.cpp and used a Windows timer in a separate child launched by the installer. Without the flag the wait timed out at 60,016 ms. With the flag the timer signalled at 70,015 ms. Both children exited. This isolates option parsing and waiting. It does not show real mods taking 70 s or the game's main menu.

## Checks

GetProcessIoCounters on each stand host, one operation per process, same Full RU SynthVoiceRu input, 14,241,225,310 bytes installed before and 14,241,238,439 after. Results are MiB transferred by the process. They include cached reads and exclude the independent digest pass. No timing or physical disk claim.

| Operation | 0.5.6 read | 0.6.0 read | 0.5.6 written | 0.6.0 written |
|---|---:|---:|---:|---:|
| Install 0.4.6 | 83,976.0 | 24,947.6 | 4,750.0 | 4,750.2 |
| Update to internal build | 48,026.0 | 16,984.1 | 7.3 | 7.5 |
| Remove | 128,296.5 | 23,428.7 | 3,230.4 | 3,230.4 |

After each install and update the separate read matched 827 and 826 files respectively. The update read 64.6% fewer bytes. This measures a different workload from the small 4 KiB test.

## Found

The 0.5.6 uninstaller removed the primary receipt but left the 0.6.0 copy. Before the fix the window saw a clean folder and the planner reported incomplete. The opposite case is a lost primary with the mod still present. Both cases must work. D5 also exposed a defect of the stand. It decoded UTF-8 as CP866 and cut the path at the first colon of an already formatted message. Fixed that and ran D1 through D6 again.

## Independent review and corrections

The reviewer found two additional failures. Both were reproduced. When removing with only a backup receipt, the journal included an operation with neither side present. Undo rejected the whole transaction. Skip the empty operation and include deletion of the backup in the undo record. Terminated the process after the file went away and again after the backup went away. Both times Play was unavailable until recovery. The backup came back byte-for-byte, Verify and Play worked and removal succeeded on retry.

The mere existence of a different executable after a legacy removal also led to a false installation. When there is no primary, the reader now checks content, starting with small files. An original file counts through its backup. Play checks the launcher-supplied executable separately when the primary is absent. A different file of identical size no longer counts. These exceptional checks cost additional reads only on the fallback path.

Version 0.6.0 with these corrections has SHA-256 prefix 62ededf29bc9. The interrupted operations, manifest checks and D1–D6 passed again on this EXE. The full-size I/O and window results above are from the preceding revision. The eight-way run verifies selected files, not gameplay or the outcome of every optional setting. The menu with a genuinely slow loader is still unverified.

## Traces

KUMM .work/main047/ contains phase2-before.txt, phase2-after.txt, phase2-arch-final.txt, phase2-wait.txt, full-io.txt, full-matrix.txt, recovery-before.txt, recovery-after.txt, phase2-arch-recovery.txt, live.txt, phase2-transfer.txt, phase2-window.txt and window060. The development build logs are in .work/komp047/c1.

## Follow-up with the corrected EXE

The isolated Play check in .work/main047/play-test.py installed a local argument recorder using the real install methods. It clicked the actual Russian and English buttons in a hidden desktop, checked that the launcher exited and read both switches from the child. Both cases passed on 62ededf29bc9. See .work/main047/phase2-play.txt. No new launcher was installed into the player’s game. All 22 settings and old-folder cases passed again on this binary, .work/main047/settings-recovery.txt.

## Verdict

Integration evidence only. A 70-second real launch to the menu, all gameplay features and release approval remain open.
