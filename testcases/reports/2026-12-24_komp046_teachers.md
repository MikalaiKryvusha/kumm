# Run report · a master teaches above 100, before and after the repair

> **Created:** 2026-12-24 08:36 +03:00 +03:00 Minsk · seat lua046e read it, seat game045c held the game
> **Parent:** [bug 288](../../bugs/288_DONE_komp_teachers_above_100.md) · pack 0.4.6
> **Status:** passes, 24 December 2026 09:18: without the repair the lesson at 110 is refused, with it she teaches, below 100 both starts are the same

## Work

Six masters taught only up to 100 because Traveling NPCs Carry Torches brings their old records along. The step `teachers` of the composer writes 255 into byte 9 of the field AIDT, one byte in each of six records of the Bashed Patch. Tested with one of the six, Alawen, Marksman.

## Contour

Full RU 0.4.5, candidate c7, game 1.512.105.0, hidden desktop, one save, the hero stands by the water at the Memorial Cave. `before`: the installed Bashed Patch. `after`: the same file with the six bytes. The installed file came back and was compared.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-24 08:03 +03:00 | `python -B -X utf8 testcases/tools/komp_teacher.py guest kumm-mods045` | nobody could be spoken to, the window of a new quest held the world |
| 2 | 2026-12-24 08:16 to 08:22 +03:00 | the same | the talk opened, the stand looked for the lesson among the answers |
| 3 | 2026-12-24 08:29 to 08:35 +03:00 | the same | starts before_0829 and after_0829, the window of the lesson opened three times |
| 4 | 2026-12-24 09:18 to 09:19 +03:00 | `python -B -X utf8 testcases/tools/komp_teacher.py open .work/mods045/runs/r10d before` in the open game r10d of game045c, in Leyawiin, the installed Bashed Patch without the six bytes | RESULT before nothing failed |

## Checks

Hygiene: `test_teachers.py` of the composer, all 21 masters stand at 255 at the end of the load order in every Full variant, red on 0.4.4 with these six.
Functional run: the hero talks to Alawen, asks for a lesson and presses the button of the window, the skill is read from the game, the stills are looked at.

| Case | Before | After | Status |
|---|---|---|---|
| T1 the lesson opens at Marksman 110 | the window opens and refuses: «Этот человек не сможет помочь тебе тренироваться дальше.», no price and no button, 0 of 5 lessons of this level taken | the window is open, trainer «Мастер», hero «Мастер», price 1100, the button is live | pass, the control is refused, seen |
| T2 one lesson | 110 stays 110, the gold stays 60,086 | 110 to 111 | pass |
| T3 neighbour, a lesson below 100 | price 710, 71 to 72, both times, run 2 and run 4 | price 720, 72 to 73, lessons of this level 1 of 5 | pass in both |

The price is ten times the skill, so the stills themselves say what the skill was before the lesson.

## Found

- No fault of the repair.
- Three faults of the stand, all repaired, [NOT-TESTED] in that form: Alawen walked away while the hero turned to her, five presses of six went into the air, so she is held now. The gain was counted from the number the stand had set and not from the one in the game, the things of this hero add 11, so T3 was printed as FAIL. The numbers of the window come from `VTrainingMenuViewModel.Properties`.
- `komp_teacher.py open <run folder> before` does the same lessons in a game that stands open. Run 4 has shown both repairs of the stand at work: the held Alawen answers the first press, and the gain is counted from the number in the game.

## Traces

`.work/teacher/before_0829.out`, `after_0829.out`, the stills in `.work/teacher/runs/`, until 0.4.6 is out. [The lesson at 110](2026-12-24_komp046_teachers.webp), [without and with the repair](2026-12-24_komp046_teachers_before_after.webp).

## Verdict

pass: the pack without the repair refuses the lesson at 110, the repaired one gives it, the lesson below 100 is the same in both. One master of six was asked, the other five differ by the same byte alone, the files say so.
