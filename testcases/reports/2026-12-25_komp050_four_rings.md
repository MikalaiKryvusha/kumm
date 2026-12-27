# Test run report: four rings of our own, KrinikOblivionFourRings 1.0.0

**Created:** 2026-12-25 18:46 +03:00 +03:00 · **Run by:** the third coordinator of 0.5.0, Claude Opus 5.6 · **Version/build:** builds 1 to 3 of the module, Full RU 0.5.0, trial pack t9_chosen of Codex, catalogue 30a13062dfd5, 1.512.105.0

## Work

The cases of [TC_komp_rings.md](../TC_komp_rings.md), against [epic 82](../../plans/82_EPIC_native_four_rings.md). The rule under test: two rings on each hand, every one with its mark, its effect and its model, a fifth is refused.

## Contour

The installed game through Play on the hidden desktop, the machine lock as kumm-rings, the saves of the player taken aside and compared, «verified 64». `komp_rings.py pack on` takes Unlimited Rings Redux, its scripts and the old guard out and puts the module in, `pack bare` leaves every module of rings out, `pack off` brings all seven files back, each compared. The hero of `overlay_clean` at the lake Rumare, his bag emptied. Five enchanted rings by `player.additem`: 00091AC7 willpower 10, 00091AC4 intelligence 10, 00091ACC speed 8, 00091ACA agility 10, 00091AC1 strength 10. All other actions are the click on the row of the bag. Read each time: the marks in the memory of the core from outside, eight numbers of the hero, every model of a ring on his body, on his own arms and on the figure of the bag.

## Runs

- 2026-12-25 18:23 `python -B -X utf8 testcases/tools/komp_rings.py pack on`, `… open r1`, build 1: the module refused to start, so r1 is the control C0 without any module
- 2026-12-25 18:30 `… open r2`, build 2
- 2026-12-25 18:37 `… open r3 .work/rings050/saves/r2`, build 2, a new start with the save of r2
- 2026-12-25 18:41 `… open r4 .work/rings050/saves/r2`, build 3, a new start with the same save
- 2026-12-25 18:46 `… pack bare`, `… open r5 .work/rings050/saves/r2`, no module of rings, no Redux
- 2026-12-25 18:49 `… pack off`, `… open r6`: the game hung at the title, [bug 309](../../bugs/309_DONE_komp_start_hang_sync_map.md). 18:56 `… open r6b`, the pack with Redux, four rings put on and saved
- 2026-12-25 19:08 `… quiet r9`, build 3, C14, no overlay
- 2026-12-25 18:58 `… pack on`, `… open r7 .work/rings050/saves/r6b`, build 3 with the save of the old mod

![Four rings on the figure of the bag, r2](2026_12_25_komp050_four_rings.webp)

## Checks

Hygiene: `test_rules.cpp` ALL PASS, `komp_rings_places.py` 8 places, 0 wrong, `test_four_rings.py` 6 of 6, `test_build.py` 30 cases, two red, repaired, those two and two neighbours green again.
Functional run: the hero in the running game, what stood in his bag, on the screen, in the memory of the engine and on his fingers was read. Stills looked at: `r2/fifth.webp`, `r2/refusal_0.webp`, `r4/real_l.webp`, `r4/real_r.webp`.

- pass · C0, one ring, two, three: right, left, the third takes the right one off with its effect. The models of the game lie then, see Found.
- pass · C1: four marks, two on each hand, four effects, four models on index and middle finger of both hands.
- pass · C2: taken off one by one after a load, each time the mark, the effect and the model of that ring alone go, at the end all numbers are the first ones again.
- pass · C3 from the bag, four times: refused, the four stay, strength never moved, «Можно надеть только четыре кольца.» stands on the screen for about two seconds. By a quick key: not run.
- pass · C4: the emerald off, the refused ring goes on the finger that is free.
- pass · C5: base plus the ring at every step.
- pass · C9: iron gauntlets hide all four on the hands and on the figure, without them all four are back.
- pass · C10: a new start with the save, four marks, four effects, the same fingers. The same after a quick load inside of one start.
- pass · C6, equal to the game: of two rings of one record the second is not put on, neither with the module nor without.
- pass · C11: the old mod had marked all four right, «an old save: 2 rings to the other hand, 0 beyond four taken off», four effects, four models, the fifth refused.
- pass · C12: without the module the save loads, four marks and four effects stay, the game shows one ring, on the wrong hand, and all of them can be taken off.
- pass for the module · C14: a hero of the player in the Imperial Dungeon, his save has the achievements on. Started without a single command of the console, a helmet off and on, saved: the mark is on.
- no control for C14 · the mark also stayed on behind `player.additem` through the remote and behind `ObvConsole set RingEquipCounter`, the very call of the old mod, each followed by a save. So nobody has seen yet what switches it off.
- pass · C8 in part: from behind, from his own eyes, on the figure, after two changes of the view, with raised fists. A sword and a spell: not run.

## Found

- Build 1 never started. The bytes and lengths of the seven places were lists inside of a call and gone when the loader read them. They have a table of their own now. The control of the game file by `komp_rings_places.py` could not see it, it reads the source.
- Three faults of the game with its own two rings, [research 82](../../researches/82_native_four_rings.md): the model on the wrong hand after a third ring, no model at all after one goes off, no rings on the hero's own arms after a change of the view. The module cures all three, the last one since build 3.
- `test_build.py` had a case red before this work: the repair of OblivionPerfFix reaches Fixed Vanilla too and the case did not say so.

- The body side of the module took 13.2 ms once in a load and 25 ms for 134 calls in that minute, the core side 28 us for 3 calls. The large one is behind the loading screen, where the models are read. What a ring costs in the open bag has not been taken out.
- The stand took the settings of the player along with his saves in run r8, and the stop of that task ended its guard too. `komp_saves_back.py` brought all 64 files back, each compared. The choice of saves is repaired, and a run with a guard is ended by its own `close` alone.

## Traces

`.work/rings050/runs/r1` to `r4` with stills, `.work/rings050/runs/*.txt`, `.work/rings050/saves/r2`, `.work/rings050/test_build.log`, `test_build2.log`.

## Verdict

partial: the core of the feature passes. Open are C7, C13, C15 as a measured scene, the quick key of C3, the sword and the spell of C8.
