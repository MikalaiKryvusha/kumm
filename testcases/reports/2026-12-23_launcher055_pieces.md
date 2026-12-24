# Test run report — launcher 0.5.5, a pack made of the pieces of earlier releases

**Created:** 2026-12-23 23:49 +03:00 Minsk · **Run by:** Claude Opus 5.6, seat updates, session 259c0fee · **Version/build:** KrinikOblivionLauncher_0.5.5.exe, 21,171,712 bytes, SHA-256 8592b2a18a5844734833985760b59b95c67c2f6677443a0cef49c7ae8b6ab5e6, a build of `feature/updates`, public 83160c6 for the launcher and ab8aea5 for the publisher. Not the final file of the release.

## 1. Work

[OWNER] 23 December 2026 22:49 Minsk · «когда обновление собирается по кусочкам по всем прошлым версиям». The cases U1 to U13, P1 to P5 and the neighbours of `plans/179_DONE_piecewise_updates.md`, branch `feature/updates` of OblivionRemastered. The question behind them: does a release that holds only its news install the same pack, and what happens to a player with an old launcher.

## 2. Contour

- Live list of releases of GitHub, 23 December. Published launchers 0.5.2 to 0.5.4 equal to GitHub by SHA-256, 0.5.0 and 0.5.1 equal to our Defender reports.
- Small packs of the stand, six versions made by the real publisher tools, a site on 127.0.0.1, throwaway game folders. Windows on a private desktop, nothing on Nikolai's screen.
- Real packs: 0.4.4 as published and the trial 0.4.5 of the coordinator, catalogue bbab3b572d1e, in a made-up game folder, the older pieces from GitHub itself.
- REAL WORLD: accumulated — the installed 0.4.4 of the rehearsal comes from its published files, his own installation was not touched; data and machine — his machine, copies of his original game files; path — the methods and the buttons of the launcher. Not verified there: an old launcher that takes 0.5.5 from GitHub, possible only after its publication, step 8 of the plan.

## 3. Runs

From KUMM with `KOMP_LAUNCHER_TREE=D:/work/ai_sandbox/KUMM/.work/ft_updates/github`.

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 23:11 +03:00 | `python -B -X utf8 testcases/tools/komp_updates_readers.py . exe/0.5.*/*.exe` | exit 0, five launchers and six forms of 0.4.5: a base 0.4.4 is refused |
| 2 | 2026-12-23 23:21 +03:00 | `python -B -I -X utf8 pack/pieces.py stage .../Krinik_Oblivion_Mod_Pack_0_4_5 ... --version 0.4.5`, the published 0.4.4 under the next number | exit 0, 709,474 bytes |
| 3 | 2026-12-23 23:37 +03:00 | the same for the trial 0.4.5, twice | exit 0, 215,725,211 bytes, both runs equal byte for byte |
| 4 | 2026-12-23 23:37 +03:00 | `komp_updates_live.py . c1/patch ... exe/0.5.*/*.exe`, before that at 23:23 on the pack of run 2 | exit 0, 70 of 70, both times |
| 5 | 2026-12-23 23:43 +03:00 | `komp_updates_install.py` | exit 1, 34 of 56: the folders of the stand were too long for Windows |
| 6 | 2026-12-23 23:44 +03:00 | the same with short folders | exit 1, 54 of 56, both left were the expectations of the stand |
| 7 | 2026-12-23 23:45 +03:00 | `komp_updates_window.py .work/updates/win1 <0.5.4>` | exit 0, 6 of 6 |
| 8 | 2026-12-23 23:46 +03:00 | `komp_updates_window.py .work/updates/win2 <0.5.4> W2`, with a picture of the end | exit 0, the sentence is on the picture in both languages |
| 9 | 2026-12-23 23:43 +03:00 | `komp_updates_real.py .work/updates <0.4.4> c1/patch <0.4.5>` | exit 0, R1 to R3 |
| 10 | 2026-12-23 23:47 +03:00 | `komp050_review.py`, `komp159_recovery.py`, `komp262.py`, `komp040_selfupdate.py`, `komp052_shared.py`, then `komp159_instance.py`, `komp160_interruption.py` | exit 0 seven times |
| 11 | 2026-12-23 23:48 +03:00 | `komp_updates_install.py` | exit 0, 56 of 56 |
| 12 | 2026-12-23 23:51 +03:00 | `pack/pieces.py stage` and `komp_updates_live.py` for the candidate c2 of 0.4.5, catalogue 216e07e3cea2, with 19 mods | exit 0, 21 files, 382,855,768 bytes, 70 of 70 |

