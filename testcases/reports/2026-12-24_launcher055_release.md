# Test run report — launcher 0.5.5, the final file and its publication

**Created:** 2026-12-24 00:18 +03:00 Minsk · **Run by:** Claude Opus 5.6, seat updates, session 259c0fee · **Version/build:** KrinikOblivionLauncher_0.5.5.exe, 21,171,200 bytes, SHA-256 f40bdc15e0cba9df2af09ef2041bc8c1deef029749401280f0c8ec12047b1667, public `main` e1fb51b, tag launcher-v0.5.5

## 1. Work

The release of the launcher that assembles a pack from the files of several releases, cases of `plans/179_DONE_piecewise_updates.md`, branch `feature/updates` of OblivionRemastered. The mechanism itself: [report of 23 December](2026-12-23_launcher055_pieces.md). [OWNER] 23 December 2026 23:59 Minsk · «выпускай 0.5.5 лаунчер по твоей готовности».

## 2. Contour

The final file with the guide of 0.4.4 inside. The stand with seven small packs, now with a full 0.5.0 and 0.5.1 in pieces, private desktops, the real 0.4.4 and the candidate c2 of 0.4.5, catalogue 216e07e3cea2. After the publication GitHub without a login. REAL WORLD: accumulated — a game folder with the published 0.4.4, not his own installation; data and machine — his machine, copies of his original game files; path — the public address, the button «Обновить лаунчер» of the published 0.5.0 to 0.5.4.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 23:56 +03:00 | `komp_defender.ps1 -File <exe> -ExpectedHash <sha>` | exit 0, no threats |
| 2 | 2026-12-23 23:59 +03:00 | `komp_updates_live.py . c2/patch ... exe/0.5.*/*.exe` | exit 0, 71 of 71, with the case «the releases of today, without 0.4.5» |
| 3 | 2026-12-23 23:59 +03:00 | `komp_launcher_pages.py`, `komp_launcher_publish.py 0.5.5 draft --tree .work/launcher055` | exit 0, both pages agree with the file, the draft equal to the tree |
| 4 | 2026-12-24 00:10 +03:00 | `komp_updates_install.py` | exit 0, 66 of 66 |
| 5 | 2026-12-24 00:10 +03:00 | `komp_updates_window.py .work/updates/win3 <0.5.4>` | exit 0, 6 of 6, `sheet.webp` read by eye |
| 6 | 2026-12-24 00:11 +03:00 | `komp052_guide.py <exe> <guide 0.4.4> --control <0.5.4>` | exit 0, G1 to G6, the control fails as it has to |
| 7 | 2026-12-24 00:15 +03:00 | `komp_updates_real.py` with c2 | exit 0, R0 to R3 |
| 8 | 2026-12-24 00:15 +03:00 | `komp_launcher_publish.py 0.5.5 publish --tree .work/launcher055` | public, loaded without a login, equal by digest |
| 9 | 2026-12-24 00:16 +03:00 | `links055.py`, two pages in a headless browser | 47 own links, all 200, «Latest» stays at v0.4.4 |
| 10 | 2026-12-24 00:16 to 00:17 +03:00 | `KOMP_PLAYER_LAUNCHER=<exe> komp165_handoff.py --published` for 0.5.0, 0.5.1, 0.5.2, 0.5.3, 0.5.4 | exit 0 five times |

## 4. Checks

- Hygiene: runs 1, 3 and 9
- Functional run: runs 4 to 8 and 10 · read: every file of the installed packs against the catalogue, the window, the public page, the old launcher that becomes 0.5.5

| Case | Status | Observation |
|---|---|---|
| The releases of today, 0.4.4 installed | pass | nothing is offered, the pack plays |
| R0 clean Fixed Vanilla 0.4.4 in English from GitHub | pass | 205.3 MB, 53 files |
| R1 0.4.4 to c2, Full in Russian | pass | 379.4 MB, 14 files of the new release, 824 files equal the catalogue |
| R2 repair, R3 clean Fixed Vanilla | pass | 2.3 MB from v0.4.4 and v0.4.0 · 205.5 MB, 0.9 of them new |
| U14 every release before 0.5.0 is deleted | pass | an update to 0.5.1 and a clean installation of it, a full 0.5.0 needs nothing older |
| The published 0.5.0 to 0.5.4 take 0.5.5 | pass | declined it stays as it is, accepted it is 0.5.5 after the restart, game folder unchanged |
| Page | pass | cover, two language buttons, both downloads, checksum, Defender report |

## 5. Found

- none in the launcher. The guide stand had the number 0.4.3 written into it, it takes the number from the name of the guide now.
- Open: no independent review of this change, [OWNER] ordered the release, told to him at 00:00. It goes with the batch of 0.4.5.

## 6. Traces

`.work/updates`: `real2.txt`, `install4.txt`, `win3`, `pub055/pages.webp`, `pub055/links.txt`. Release: https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.5

## 7. Verdict

pass
