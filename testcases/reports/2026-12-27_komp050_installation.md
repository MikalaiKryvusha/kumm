# Epic 186, phase 5: the whole release 0.5.0 is installed over every older pack

> **Created:** 2026-12-27 · coordinator 17 · **Parent:** [epic 186](../../../OblivionRemastered/plans/186_EPIC_komp050_release.md), phase 5 · [the rehearsal of the feed](2026-12-27_komp050_whole_release.md)

## Work

Does the launcher bring a player from 0.4.1, 0.4.4, 0.4.5 and 0.4.6 to the whole release, keep or save the changed settings, repair and remove. Basis: acceptance of epic 186, the promises of the guide.

## Contour

The delivery out of the last composition f17, catalogue b27f6a4bcaab: 155 files, 14,509,822,874 bytes, notes of the branch without their marks. The sources of the released launcher 0.6.0, `.work/launcher057`. A made-up game folder with the stock files copied from the installed game, the new release served on 127.0.0.1, the older ones live from GitHub. The installed game is not touched.

## Runs

- 2026-12-27 05:56 +03:00: `make_manifest.py` and `cumulative.py` of `github/pack` as in the rehearsal, reuse 0
- 2026-12-27 05:57 to 05:58 +03:00: `komp_updates_real.py .work/release050/real <0.4.6> .work/release050/rehearsal/delivery .work/release050/rehearsal/Krinik_Oblivion_Mod_Pack_0_5_0`, all cases, KOMP_UPDATE_LIMIT 16000000000
- 2026-12-27 05:59 to 06:07 +03:00: the same with `--short` for 0.4.5, 0.4.4 and 0.4.1, the last one twice, 0.4.5 again behind the change of the stand
- 2026-12-27 06:08 +03:00: `komp_updates_whole.py` with the eight published launchers

## Checks

Hygiene: the gate of `cumulative.py` for guide and notes passed.

Functional run: the launcher's own transaction, every file of the game folder compared by SHA-256 behind each step.

| From | Download | Files of 0.5.0 | R1 update | R2 repair | R4 removal | R3 clean Fixed Vanilla in English |
|---|---:|---:|---|---|---|---|
| 0.4.6 | 111 MB | 861 | pass | pass | pass | pass, 211 MB |
| 0.4.5 | 116 MB | 861 | pass | pass | not run | not run |
| 0.4.4 | 486 MB | 861 | pass | pass | not run | not run |
| 0.4.1 | 11.9 GB | 861 | pass | pass | not run | not run |

Two settings files were changed by hand before each update: the one that is new in 0.5.0, `OblivionPerfFix.ini`, was replaced and its copy lies in repair-backups, the other one stayed. The eight launchers: every case of W1 to W7 passed.

## Found

- The first run from 0.4.1 stopped: the launcher found no stock `AltarDeluxe.bsa` and changed nothing. The made-up folder had only the stock files of the old pack. Repaired in the stand, 0.4.5 as the control.
- After the removal `levels.txt` of KrinikOblivionGraphics stays, the module writes it in the game, KUMM bug 301, as before.
- ✅ The clean Full in Russian with the voices passed at 11:08, [the report of the morning](2026-12-27_komp050_morning.md). Not covered: a game without `AltarDeluxe.bsa` at all. A download that breaks off.

## Traces

`.work/coord17/real*.txt`, `whole.txt`. The delivery `.work/release050/rehearsal/delivery` stays for the draft.

## Verdict

pass for the update from every pack the players have. The clean Full passed on 27 December at 11:08.
