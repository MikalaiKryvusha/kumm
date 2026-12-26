# Test run report — launcher 0.6.0, the last review and the publication

> **Created:** 2026-12-27 00:05 +03:00 Minsk · coordinator 15
> **Parent:** [epic 84](../../plans/84_EPIC_launcher060.md) · [the window of the start](2026-12-26_launcher060_start_window.md) · [the cases](../TC_komp060_start.md)
> **Version:** KrinikOblivionLauncher_0.6.0.exe, 22,548,992 bytes, SHA-256 d81083c0b9c33f13a0dda4a8bd2ff2ceb9ba503fa7c7bb5c0e87bdc994e1baf6, built from a clean export of c3a788f, public `main` 4f4c0af, tag launcher-v0.6.0

## Work

The repairs after the last independent review and the release. [OWNER] 26 December 2026 21:53 Minsk · «Добро на решил лаунчера 0.6.0 после ревью» · 22:46 «Делаем релиз лаунчера 0.6.0 и сборки 0.5.0» · 23:36 «Гоу».

The review of 0e499e0: KUMM `.work/review060c/REPORT.md`, verdict «release after the repairs 1, 2 and 3», no blocker. All three and six of the minor findings are repaired in 7cfcbba. They were verified by coordinator 15, nobody else has read 7cfcbba.

## Contour

The exact file of the release on private desktops with made-up games, then on the installed Full RU combined25, then the public page without a login. REAL WORLD: accumulated — his installation and a save from Bruma, 64 of 64 saves verified after the run; data and machine — his machine; path — «Играть» of the release file, and «Обновить лаунчер» of the published older launchers. Not verified there: the visible desktop, a second monitor, Steam.

## Runs

| Moment | Command | Exit / outcome |
|---|---|---|
| 2026-12-26 23:41 to 23:46 | `komp060_ways_back.py`, `probe_way_back_fuzz.py`, `undo_matrix.py` | 7 of 7, copy and waiting red on the build before · 300 states with two faults, no last copy lost, before 15 · 258 states, none lost |
| 2026-12-26 23:47 to 23:55 | `komp060_start.py` S1 to S7, S9 to S13 · `komp060_window.py` · `komp060_failed_start.py` | 24 of 24 · 16 of 16 · 17 of 17 |
| 2026-12-26 23:55 | `komp_defender.ps1 -File <exe> -ExpectedHash <sha>` | exit 0, no threats, signatures 1.467.178.0 |
| 2026-12-26 23:58 to 23:59 | `run15.py real16 world` | «окно игры появилось через 31,8 с», menu, Bruma, exit 0, 64 of 64 |
| 2026-12-27 00:00 | `komp060_manifest.py` · `komp056_settings.py <tree>` · `komp_arch045.py <tree>` | 16 of 16 · 22 of 22 · exit 0 |
| 2026-12-27 00:02 | `komp_launcher_publish.py 0.6.0 check / draft / publish` | public, loaded without a login, equal by digest, «Latest» stays at v0.4.6 |
| 2026-12-27 00:03 | `komp_page_links.py README.md docs/releases/launcher-0.6.0.md` · the page by a browser without a login | 59 own links, none bad · nine pictures of nine decoded, looked at |
| 2026-12-27 00:03 to 00:04 | `KOMP_PLAYER_LAUNCHER=<exe> komp165_handoff.py --published` for 0.5.6 down to 0.5.0 | exit 0 seven times, the last four after a wait for the launcher of another seat |

## Checks

- Hygiene: digests, links, the clean export equal to the tested file.
- Functional run: every button of a start by clicks in both languages, the real game from «Играть» to the world and out, the update of older published launchers on a private desktop · read: the pictures, the logs, the public page.

## Found

- `komp056_settings.py` without a folder tests the published 0.5.6, which goes by the name of a process: beside a running game it is red and says nothing about the new launcher. Give it the tree.
- `komp165_handoff.py` waits for nobody: a launcher of another seat in the same Windows session ends it.
- S8, two minutes without a window, was not repeated on the last build, its lines have not changed since 0e499e0.

## Traces

`.work/coord15`: `*2.txt`, pics15, picsH2, real16, handoff_*.txt, page.png, film · release: https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.6.0

## Verdict

**pass**, published at 2026-12-27 00:02. All seven published launchers from 0.5.0 on update to it
