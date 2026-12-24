# Test run report — launcher 0.5.6, settings of the player and folders of older packs

**Created:** 2026-12-24 03:25 +03:00 Minsk · **Run by:** Claude Opus 5.6, seat launcher056, session 111717ae · **Version/build:** KrinikOblivionLauncher_0.5.6.exe, 21,184,512 bytes, SHA-256 a73d5d472b5e67f279cec1ed3f5de78fd57117835c59422d100a867627f42d41, public branch `release/launcher-0.5.6` 2364901

## 1. Work

[Bug 283](../../bugs/283_DONE_komp_launcher_settings_lock.md) and [bug 284](../../bugs/284_DONE_komp_launcher_old_folders.md), the four points of the coordinator in `.work/team045c/launcher056.txt`. [OWNER] 24 December 2026 02:40 Minsk · «На релиз нового лаунчена 0.5.6 есть добро». Case set: the head of [komp056_settings.py](../tools/komp056_settings.py) (S1 to S13, F1 to F9), U20 to U24 in [komp_updates_install.py](../tools/komp_updates_install.py), N1 to N3 in [komp056_window.py](../tools/komp056_window.py), and the stands of 0.5.5.

Covered: a setting that is the same, new or gone in the next version, equal to the new one, read-only, missing, with an older file of the player behind it, with receipts of older launchers · removal, change of edition, language and voice, repair, two updates in a row · a power cut after every change and between two renames, a stop behind the copy, a broken connection, a retry · what is refused, when and with which words · folders that share files, with foreign files, open files, damaged catalogues, links, a launcher inside, a refusal, an interrupted deletion. Not covered: exFAT and network drives, a full disk while the copy is written.

## 2. Contour

The built EXE, throwaway game folders with small packs, a site on 127.0.0.1, private Windows desktops. The step «real» takes the published 0.4.4, the candidate c6 of 0.4.5 staged in pieces, copies of his original game files and the live releases on GitHub. REAL WORLD: accumulated — a full 0.4.4 with a changed `OblivionPerfFix.ini`, not his own installation; data and machine — his machine, the folders of his game were only read; path — the buttons of the window. The update of the launcher itself from the public address waits for the publication, `komp165_handoff.py` of the coordinator.

## 3. Runs

From KUMM, `KOMP_LAUNCHER_TREE=D:/work/ai_sandbox/KUMM/.work/launcher056`. Runs 5 to 9 are the file named above.

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-24 02:59 +03:00 | `komp056_settings.py` | exit 1, 18 of 22: a code page and two expectations of the stand |
| 2 | 2026-12-24 03:04 +03:00 | the control on the published 0.5.5: `komp_arch045.py <0.5.5> D4`, `komp056_settings.py <0.5.5> S3` | red, as it has to be |
| 3 | 2026-12-24 03:15 +03:00 | `closed.sh 1`: `komp_updates_install.py`, `komp056_window.py`, `komp_updates_window.py`, `komp050_review.py`, `komp110_settings.py`, `komp110_extension.py` | 70 of 71 and 4 of 6: the code page of the driver, and N2 looked for the removal in the wrong window |
| 4 | 2026-12-24 03:17 +03:00 | `komp_updates_real.py .work/updates <0.4.4> .work/komp045/stage6/patch <c6>`, file d84f2f52cef2, one sentence of the window older than the final one | exit 0, R0 to R3 |
| 5 | 2026-12-24 03:21 +03:00 | `closed.sh 3`, the six stands of run 3 | exit 0 but `komp050_review.py`: it met the other window stand, one update at a time is allowed on a machine |
| 6 | 2026-12-24 03:23 +03:00 | `komp050_review.py` alone | exit 0 |
| 7 | 2026-12-24 03:21 +03:00 | `komp159_recovery.py`, `komp262.py`, `komp_arch045.py`, `komp056_settings.py`, `komp052_shared.py` | exit 0 five times |
| 8 | 2026-12-24 03:21 +03:00 | `komp040_selfupdate.py`, `komp052_guide.py <exe> <guide 0.4.4>`, `komp_updates_live.py` with 0.5.0 to 0.5.6, `komp159_instance.py`, `komp160_interruption.py` | exit 0 five times |
| 9 | 2026-12-24 03:24 +03:00 | `.work/l056/look.exe` and `freed.exe`, reading only | the look over 823 files takes 0.35 to 0.43 s |

## 4. Checks

Hygiene: NONE.
Functional run: runs 4 to 8 · the installer and the window of the built EXE · read: every file of the game folders by digest, the receipts, the requests at the site, the texts of the boxes, the painted questions by eye.

| Case | Status | Observation |
|---|---|---|
| The setting is the same in the new version, S1, U20 | pass | it stays through two updates, no copy, the download is the same, «Проверить» still offers the file of the pack |
| It is another file in the new version, S2, U21, N1 | pass | the question names it before the download, the copy lies in `.komp/repair-backups`, the new file is in the game |
| Removal, S3, N2 | pass | the copy is kept, the game is what it was, one message says where the file is |
| Full to Fixed and back, language, voice, S4, U24 | pass | a setting of both stays, one of Full alone goes with a copy |
| Power cut and way back, S5 | pass | four stops and one half rename, the bytes of the player are back each time |
| A stop behind the copy, a broken connection, retry, S6, U23 | pass | one copy, the second try goes through |
| A library, a plugin, an archive are changed, S7, U22, N3 | pass | refused before the question, the site gave out the list and the catalogue only, the advice is walked by the buttons and works |
| The kept file changes during the installation, S9 | pass | everything goes back, his newest bytes stay |
| Older folders after the update and after the removal, F1, D3, N1 | pass | the bytes in the question equal the bytes the disk gets back |
| No, foreign files, open files, interruption, launcher inside, links, F2 to F9, N2 | pass | asked once, nothing of others is touched, the rest is offered again |
| Real packs, Full in Russian 0.4.4 to c6 with a changed setting | pass | 387 MB, 823 files equal the catalogue but the changed one, repair puts it back with a copy |
| 0.5.5 and older see the new release | pass | 77 of 77, the published ones offer the launcher first |
| D1 and D2, findings 4 and 5 | as before | not part of this version |

## 5. Found

- None left in the launcher. The number 13.6 GB for his old folders was wrong, deleting them frees 0.36 GB, [bug 284](../../bugs/284_DONE_komp_launcher_old_folders.md).
- Known and left: a copy in `repair-backups` that the player has changed himself is never written over, so the same edit of the same file is refused until that copy is moved away, S13. The refusal names the file and not the way out.
- Known and left: a refusal of «Проверить» itself, a folder in the place of a file or a lost original, still speaks without the name of the file.

## 6. Traces

Branch `release/launcher-0.5.6` of the public repository, in public `main` since the release. The outputs, the pictures of the window and the three small measurements lay in `.work/l056`, deleted on 24 December at 03:35 after the update of 0.5.0 to 0.5.5 from the public address had passed, [report](2026-12-24_launcher056_release.md). The commands of section 3 make them again. The stands that press buttons run one after the other, the others side by side: `komp_updates_install.py` · `komp056_window.py`, `komp_updates_window.py`, `komp050_review.py` · `komp110_settings.py` with `KOMP_TEST_TREE` naming a folder of `.work` that holds the tree as `github`, `komp110_extension.py` with `KOMP_EXTENSION_EXE`.

## 7. Verdict

pass
