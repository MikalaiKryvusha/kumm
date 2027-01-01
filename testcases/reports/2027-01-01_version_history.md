# Version history · Plan 94 · 1 January 2027

[TESTED] Offline on Windows. Public branch feature/version-history, commit cf50c95b0b9fbd639ec69aa5a47215d8896ff0da, based on 267724f. No upload, remote update or installation. Integration, authorization, release day and the checklist belong to coordinator 66.

## Acceptance and inventory

- [x] 13 pack and 13 launcher entries. Both README menus lead to the bilingual history. Each language lists 25 dated entries in two tables, newest first. The unreleased pack 0.6.0 stays outside the dated rows. Its offline link says it is in development. The dates for the draft, plan, test and prototype are identified as development dates.
- [x] Read-only gh api releases list identified published pack 0.5.0 and launcher 0.6.0, plus an obsolete draft of 0.6.0. No other release body was available there. Checked Git history in both trees and PROJECT_HISTORY.md. Minsk dates use published_at +03:00 in the preserved coordinator 29 before.json, using publication time. Launcher 0.5.5 was published on 24 December in Minsk. For missing releases see the 16 December RC1, 21 December launcher 0.4.1 and 0.5.0, 22 December launcher 0.5.1 and 23 December pack 0.4.3 reports or history.
- [x] Archive F:/ai_sandbox/KUMM_TEMP/version_history/index.html. The verified set contains 256 files, including 49 Markdown documents, README, 50 browsable pages, 135 distinct images (124 WebP, nine GIF and two SVG), 12 manuals and nine scan reports. The separate originals directory preserves 43 untouched prior working documents, 13 API bodies, two original 0.3.0 files and one Git copy of the 0.4.7 trial, plus SHA256SUMS.txt. Rebuilds do not overwrite originals.
- [x] The 53 distinct images referenced by historical tags or revisions were byte-identical Git objects on the integration branch. Existing screenshots and animations stay in the repository. The two language badges were fetched from the original Shields addresses and committed under docs/media. Four unused placeholders inside comments in 0.6.0 are not images. All 327 rendered images match the source count. The retired download buttons now lead to the installation section, archival guides to their original repository files at 8ae6421. Source author credits and current launcher download buttons remain on the live pages. No remote resource is needed to read the HTML copy. Offline links to external services are inert.
- [x] On the stand a pinned publication date produced two new 0.6.0 pack links with the correct anchors in addition to the previous eight writer changes. An empty date and 29 February 2027 failed before writes. The replay uses the real pre-publication README from cf50c95 and applies the private patch in a disposable repository if needed.

## Early records and limits

| Entry | Source and status |
| --- | --- |
| Pack 0.1.0 | Original text at a987357. Plan 83 describes the draft without uploaded assets. The 11 December offline package and launcher download are in the 0.1.0 smoke report. |
| Launcher 0.1.0 | Reconstructed in January 2027. Public tag 1c921f8, LauncherWindow.cs commands and original README, progress and feedback screenshots unchanged since that revision. No separate original release body found. |
| Both 0.2.0 entries | Reconstructed in January 2027. Launcher changes dab4f69, d31f0ed, 696c07b and 18549a4. The pack folders at 18549a4 still say 0.1.0. The move to 0.3.0 is in 6c46e9a and 0e4cf53, with cancellation of 0.2.0 recorded in plans 83 and 84. No 0.2.0 publication claimed. |
| Both 0.3.0 entries | Original notes_v0.3.0.md and notes_launcher_v0.3.0.md in OblivionRemastered/releases/0.3.0. PROJECT_HISTORY records publication at 00:04 Minsk on 12 December and the later re-release. The file wording is preserved even where the later launcher changed. |
| Pack 0.4.7 | Restored the actual trial text from 3d98aa6. It was superseded by 0.5.0 at e07bedb. No publication claimed. |

## Repeat after integration

From KUMM, use the public worktree containing this commit. The defaults point at the coordinator's public integration checkout and the F: archive. Before publication use the explicit pending argument. Supply RELEASE_DATE in release.env on the actual Minsk publication day. Apply .work/coord66/readme_history.patch in the private tree once. The wrapper supplies KOMP_RELEASE_DATE to the writer. Keep the date fixed for retries. After readme, omit --pending on both archive commands. Preserve an original copy of any new release body before deletion.

    python -B -X utf8 testcases/tools/komp_version_history.py --repo .work/ft_history --pending 0.6.0
    python -B -X utf8 testcases/tools/komp_version_history.py --repo .work/ft_history --pending 0.6.0 --check
    python -B -X utf8 testcases/tools/test_komp_version_history.py -v
    python -B -X utf8 testcases/tools/test_komp043_publish.py

The readback found 491 working links with 336 anchors. Chrome in offline mode at 390 × 844 opened the index and followed launcher 0.1.0 RU, pack 0.3.0 EN and pack 0.4.1 RU back and forth. The old 0.4.1 table stretched the page to 453 px. After the CSS correction all three pages and the index were 390 px, all their images loaded, no network request. A separate text-only width check with images blocked covered all 49 documents at 390 px. The four regression groups cover missing notes, dates, wrong version or language links, unavailable or external media, path traversal, corrupt copies, animation preservation and repair. All four passed in 7.307 s. After adding date-bound history to the fixture a low-priority rehearsal first exceeded 60 s (65.81 s). Invoking the Git binary directly without the extra Windows shim reduced the final full replay to 34.30 s, with six broken variants still refused.

## Missing illustrations for the operator after 0.6.0

This is a shot list only. Check the actual historical build before capture. Label any later illustration with its actual version.

| Version | Subject and place |
| --- | --- |
| Pack 0.1.0 | The local map and lighting in Bruma at dusk. The existing note had no scene. |
| Pack 0.3.0 | A conversation in the Imperial City with Russian subtitles, then the same place in English. |
| Pack 0.4.0 | Equip four rings in the inventory, then save an appearance in the character editor. |
| Launcher 0.2.0 | If the historical prototype is available, show the version under the logo with an installed pack and the blank space without one. |
| Launcher 0.3.0 and 0.4.0 | The first Full installation and the subsequent edition selector in the installation dialog. |
| Launcher 0.4.1 and 0.5.0 | Download and disk estimate, then discovery of the Steam copy on a clean stand. |
| Launcher 0.5.1 and 0.5.2 | File restore after removal and the space estimate on the same stand. |
| Launcher 0.5.3 and 0.5.4 | Open the installed guide offline and restore the whole launcher window from the taskbar. |
| Launcher 0.5.5 and 0.5.6 | Check prerequisites for an update, then update a stand with a changed mod setting. |

No distinct pack scene exists for the planned 0.2.0. Build 0.4.7 was a trial of the update and start path. Existing 0.1.0 launcher screenshots are already in the reconstructed note. No game or launcher run took place for this task.
