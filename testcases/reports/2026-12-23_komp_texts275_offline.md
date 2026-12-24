# Test run report — bug 275, the lost texts of both Full editions, everything without the game

**Created:** 2026-12-23 00:07 +03:00 · **Run by:** Claude Opus 5.6, seat `ru_texts` · **Version/build:** published pack 0.4.2 (catalogue 7c3aec8f4fc7), Steam 1.512.105.0, branch `0.4.3-ru-texts` at c19ac97

## 1. Work

The build step `tools/pack043/texts.py` that gives lost texts back, and `table.py` that reads what a player of each edition sees. Basis: [bug 275](../../bugs/275_DONE_komp_lost_texts.md), rows D and F of [epic 175](../../../OblivionRemastered/plans/175_EPIC_komp043.md).

## 2. Contour

The published pack folder in the root of the game and the plugins of the game, both only read. No game was started, the installation, the saves and the lock were not touched.

REAL WORLD: accumulated — not touched; data and machine — the published files on Nikolai's machine; path — not walked, no player has seen the result.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | between 2026-12-23 00:03 and 00:06 +03:00 | `python -B -I -X utf8 tools/pack043/test_texts.py` with PACK042, GAME and WORK set | 0 · 10 tests, 129 s |
| 2 | the same minutes | `python -B -I -X utf8 tools/pack050/test_bashed.py` with PACK042 and PLUGINS set, both steps of bug 273 on this branch | 0 · 14 tests, 21 s |

## 4. Checks

Hygiene: 10 of 10 and 14 of 14 tests of the build steps
Functional run: NONE

| Case | Status | Observation |
|---|---|---|
| Only seven plugins change, in every Full variant, both Fixed editions stay | pass | catalogues compared file by file |
| The two languages differ in the Bashed Patch only | pass | |
| The English edition has a text at every place | pass | 35 places without one before, none after |
| What stays in the Russian edition is the reviewed list | pass | the whistle, the bag and the four camps wait for the new table |
| Block carries the five keys of the remaster | pass | LOC_DE_SkillBlock and LEVEL0 to LEVEL3 |
| A changed script and back gives the same bytes | pass | small script with an If, a MessageBox with buttons and two blocks |
| Another text, a missing text and a wrong block length are refused | pass | |
| A second call changes nothing | pass | |

Not covered: cases with missing plugins or another load order, the order with `bashed_voices.py` and `bashed_remaster.py` before this step, everything in the game.

## 5. Found

- [Bug 275](../../bugs/275_DONE_komp_lost_texts.md): three causes, one of them in the English edition.
- The test of the whole pack takes two minutes, because every variant is read again for each call. A store of the plugins already read would cut it.

## 6. Traces

`tools/pack043/test_texts.py` repeats everything. The working files of the search are deleted.

## 7. Verdict

partial — the plugins are repaired by the tests, the 18 new strings are not made, nobody has seen a text on the screen.
