# Test run report — launcher 0.5.6, the publication

> **Created:** 2026-12-24 03:30 +03:00 Minsk · seat main045c, session dc29b3be
> **Parent:** [the stands on the final file](2026-12-24_launcher056_settings.md), seat launcher056 · bugs [283](../../bugs/283_DONE_komp_launcher_settings_lock.md) and [284](../../bugs/284_DONE_komp_launcher_old_folders.md)
> **Version:** KrinikOblivionLauncher_0.5.6.exe, 21,184,512 bytes, SHA-256 a73d5d472b5e67f279cec1ed3f5de78fd57117835c59422d100a867627f42d41, public `main` be7b14b, tag launcher-v0.5.6

## Work

The release of the launcher that keeps the settings files of a player, refuses before a download and offers old setup files for deletion. [OWNER] 24 December 2026 02:40 Minsk · «На релиз нового лаунчена 0.5.6 есть добро».

## Contour

The final file, its digest compared before the scan, in the draft and after the publication. The coordinator read 404e8dc whole and wrote none of it. After the publication GitHub without a login. REAL WORLD: accumulated — a disposable game folder with the receipt of the published pack, not his installation; data and machine — his machine; path — the public address, the button «Обновить лаунчер» of the published 0.5.0 to 0.5.5.

## Runs

| Moment | Command | Exit / outcome |
|---|---|---|
| 2026-12-24 03:26 +03:00 | `komp_defender.ps1 -File <exe> -ExpectedHash <sha>` | exit 0, no threats, signatures 1.467.135.0 |
| 2026-12-24 03:27 +03:00 | `komp_launcher_pages.py .work/launcher056 .work/l056pub 0.5.6` | exit 0, notes and README agree with the file |
| 2026-12-24 03:27 +03:00 | `komp_launcher_publish.py 0.5.6 check / draft / publish --tree .work/launcher056` | public, loaded without a login, equal by digest, «Latest» stays at v0.4.4 |
| 2026-12-24 03:28 +03:00 | `komp_links.py <notes> <README>` | 12 addresses, all 200 |
| 2026-12-24 03:28 to 03:30 +03:00 | `KOMP_PLAYER_LAUNCHER=<exe> komp165_handoff.py --published` for 0.5.5, 0.5.4, 0.5.3, 0.5.2, 0.5.1, 0.5.0 | exit 0 six times |

## Checks

- Hygiene: the pages, the links, the digests.
- Functional run: the six published launchers on a private desktop · read: the buttons of the window, the file that stands there after the restart, the public page by eye.

| Case | Status | Seen |
|---|---|---|
| An older launcher sees 0.5.6 | pass | «Update launcher» and «What's new» appear in all six |
| Declined | pass | it stays what it was |
| Accepted | pass | after the restart it is the new file |
| The public page | pass | cover, two language buttons, two downloads, checksum, Defender report, both halves |

## Found

none

## Traces

`.work/l056pub`: `handoff_*.txt`, `page.webp`, `release.json`. Release: https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.6

## Verdict

**pass**