## 4. Checks

- Hygiene: the publisher refuses six wrong inputs, two runs give the same bytes, `komp043_publish.py` stops on a broken list of sources
- Functional run: a player's installation, update, repair, change of language, broken connection and removal by the methods of the built launcher, the update by its buttons in both languages, and the real 0.4.5 over the real 0.4.4 with pieces from GitHub · read: every installed file against the catalogue by SHA-256, the requests of the launcher, the receipt, the pictures of the window

| Case | Status | Observation |
|---|---|---|
| U1 clean, 8 variants, 0.4.5 and 0.5.0 | pass | files equal the catalogue, one request for each piece, only from the releases the list names |
| U2 updates from 0.4.0, 0.4.2, 0.4.3, 0.4.4, 0.4.5, versions skipped and step by step | pass | only missing pieces, a dropped file is gone, a file that came back is right |
| U3 repair | pass | one piece from the release that holds it: 0.4.0, 0.4.4 or 0.4.5 |
| U4 cut in the middle | pass | a piece of 0.4.4 went on from byte 1,000,000, the old pack stood until then |
| U5, U6 a source is gone, a draft, incomplete, changed | pass | refused before any piece, game folder unchanged, the retry installs |
| U7 wrong bytes under the right digest | pass | refused after two tries, the old pack stays, the retry installs |
| U8 language, voice, edition | pass | 3, 1, 2 and 0 files fetched, back without the network |
| U9, U10 published launchers 0.5.0 to 0.5.4 | pass | they never see the new pack, offer their own update first, a clean game gets 0.4.4 |
| U11 thirteen broken lists, four wrong marks | pass | refused or unseen, 0.4.4 stays |
| U12 lists of format 1 and 2 | pass | read as before |
| U13 published 0.5.4 over an installed 0.4.5 | pass | cannot fetch other voices and changes nothing |
| W1 to W3 by the buttons, Russian and English | pass | «Обновить сборку» installs 0.4.5 · «В выпуске 0.4.4 не хватает файлов для сборки 0.4.5. Попробуйте позже.» with «Играть» and «Проверить ещё раз» · 0.5.4 offers «Обновить лаунчер» |
| R1 real 0.4.4 to the trial 0.4.5, Full in Russian | pass | 212.4 MB, 9 files of the new release, 778 files equal the catalogue |
| R2 real repair | pass | 2.3 MB from v0.4.4 and v0.4.0 on GitHub |
| R3 real clean Fixed Vanilla in English | pass | 205.5 MB, 0.9 of them from the new release, 53 files |
| P1 to P5 the publisher | pass | 0.7 MB for the published 0.4.4, `needed` frees 0.4.2 and 0.4.3 on the stand |
| An old launcher takes 0.5.5 from GitHub | blocked | only after the publication, the command stands in step 8 of the plan, 0.5.3 to 0.5.4 passed that way today |

## 5. Found

- none in the launcher. In the stand: folders longer than 260 letters, two wrong expectations, and W2 that believed the log until the window was photographed.
- In the publisher, repaired at once: of two equal releases it took the older v0.4.3, and it held that release of 11.5 GB for 1.6 MB.
- The candidate c2: a player with 0.4.4 fetches 380 MB for Full and 0.7 MB for Fixed Vanilla, in both languages, by its list. Not installed yet, `komp_updates_real.py` waits for the game to close.
- The player downloads as much as before, 6.7 MB for 0.4.3 to 0.4.4 by the published list and 7.0 MB by pieces. What gets lighter is the release and the upload.

## 6. Traces

`.work/updates`: `install3.txt`, `real1.txt`, `win2/sheet.webp`, `reg`. The published launchers in `exe` stay for pack 0.4.5. The staged trial packs and the first pictures were removed on 24 December.

## 7. Verdict

pass for the mechanism, the publisher and this build. The final file of 0.5.5 repeats runs 7 and 11, gets its Defender report, and step 8 follows its publication.
