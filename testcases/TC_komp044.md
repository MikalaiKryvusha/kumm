# Test cases — pack 0.4.4, Fixed Vanilla in step with Full

> **Created:** 2026-12-23 18:25 +03:00 +03:00 Minsk · **Under test:** pack 0.4.4, branch `0.4.4-fixed-ru` of both Oblivion repositories, launcher 0.5.3
> **Test basis:** the words of the owner of 23 December 17:58 to 18:14, verbatim in [bug 279](../bugs/279_DONE_komp_fixed_ru_voices.md) · house rules 46h and 46i
> **Status:** open, see the rows. Results in `reports/2026-12-23_komp044_fixed.md`

## Without the game

| # | Case | Expected | Status |
|---|---|---|---|
| A1 | `tools/pack044/test_build.py`, the composer on the published 0.4.3 and on broken catalogues | Every file 0.4.3 had left behind is refused alone, the published 0.4.3 as a whole, a missing piece of a module, a reason nobody needs | pass, 12 of 12, 23 December 18:20 |
| A2 | `komp_perffix_latest.py` on the candidate and on 0.4.3 | Green, and red for the four Fixed variants of 0.4.3 | pass, 18:08 for candidate 2, 18:07 for 0.4.3 |
| A3 | The Russian texts of Fixed: plugins against the tables, and both editions with each other | Nothing to repair, other texts only where a mod of Full renames a place | pass, 18:12 |
| A4 | `komp_guide_check.py` on the guide of 0.4.4 | Every line ok | pass, 18:06 |

## The game, the player's path

| # | Case | Expected | Status |
|---|---|---|---|
| B1 smoke | Fixed RU: the main menu | Logo, 0.4.4, «Отзыв» where Full has them, no error in UE4SS.log | pass 18:20 |
| B2 smoke | Fixed RU: a new game, Valen Dreth, the guards, the Emperor | Russian speech to the last word, the mouth moves, the sounds are those of GarikGrea | pass 18:24 to 18:35 |
| B3 | Fixed RU: the film of a new game | Its Russian sound | pass 18:23 |
| B4 smoke | Fixed EN: the main menu | Logo, 0.4.4, «Feedback» where Full has them | pass 18:39 |
| B5 smoke | Fixed EN: a new game, a minute in the prison | English speech and text, no crash | pass 18:49 |
| B6 neighbours | The Performance Fix writes its version, no crash record | 2.0.2 in its log | pass |
| B7 control | Full RU of 0.4.4: the main menu | As in 0.4.3 with the number 0.4.4 | installed by hash, not seen in the game |

## Russian names, candidate 5, [bug 205](../bugs/205_DONE_komp_load_1509.md)

[OWNER] 23 December 2026 19:03 Minsk · «lj,fdkztv ctqxfc», the English layout for «добавляем сейчас». 19:26, about the same work · «имя класса?» · «сейвы?» · «это не сломается?». Results in `reports/2026-12-23_komp044_names.md`.

| # | Case | Expected | Status |
|---|---|---|---|
| C1 smoke | Fixed RU: «Криник» typed by keys in the editor | The field takes it, both saves carry the clean name | pass 19:21 |
| C2 smoke | Fixed RU: the named save after a cold start | 32 s in the world | pass 19:24 |
| C3 smoke | Fixed RU: the autosave after a cold start | 32 s in the world | pass 19:29 |
| C4 | Fixed RU: a save of a Russian hero made in Full | 32 s in the world | pass 19:25 |
| C5 | Fixed RU: a class «Ёж Леса», a named save, a cold start | It loads, the health bonus of the class is there | pass 19:36 |
| C6 smoke | Fixed EN: the save of C5 | 32 s in the world | pass 19:44 |
| C7 smoke | Full RU without the old plugin: named save, autosave | 32 s in the world each | pass 19:52 |
| C8 | Full EN: the save of C5 | 32 s in the world | pass 20:06 |
| C9 | The library is ready before the first load | One line in UE4SS.log before the title screen | pass 19:19 |

## The launcher, its own code on a copy of the game

| # | Case | Expected | Status |
|---|---|---|---|
| L1 smoke | Fixed RU, 0.4.3 to 0.4.4 | Every file by hash, everything new is the file of Full | pass 19:00 |
| L2 | Fixed EN, 0.4.3 to 0.4.4 | Every file by hash | pass 19:00 |
| L3 | Fixed RU, 0.4.0 to 0.4.4 | Every file by hash, 11.5 GB fetched, the dropped transfer goes on from its half | pass 19:09 |
| L4 | Full RU, 0.4.3 to 0.4.4 | About 6 MB | pass 19:04 |

## Left out

Shivering Isles, Knights and the voice of the neural network in Fixed: the files are byte for byte those that were heard in Full, cases V2 to V7 of [TC_komp043](TC_komp043.md). English text with Russian voices in the game: the same voice files, only the catalogue is checked. A gamepad.
