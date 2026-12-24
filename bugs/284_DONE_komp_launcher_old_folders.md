# Bug 284 — the folders of older packs stay on the disk for good

**Status:** ✅ DONE, launcher 0.5.6 is public
**Severity:** S2, up to 14 GB of a player's disk after a removal, and he is not told
**Version/build:** launcher 0.5.5 · **When/context:** 24 December 2026 02:36, review of the architecture, seat arch045
**Goal:** Achieve. After an update and after a removal the player knows which folder is of no use any more and can let the launcher delete it.
**Fixing:** with [bug 283](283_DONE_komp_launcher_settings_lock.md)

## Symptom

`Krinik_Oblivion_Mod_Pack_0_4_x` in the folder of the game stays after every update, the last one after the removal. No text of the launcher says so. A removed Full in Russian leaves about 14 GB. On the machine of Nikolai the folders 0.4.0, 0.4.1 and 0.4.2 hold 15.35 GB, but deleting them frees 0.36 GB only: nearly every large file has more names in our working folders, `OblivionRemastered/_work` and `KUMM/.work` (measured with `fsutil hardlink list`, 24 December 2026 03:13). The 13.6 GB named here before counted the names inside the game folder alone.

## Repro (deterministic)

`python -B -X utf8 testcases/tools/komp_arch045.py`, case D3: two older folders hold 692 MB for nothing, deleting them harms nothing.

## Root cause

`OfferOldBundle` waits for the argument `--old-bundle`, which nobody passes, and for `pack\modpack.json`, a file of the Conan launcher. [Report](../testcases/reports/2026-12-24_komp045_architecture.md), finding 2.

## Fix plan

- [x] One question with the size in gigabytes after a finished update and after a removal, nothing is deleted without a yes.
- [x] Only folders of our own name, only files their catalogue names. A file of somebody else keeps its folder.
- [x] Never the folder of the installed pack while it is installed, the repair and the change of voices read it.
- [ ] Left to the seat `docs056`: the README of 0.4.5 says that the folder may be deleted after the removal.

## Decisions made without the owner

- His own three old folders are not touched, he is asked about them.
- A folder of a newer version that was fetched and is not installed yet is not offered, it spares the next attempt the download.
- The question appears once a folder. A window that is closed over it counts as «Нет».

## Links

[Bug 283](283_DONE_komp_launcher_settings_lock.md) · [the review](../testcases/reports/2026-12-24_komp045_architecture.md)

## ✅ STATUS: DONE (2026-12-24 03:31 +03:00)

[Launcher 0.5.6](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.6), public since 24 December 2026 03:27 +03:00, the file on GitHub equals the tested one, SHA-256 a73d5d472b5e.

- Hygiene: NONE.
- Functional run: the built EXE by its installer and by its buttons on a private desktop, small packs and the real 0.4.4 and c6, F1 to F9, D3, N1 and N2 of the [report](../testcases/reports/2026-12-24_launcher056_settings.md). Read: the bytes on the disk before and after against the number in the question.
- What was left goes on in [the plan of the next version](../plans/launcher057_backlog.md).
