# Test run report — Russian voices, bug 273 and the sound recorder, everything without the game

**Created:** 2026-12-22 22:48 +03:00 · **Run by:** Claude Opus 5.6, seat `voices` · **Version/build:** published pack 0.4.2 (catalogue 7c3aec8f4fc7), Steam 1.512.105.0, branch `feature/voices`, first step at f3660f9, second step uncommitted

## 1. Work

The two build steps that repair the Bashed Patch, [bug 273](../../bugs/273_DONE_komp_ru_alt_voice.md), and the tools for the game run that will follow: the recorder for the sound of one process and the comparison that names the sound file which was played.

## 2. Contour

The published pack folder in the root of the game and the plugins of the installed Full RU 0.4.2, both only read. No game was started, no file of the installation was changed.

REAL WORLD: accumulated — not touched; data and machine — the published files on Nikolai's machine; path — not walked, no player has heard the result.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-22 22:47 +03:00 | `python -I -X utf8 tools/pack050/test_bashed.py` with PACK042 and PLUGINS set | 0 · 14 tests, 18 s |
| 2 | 2026-12-22 22:47 +03:00 | `python -X utf8 .work/voice_lipsync/tools/heard_stand.py` | 0 · two of two sounds named |
| 3 | 2026-12-22 22:28 +03:00 | `game_sound.exe <process> 5 rec_direct.wav` and the same for the child of a process, a quiet tone playing | 0 · 4.98 s and 4.99 s of sound, −45.0 dB both |
| 4 | 2026-12-22 22:27 +03:00 | `game_sound.exe <process of say.py> 32 test_say.wav` | 0 · only silence, −91 dB. The process was still running at the end, whether the speech had begun is not known. Run 3 followed |

The moments of runs 3 and 4 are the times of the written files.

## 4. Checks

Hygiene: 14 of 14 tests of the build steps, the published patch refused with 237 people as the red case
Functional run: NONE

| Case | Status | Observation |
|---|---|---|
| The published patch is refused | pass | 237 people with the second voice, among them M'aiq |
| Voices: one file changes in the two variants with Russian sound, the others stay | pass | catalogue compared file by file |
| Voices: every other byte of every person stays | pass | 237 fields fewer, nothing else |
| Names and lists equal the game's own plugin | pass | 15 records against AltarESPMain.esp |
| The audit finds the 15 records before and none after | pass | one of them is named after the mod that touched it in between |
| Order of the steps, second call, two builds | pass | equal catalogues and bytes |
| Damaged files and catalogues are refused | pass | cut file, wrong head, other load order, missing plugin, one changed byte |
| The comparison names the right sound in noise with echo | pass | 0.93 and 0.90, the next best 0.14 |
| The recorder takes the sound of a process and of its child | pass | quiet tone, twice |
| People speak Russian in the game | blocked | the game is taken by the combat run, `voices.py go` is the next step |
| The cutlass has its Russian name in the game | blocked | the same run |

## 5. Found

- [bugs/273](../../bugs/273_DONE_komp_ru_alt_voice.md), found while counting the English lines

## 6. Traces

`KUMM/.work/voice_lipsync`: `lists/lines.tsv` (every line, its sound, its language), `lists/english.tsv`, `runs/stand/` (the made-up recordings), `bin/rec_*.wav`. `KUMM/.work/ft_voices/_work/bashed_audit.tsv`. Not in git.

## 7. Verdict

partial — the steps do what they say with the published files, nobody has heard the result in the game.
