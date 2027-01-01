# Test cases — quick loads in a row, an old pair leaves the protection to the new one

**Created:** 1 January 2027 · **Under test:** the repair of [bug 340](../bugs/340_komp_ninth_quick_load.md) in Full 0.6.0 · **Build:** named in the report of the run
**Test basis:** KRINIK, 1 January 2027, 22:09, [a check, and no protection taken off too early](../PROJECT_HISTORY.md#plan-before-code) · the plan in bug 340, criteria 1 to 4 · the reading of the executable, [the protection of a paired actor](../researches/oblivion/quick_load_crash_340.md#the-protection-of-a-paired-actor)
**Sources of the guards of OblivionPerfFix beside it:** the table of help67, 44 places that look for an empty actor, .work/ft_creature_generator/_work/help67/testcases/TC_komp_quick_load.md

## 1. Goal vector

Avoid: a pair that is in use names an actor the garbage pass may take. The player loads as often as he likes, and every thing of the world stands once, opens and is solid as before.

## 2. Requirements under test

| # | Requirement | Fit criterion |
|---|---|---|
| R1 | WHEN an old pair goes back into the store and another pair holds its actor, the pack shall leave RootSet on the actor | commands for an actor without RootSet · KrinikPairProbe, `unprotected` · 0 in ten loads, above 0 without the repair |
| R2 | WHEN the last pair of an actor goes back, the pack shall let the game take RootSet off | the offline fixture, and private memory behind fifty loads · within 1 GB of the same series without the repair |
| R3 | WHILE the hero loads the same save, the game shall reach play | loads in a row · series5.sh without the probe · 50 of 50, twice |
| R4 | IF the code of the game is not the known one, THEN the pack shall change nothing and say so in its log | the fixture with a spoiled byte · the table of the store unchanged |

## 3. Coverage

| Dimension | Covered | Left out, with the risk |
|---|---|---|
| order of old and new pair | new before old, old before new, the same pair twice | two new pairs on one actor: none of the thirteen callers makes one, low |
| what goes back | a placed thing, a made thing, a pair with the sign to destroy | none, a window of the menu is F4 |
| place | the inn and its yard, an interior by a door, a journey, a gate of Oblivion | the whole world: the code is one for all cells |
| edition | Full RU, one start of Full EN | Fixed Vanilla: it starts without OBSE and does not get the repair, named in the notes of bug 340 |

## 4. Cases

Statuses: pass, fail, blocked, skipped, not run.

| # | Level | Case | Expected | Status |
|---|---|---|---|---|
| Q1 | smoke | Full RU with the repair, the quick save at the inn loaded once | play, the door of the inn opens, Agni answers | not run |
| Q2 | smoke | ten loads with the repair and the probe | `unprotected` 0 behind every load | not run |
| Q3 | control | the same ten without the repair | `taken` and `unprotected` above 0 | not run |
| Q4 | main | fifty loads without the probe, twice, every mod in | `all 50 loads passed` in both | not run |
| Q5 | neighbour | behind Q4: a thing off a table, the door in and out, the yard | every thing once, solid, the inventory counts | not run |
| Q6 | neighbour | a journey to another region and back to the inn | no hole, no double, nothing hangs in the air | not run |
| Q7 | neighbour | the hero dies, the last save is loaded | control and speed as before, no second body | not run |
| Q8 | neighbour | through a gate of Oblivion and back, then the save in front of it | one gate, its door works both ways | not run |
| Q9 | cost | a measured lap with the repair and without | no more hitches, no more frames over 50 ms | not run |
| Q10 | edition | Full EN, the save at the inn, ten loads | play, the words of the plugin in its log | not run |
| F1 | offline | new pair before the old one goes back | the old pair forgets the actor, the flag stays | not run |
| F2 | offline | the only pair goes back | the game's own code runs as before, the flag goes | not run |
| F3 | offline | the component names another pair with another actor | as F2 | not run |
| F4 | offline | pair in use, pair with a thing, pair without an actor, a window of the menu in place of an actor, actor without a component | nothing is read behind the first look, the game's code runs | not run |
| F5 | offline | one spoiled byte at each known place | nothing changed, the log names the place | not run |

## 5. Exit

F1 to F5 and Q1 to Q5 pass, Q6 to Q10 pass once. One failed case sends the repair back to the plan. A clean series without R1 proves nothing: a delay of a few microseconds hides the fault, 75 loads held with a counter beside the game.
