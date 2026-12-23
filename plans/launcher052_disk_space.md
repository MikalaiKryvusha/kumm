# Launcher 0.5.2 · large pack files lie on the disk once

> **Created:** 2026-12-23 10:29 +03:00
> **Parent:** [Epic 175, pack 0.4.3](../../OblivionRemastered/plans/175_EPIC_komp043.md) · [interview 060, Q2](../interviews/interview_060_komp_water_and_043.md) · [launcher backlog](launcher050_backlog.md)
> **Status:** Finished on 23 December 2026, 11:36, all cases pass on the final build, publication waits for his word. Branch `release/launcher-0.5.2` of the public repository, folder `.work/launcher052`, grown from public `main` 1380c09.
> **Outbound:** [release checklist](../researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска) · [Defender procedure](../researches/oblivion/KOMP_RELEASE_VERIFICATION.md)

[OWNER] 23 December 2026 10:24 Minsk · «А что нужно в лаунчере доработать? Давай сделаем доработку.»

## Goal

Achieve: a player with about 13 GB free can update to 0.4.3 with the Russian voices, instead of 24 GB. Maintain: saves, settings, the files of the game, rollback after an interruption, repair and removal work as in 0.5.1. A drive without hard links (exFAT, another drive) is served by copies as today, with the honest larger number.

## What changes

1. **A large pack file is linked, not copied.** A file of 64 MB and more that replaces no file of the game gets a hard link from the pack folder into the game. Everything else stays a copy. A replaced stock file must stay a copy, Steam may rewrite it in place. So must the container of MagicLoader, a tool of the pack that writes it anew.
2. **The space the launcher asks for** counts those files as nothing, but only after a real trial link between the two folders.
3. **A lost pack folder** is rebuilt from the installed game. Large files of the pack are linked there too, by the same rule.
4. **The name of the voices comes with the pack.** [OWNER] 23 December 2026 10:50 Minsk · «название озвучки можно будет из кода в манифест вынести?» Field `voiceAuthors`, {"fixed": "SynthVoiceRu", "full": "GarikGrea"}, in catalog.json and in the list of the release. The launcher reads the list before a download and the catalogue of an installed pack. Without the field, so for every pack before 0.4.3, it says «SynthVoiceRu». Older launchers skip the field. The next voices need no new launcher.

## Six answers (house rule 41)

- Trigger: one press of install, update or repair. Nothing runs in the background.
- Inputs: size and `original` of the catalogue row, one trial link per installation.
- N per event: only the files the plan writes. A kept file is not touched.
- Budget: the copy of 10.6 GB falls away, the check sums stay as they are.
- Measure: free space of the drive before and after, seconds of the installation, on the stand.

## Risks and their cases

| Risk | What has to happen | Case |
|---|---|---|
| Both names are one file, so an edit of the installed file damages the pack folder too | «Проверить» finds it and loads the file again, never «repairs» from the damaged one | L5 |
| Interrupted in the middle | The old installation is whole, no link is left behind, the pack folder keeps its files | L4 |
| A read-only file in the pack folder | The attribute belongs to the file and not to the name. It is taken off, removal and rollback work | L6 |
| Another drive or no links | Copies, the larger number is asked for | L3 |
| Removal of the pack | The name in the game goes, the pack folder keeps the file, the game is clean by hash | L7 |
| Another program reads a pack file, the receipt is lost, the process ends between two renames | The update goes through or rolls back, the game is never left half updated | L12, L13, L14 |
| Removal of the pack folder by hand | The game keeps its files and still runs | L8 |

## Cases

- [x] L1 Install with large files: every large file has two names, the small ones one. All hashes equal the catalogue.
- [x] L2 The space asked for equals the sum of the copied files, and the free space of the drive falls by no more than that.
- [x] L3 The same with links switched off (`KRINIK_LAUNCHER_NO_HARDLINKS=1`): copies, the full number.
- [x] L4 Stop after the first replaced large file: rolled back, every file as before, a second try succeeds.
- [x] L5 One byte of an installed large file is changed in place: the check reports it, the pack folder is not trusted, the repair leaves the right bytes in both places.
- [x] L6 A read-only file in the pack folder.
- [x] L7 Removal returns the game to its first state by hash.
- [x] L8 The pack folder is gone, then an update: it is rebuilt without a second copy of the large files.
- [x] L9 The label of the voices: Full 0.4.3, Full 0.4.2, Fixed 0.4.3, both languages of the window, by picture.
- [x] L10 The real way: 0.4.2 with the voices installed by 0.5.1, updated by 0.5.2 to the staged 0.4.3 with the voices, space measured.
- [x] L12 A pack file is open in another program: update, a short wait, recovery after a power cut.
- [x] L13 The receipt is lost, the installed files are there: install and remove.
- [x] L14 The process is killed after every change and between the two renames of one file: recovered each time.
- [x] L11 The published launchers 0.5.0 and 0.5.1 read a pack with `voiceAuthors`, `komp052_old_reader.ps1`: pass on 23 December 11:14 with the staged 0.4.3, 8 variants, 730 files.
- [x] Neighbours: `komp262.py`, `komp159_recovery.py`, `komp160_interruption.py`, `komp040_selfupdate.py`, `komp040_transfer.py`.

## Release

- [x] Independent review of the whole batch, house rule 31, 23 December 10:47 to 11:16. No loss of player data. Taken over: renames instead of File.Replace (four refusals 0.5.1 did not have), read-only marks set after the installation, the file of MagicLoader, the sentences of the notes that did not hold for every player. Kept as it is: linking changes the change time of a pack file, so its hash is read once more at the next check, and an installed large file keeps the permissions of the pack file.
- [ ] Notes in Russian and English, README, Defender report, two equal builds, by the release checklist.
- [ ] Publication on Nikolai's word. Then 0.4.3 with the voices.
