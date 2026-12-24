# Launcher after 0.5.6 · what waits for the next version

> **Created:** 2026-12-24 03:30 +03:00 Minsk · seat launcher056
> **Parent:** [review of the architecture](../testcases/reports/2026-12-24_komp045_architecture.md), findings 4 to 18 · [report of 0.5.6](../testcases/reports/2026-12-24_launcher056_settings.md), section 5
> **Status:** 📋 collected, nothing begun, the number of the version is open
> **Outbound:** stands `testcases/tools/komp_arch045.py` D1 and D2, `komp056_settings.py` S13

**Goal.** Avoid: no state of the game folder from which the launcher shows no way on. **Done when** D1, D2 and S13 describe a way out instead of a dead end, on the built EXE.

## First, a player can meet them

- [ ] **A file changes after a power cut (finding 4, D1).** The way back refuses for good. The changed file goes into `.komp/repair-backups`, the rest goes back. The method is there since 0.5.6: `KompInstall.KeepCopy`.
- [ ] **A damaged receipt (finding 5, D2).** Write it anew from the catalogue in the folder of the pack when every file has its digest.
- [ ] **A copy in `repair-backups` that the player has changed himself (S13).** The same edit of the same file is refused, «Файл … не совпал с образцом сборки», without a way out. A second copy under the next free name would do. `komp159_recovery.py` demands the refusal for the repair today, so its expectation changes with it.
- [ ] **«Проверить» refuses without the name of the file:** a folder in the place of a file, a lost original. `KompPlanner.Verify` throws the bare reason, `u.conflict` has the sentence with the name.

## Then, for us

- [ ] Finding 11 first, by a measurement: how many bytes does an update of 4 KB read. The look before the download costs 0.4 s for 823 files and reads none.
- [ ] Findings 6 to 10 and 12 to 14: the Conan window, the road of a single archive, guards nobody arms, names, leavings in `.komp/downloads`, comments and texts nobody uses.
- [ ] Findings 15 to 18 belong to the pack and its composer, not to the launcher.
