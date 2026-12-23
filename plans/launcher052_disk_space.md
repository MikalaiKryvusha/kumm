# Launcher 0.5.2 · large pack files lie on the disk once

> **Created:** 2026-12-23 10:29 +03:00
> **Parent:** [Epic 175, pack 0.4.3](../../OblivionRemastered/plans/175_EPIC_komp043.md) · [interview 060, Q2](../interviews/interview_060_komp_water_and_043.md) · [launcher backlog](launcher050_backlog.md)
> **Status:** ✅ Published on 23 December 2026, 12:21, [launcher-v0.5.2](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.2), [OWNER] 12:19 Minsk · «и выпускаем релиз лаунчера 0.5.2». Branch `release/launcher-0.5.2` of the public repository, folder `.work/launcher052`, grown from public `main` 1380c09.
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

## The guide of 0.4.3 inside the launcher

[OWNER] 23 December 2026 11:49 Minsk · «Руководство пользователя 0.4.3 уже можно готовить и зашивать его в лаунчер 0.5.2» · 11:50 «соответстветственно, после релиза лаунчена 0.5.2, беремся за подготовку сборки 0.4.3 к релизу» · «Главная фича - русская озвучка. что успеем еще сделать - тоже войдет в 0.4.3».

- The launcher embeds the PDF named by `PackVersion` of `BuildInfo.g.cs`, `res.guide.pdf`. So `PackVersion` becomes 0.4.3, and with it the label `pack/labels/0.4.3.png` and the PDF of 0.4.3 come from the local public branch `0.4.3-build`. Build 218794081deb is not the final one any more: new bytes, new Defender report, new digest in all four places.
- Who sees what, read in `OpenGuide` and `LocalGuide`: a player with 0.4.2 gets the guide of 0.4.2 from GitHub, a player with 0.4.3 the embedded one, without a network too. Without an installed pack the window names the release offered by the feed, 0.4.3 only when the feed gives no answer.
- The contents of 0.4.3 may still grow after the launcher is out. The launcher looks for the PDF in the pack folder and in the root of the game before it takes the embedded one. **Corrected on 23 December 14:42:** a pack can put a file into neither of them, `CheckArtifactPath` refuses the root and nothing beside the catalogue is downloaded into the pack folder, EXP-0770. A later guide lies in `KrinikOblivionModPack/`, and only launcher 0.5.3 opens it there, branch `release/launcher-0.5.3`, case G6 of `komp052_guide.py`.

[OWNER] 11:55 · «может где-то в руководсвте фразы некрасиво сформулированы? может где-то можно рксивее художественнее написать?» · «может можно чем-то похвастаться на титульнике?» · 11:56 «написать что полный липсикн русской озвучки» · 11:58 «то, что мы наделали тонких настроек графики - очень достойная вещь». Done: 64 texts in both languages, a strip of five numbers on the cover (124 mods, 43,271 lines, 11 graphics controls, 100+ places, 5 guilds and orders), full lip sync and the graphics controls among the points of the cover. The page «Состав сборки» left the cover, the number 124 says it. Lip sync counted from the files: 107,792 of 108,343 faces.

- [x] Guide 0.4.3, both languages, 35 pages, the changed pages looked at as pictures. Accepted with the release, 12:19, shown to him 2026-12-23 12:00 +03:00
- [x] G1 to G5 with the button of the real EXE, `python -B -X utf8 testcases/tools/komp052_guide.py <exe> <pdf> --control <0.5.1>`, 23 December 12:00, launcher 0.5.1 fails G1 as it should
  - G1 pack 0.4.3 installed: the embedded PDF, equal by hash · G2 pack 0.4.2: the page of its own PDF · G3 no pack, the feed offers 0.4.2: that page
  - G4 no game and no network: the window names 0.4.3 before that pack is out. Nobody can install anything in this state, left as it is
  - G5 a newer PDF of the same name in the root of the game wins
- [x] The eight suites once more on these sources, 11:57 to 11:58, exit 0 each. Two equal builds, 171caa1342ac, Defender clean, `check.py` passes
- [x] The real update with this EXE on a copy of the game, 12:00 to 12:04: 688 files by hash, 14.72 GB asked for, 12.56 GB taken at most, 7.31 GB at the end, the largest file broken off and continued. Then P2 of [the cases of 0.4.3](../testcases/TC_komp043.md), 12:04 to 12:08: a clean installation of 750 files and the removal, the game back by hash
- The guide is made by `.work/guide043/all.sh` from the committed sources of 0.4.2. The README keeps the old descriptions of the mods until 0.4.3, then it takes the texts of `mods.json`

## Release

- [x] Independent review of the whole batch, house rule 31, 23 December 10:47 to 11:16. No loss of player data. Taken over: renames instead of File.Replace (four refusals 0.5.1 did not have), read-only marks set after the installation, the file of MagicLoader, the sentences of the notes that did not hold for every player. Kept as it is: linking changes the change time of a pack file, so its hash is read once more at the next check, and an installed large file keeps the permissions of the pack file.
- [x] Notes in Russian and English, README, Defender report, two equal builds, by the release checklist.
- [x] Published 12:21, latest stays v0.4.2, public `main` f921db4. The downloaded EXE has the checked digest, every link of the page answers, the cover and both language buttons are in place, [run 19 to 22](../testcases/reports/2026-12-23_launcher052.md).
- [ ] Then 0.4.3 with the voices, [epic 175](../../OblivionRemastered/plans/175_EPIC_komp043.md).
