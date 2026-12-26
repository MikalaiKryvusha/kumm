# Epic 186, phase 5, rehearsal: the whole release 0.5.0 and the published launchers

> **Created:** 2026-12-27 · coordinator 16 · **Parent:** [epic 186](../../../OblivionRemastered/plans/186_EPIC_komp050_release.md), phase 5

## Work

Does every published launcher offer and read a pack that lies whole in one release, format 1, also when the older packs are gone? Basis: points 1 and 2 of «Accepted when» of epic 186, his word that 0.5.0 comes with all its files and that the older packs leave later.

## Contour

Rehearsal out of candidate p15a, catalogue 0abf536154fd, with the notes of the branch without their `draft:` and `media:` marks. Launchers 0.5.0, 0.5.1, 0.5.2, 0.5.3, 0.5.4, 0.5.5, 0.5.6 and 0.6.0 as published, their own methods by reflection. The live list of releases of 01:07. No window, no network, no game.

## Runs

- 2026-12-27 01:06 +03:00, from `.work/release050/rehearsal`: `make_manifest.py Krinik_Oblivion_Mod_Pack_0_5_0 --tag v0.5.0 --version 0.5.0 --out stage`, then `cumulative.py stage delivery --notes notes.md`
- 2026-12-27 01:08 +03:00: `python -B -X utf8 testcases/tools/komp_updates_whole.py .work/release050/whole .work/release050/rehearsal/delivery .work/release050/rehearsal/Krinik_Oblivion_Mod_Pack_0_5_0 .work/updates/exe/*/*.exe`, 26 s

## Checks

Hygiene: the gate of `cumulative.py` for the guide and the words of a test build passed, 155 files, 14,505,452,393 bytes, reuse 0.

Functional run: every launcher read the feed and named what it would do and fetch.

| Case | Result |
|---|---|
| W1 0.4.1 and 0.4.6 installed, both orders of the feed, 8 launchers | pass, all offer the pack |
| W2 nothing installed | pass |
| W3 and W4 every older pack deleted from GitHub | pass, all still offer it |
| W5 what is fetched for each of the eight variants | pass, all of it from v0.5.0. Clean: Fixed 0.21 to 12.4 GB, Full English 2.1 GB, Full Russian with the Russian voices 14.3 GB |
| W6 a newer launcher is out | pass, the seven older ones offer the launcher first |
| W7 the release lacks a file, holds another one, is still being uploaded | pass, 0.6.0 does not offer it and names the file |

## Found

- none.
- Not covered: the installation itself into a game folder. `komp_updates_real.py` has learned a whole release for it, KOMP_UPDATE_LIMIT, it wants the game closed. NOT-TESTED so far.

## Traces

`.work/release050`, the case folders in `.work/release050/whole/cases`.

## Verdict

pass for what a launcher decides. The same run is repeated on the delivery of the last composition.
