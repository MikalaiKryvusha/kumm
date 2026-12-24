# Test run report — the whole Russian voice pack of GarikGrea for 0.4.3, built and checked without the game

**Created:** 2026-12-23 02:21 +03:00 · **Run by:** Claude Opus 5.6, seat `voices` · **Version/build:** published pack 0.4.2 (catalogue 7c3aec8f4fc7), Steam 1.512.105.0, branch `0.4.3-voices` of the private pack

## 1. Work

Sound, mouth animations and old archives for every line of the game, not for one scene. Basis: [bug 274](../../bugs/274_DONE_komp_voice_demo_crashes.md), row C of [epic 175](../../../OblivionRemastered/plans/175_EPIC_komp043.md), the assignment of the coordinator of 01:42.

## 2. Contour

The five archives of the author (sizes and sha256 are his), the published pack folder in the root of the game and the game's own archives, all only read. Everything built lies in `.work/voice_lipsync/full`. No game was started, the installation, the saves and the lock were not touched.

REAL WORLD: accumulated — not touched; data and machine — the published files on Nikolai's machine; path — not walked. He has heard and seen the prison scene and the talk of Ilav, built from the same data by the earlier tools.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 01:46 +03:00 | `lips.py … --only Misc,Arena` | 1 · four faces of Amusei refused, the check was too strict, see Found |
| 2 | 2026-12-23 01:48 to 02:13 +03:00 | `lips.py <src> <pack> --jobs 6` | 0 · 107,796 animations, 27.75 GB raw, 8.03 GB packed, none broken |
| 3 | 2026-12-23 01:52 to 02:02 +03:00 | `voices.py <src> <present pak> <pack>` | 0 · 94,121 names in three paks, 2.69 GB, read back by check sums |
| 4 | 2026-12-23 02:05 +03:00 | `test_voices.py` | 0 · 7 tests, 40 s |
| 5 | 2026-12-23 02:14 +03:00 | `step.py` on the catalogue 7c3aec8f4fc7 | 0 · the sizes below |
| 6 | 2026-12-23 02:14 +03:00 | `table.py` with the author's archives | 1 · 263 lines cut |
| 7 | 2026-12-23 02:18 +03:00 | `archives.py`, then `table.py` with the repaired archives | 1 · no line cut. The 1 came from two pieces of film music without a readable length, they are no lines, `table.py` was corrected after it |
| 8 | 2026-12-23 02:31 to 02:35 +03:00 | `table.py` again, `test_voices.py`, `test_pak.py`, `test_step.py`, `step.py … accept` | 0 · no line cut, 8, 6 and 3 tests, 71 check sums in `accepted.json` |

The commands with their folders stand in `tools/pack043/voices/README.md` of the branch.

## 4. Checks

Hygiene: test_pak.py 6 of 6 · test_step.py 3 of 3 · test_voices.py 8 of 8
Functional run: NONE

| Case | Status | Observation |
|---|---|---|
| Every animation is readable the way the engine reads it | pass | 107,796 of 107,796 before packing, afterwards `retoc verify` compared every chunk |
| The check refuses the file that ended the game on 22 December | pass | the number on the wrong place, a shortened stream, a curve at a wrong place, the English length |
| Coverage of the faces | pass | 107,792 of the 108,343 animations of speech in the game. The 551 left are shouts of pain and lines he has no Russian sound for |
| The mouth belongs to the sound the game plays | pass | 0 of 105,917 lines with a face differ by more than 0.15 s |
| No line is cut by the old archive | pass | 263 names before, by up to 7.62 s, 0 after. All 135,020 between −0.01 and +0.28 s. Only some of them are ever heard: 70 have the name the game uses today, 16 of those a face of their own voice. The others are names of 2006, the line of today stands beside them under another quest or topic and was right already |
| The table sees a cut line | pass | with the English `AltarDeluxe.bsa` all 51 lines of Ilav are red, Nikolai heard that on 23 December 00:23 |
| No line that is Russian today turns English | pass | 358 stay English, the sounds only our pack has lie in a pak of their own |
| The two Fixed editions stay as they are | pass | the catalogue compared variant by variant |

Not covered: everything in the game, the launcher with these files, two names of one content read by the engine, an update over a real 0.4.2.

## 5. Found

- The author stores one recording up to several times for the races that share it: 5.75 GB of sound are 2.65 GB of different recordings.
- 263 names in his archives are shorter than their sound, 214 more than 0.3 s longer. Repaired by `archives.py`. Only some of them are ever heard: 70 have the name the game uses today, 16 of those a face of their own voice. The others are names of 2006, the line of today stands beside them under another quest or topic and was right already. Example: the announcer of the Arena is `arenadialogue_icannouncer_00048377` in the old list and `arenaic_icannouncer_00048377` in the game, the second one was right. Counted at 02:31, corrected here: the first text of this report called all 263 cut lines.
- Four faces of Amusei have a track and 12 bytes behind the curves. The game's own files are the same, `lips_check.py` had refused them wrongly.
- **Free space.** The launcher keeps the downloaded pack in the game folder and installs copies. An update by 11.46 GB needs about 24 GB, epic 175.

Size of the update from 0.4.2: 11,456,642,533 bytes in 71 files. Lips 8,043,810,904, sound 2,685,834,606, old archives 726,997,023. The Russian Full grows from 7,393,445,587 to 13,885,896,067 bytes.

## 6. Traces

- `.work/voice_lipsync/full/pack` the built files, `full/archives` the repaired archives, `full/table.tsv` four lengths of every line, `full/lost.tsv` the lines only our present pack speaks
- `.work/voice_lipsync/files` the author's archives, `src` the same unpacked

## 7. Verdict

`partial` — built, complete and consistent by every length, not in the game yet.
