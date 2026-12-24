# Test run report — the 0.4.2 candidate on disk

**Created:** 2026-12-22 15:54 +03:00 · **Run by:** Claude Opus 5.6 · **Version/build:** catalogue ac6282200bd2f75ffa9f2a6d4a8b356cce130ea7a71e06dd793bdd5090f89ae7

## 1. Work

Phase 1 of epic 169 against acceptance 1 of the [epic](../../../OblivionRemastered/plans/169_DONE_EPIC_komp042.md) and the checks of [plan 170](../../../OblivionRemastered/plans/170_DONE_epic169_1_candidate.md): the candidate holds the five chosen changes and nothing else, a repeated build gives the same bytes, damaged input is refused.

## 2. Contour

Offline build in `.work/komp042`, no game run. Input: the published 0.4.1 catalogue 28d6d47ad1a9 from `.work/komp041/_work/full05`. Sources: private branch 0.4.2 at 63ed51c, mod sources branch 0.4.2 at 1fd3452. The builder itself was committed right after the runs as ff18bdd. Python 3.14, Lua 5.4.6, MSVC build tools, game 1.512.105.0.

REAL WORLD: nothing was installed. The candidate has not been seen in the game yet, that is phase 2.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-22 15:47 +03:00 | `gh release download v0.4.1 -R MikalaiKryvusha/krinik-oblivion-mod-pack -p manifest.json -D komp042/_work/pub041`, then `python -X utf8 komp042/_work/check_input.py` | 0 · 677 local files equal the published manifest by SHA-256 |
| 2 | 2026-12-22 15:51 +03:00 | `python -B -X utf8 -u tools/pack042/build.py ../komp041/_work/full05/Krinik_Oblivion_Mod_Pack_0_4_1 D:/Games/Oblivion/Oblivion_Remastered _work/full01` | 1 · my error in the builder, a dictionary passed where status.py expects a module. The version ledger did not move |
| 3 | 2026-12-22 15:52 +03:00 | the same command after the correction | 0 · 12 s, catalogue ac6282200bd2 |
| 4 | 2026-12-22 15:52 +03:00 | the same command with `_work/full02` | 0 · the same catalogue and object list, ledger unchanged |
| 5 | 2026-12-22 15:53 +03:00 | `PACK041=… PACK042=… python -B -X utf8 -m unittest -v tools/pack042/test_build.py` | 0 · 15 of 15 |
| 6 | 2026-12-22 15:53 +03:00 | `python -B -X utf8 -m unittest tools/pack041/test_mod_versions.py` | 0 · 9 of 9 |

## 4. Checks

Hygiene: build checks 15/15, version counter 9/9, class name replay in both orders (the previous source fails it), `luac -p` on every changed script.
Functional run: NONE

| Case | Status | Observation |
|---|---|---|
| Input is the published 0.4.1 | pass | 677 of 677 files |
| Exact difference in all four Full variants | pass | 5 added, 15 removed, 6 changed |
| File counts | pass | Full RU 681, Full EN 652, with the other voice 676 and 657 |
| Fixed EN 45 and RU 61, both voices | pass | identical by hash |
| Plugin order, update rules, game version | pass | unchanged |
| Second build | pass | same catalogue, same 667 objects |
| Plugin KrinikOblivionRussianNames.dll | pass | 48d5aa3aa3b2, the binary already tested in the game |
| Versions | pass | Tweaks 1.0.0 build 8, RussianNames 1.0.0 build 3, Chameleon 0.9.0 build 1 |
| Refused input | pass | changed Rabbit's script, missing StatusEffectFix file, plugin already present, Fixed sharing a changed file, another release |
| Refused output | pass | poison, DevTools and SSRFix plugins, wider FOV table, StatusEffectFix returning, changed Fixed, changed plugin order, missing variant, edited script, wrong build number, missing module |
| Menu label 0.4.2 | pass | looked at the picture, the generator still gives the published 0.4.1 label byte for byte |

## 5. Found

- The epic expected 680 and 651 files. It did not count the Chameleon's own version.json. 681 and 652 are correct, the epic and the research are corrected.
- A local public branch 0.4.2 already existed from the launcher work of 21 December. It was an ancestor of main without own commits and was fast-forwarded.

## 6. Traces

- `.work/komp042/_work/full01.log`, `full02.log`, `pub041/manifest.json`. The second build was deleted after the comparison.
- Candidate: `.work/komp042/_work/full01/Krinik_Oblivion_Mod_Pack_0_4_2`. 656 objects are hard links to the 0.4.1 payload, 11 are new, 142,828 bytes.

## 7. Verdict

partial — acceptance 1 holds on disk, the game has not run this candidate yet.
