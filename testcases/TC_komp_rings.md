# Test cases — four rings, KrinikOblivionFourRings

**Created:** 2026-12-25 · **Under test:** the module of [epic 82](../plans/82_EPIC_native_four_rings.md), pack 0.5.0 · **Stand:** `testcases/tools/komp_rings.py`, a hidden desktop
**Test basis:** Nikolai's words of 21 and 25 December 2026 in epic 82 · the acceptance list of epic 82 · how the game does it with two, [research 82](../researches/82_native_four_rings.md)

## 1. Goal vector

Achieve: the hero wears two rings on each hand, sees all four on four fingers, and the game treats the third and the fourth exactly as it treats the first two.

## 2. Requirements

| # | Requirement | Fit criterion |
|---|---|---|
| R1 | WHILE fewer than two rings are worn, the module shall leave every decision to the game | hand, mark, finger and effects equal the control run without the module |
| R2 | WHEN a third or fourth ring is put on, the hero shall wear it and lose none | marks in the bag: 3, then 4, no more than two on a hand |
| R3 | IF four rings are worn, THEN a fifth shall be refused before anything of it happens | the same four marks, no effect of the fifth starts, one line of text on the screen |
| R4 | The hero shall show every worn ring on a finger of its own, from behind, from his own eyes and as the figure of the bag | the mesh on each finger is the mesh of the form that is worn there |
| R5 | WHEN a ring is taken off, its finger alone shall be empty | the three others keep form, finger and effect |
| R6 | Every worn ring shall act exactly once | the value of the hero = base + the sum of the worn, after each step |
| R7 | WHEN a save is loaded, also in a new start of the game, rings, fingers and effects shall be the same | the four rows of fingers before and after are equal |
| R8 | WHEN a save of 0.4.x with four rings is loaded, the hero shall wear the same four, two on each hand | forms and count equal, marks 2 and 2 |
| R9 | WHERE the module is absent, a save made with it shall load, and the game shall go on with its own two hands | the game stands, rings can be taken off and put on |
| R10 | Nothing shall run in a frame without an event, no command of the old console shall be sent | no tick handler in the source, the mark of the achievements stays on |

## 3. Dimensions

Hand of the record: right 40, left 80, both C0 · number worn: 0, 1, 2, 3, 4, 5th asked · the thing: plain, enchanted by the game, enchanted by the player, of a quest, two of one record, of a plugin · the way: row of the bag, quick key, script · the view: behind, own eyes, figure · gloves on, off · the save: same start, new start, 0.4.x, without the module · other people keep two hands.
Left out: the version for Game Pass, other heroes in one start more than once, rings of mods outside the pack.

## 4. Cases

| # | Kind | Steps | Expected | Status |
|---|---|---|---|---|
| C0 | control | without the module and without Redux: put on 1, 2, 3 plain rings, look, save, load | hands by the record, the third replaces one, after the load one ring at most is seen [guess from the code] | pass, 18:25, r1. Three faults of the game with two rings, research 82 |
| C1 | smoke | with the module: put on four rings from the bag | four marks, four models on four fingers, still of both hands | pass, 18:33, r2 |
| C2 | smoke | take them off one after the other | after each step the finger and the mark of that ring alone are gone | pass, 18:39, r3, after a load |
| C3 | boundary | ask for a fifth from the bag, then by a quick key, five times in a row | refused each time, a sentence on the screen, the same four | pass from the bag, r2, r7, t9a · by a quick key 19:36, t9a, a wrong sentence, bug 310, with build 4 pass, 19:52, n1 |
| C4 | boundary | take one of the four off, ask for the fifth again | worn, on the finger that is free | pass, 18:35, r2 |
| C5 | effects | four rings with known magnitudes, each step read by `player.getav` | base + sum at every step, base at the end | pass, r2, r3 |
| C6 | pair | two rings of one record, plain and enchanted | as in C0 with two, both counted | pass, equal to the game: neither with the module nor without is the second one put on, r3, r5 |
| C7 | quest | a ring that a quest holds on: put on, take off while held | the game's own answer | pass, 19:45, t9a: the lock takes the place of one ring of its hand, the click does not take it off, the script does |
| C8 | look | four rings seen from behind, own eyes, figure of the bag, sword in hand, a spell | each on its finger, none in the air | pass: behind, own eyes, figure, fists, r4 · sword and spell, 19:38 and 19:41, t9a |
| C9 | gloves | gauntlets on and off | all four hidden and back as the game hides two | pass, 18:41, r3 |
| C10 | save | four rings, quicksave, load, then a new start | same forms, fingers, effects | pass, 18:38, new start r3, r4, quick load r4 |
| C11 | old save | the save of 0.4.6 with four rings, a copy | R8, the bag has no leftover of Redux | pass, 19:00, r7: the old mod marks all four right, two go to the left hand, four effects, four fingers |
| C12 | absent | the save of C10 without the module | R9 | pass, 18:48, r5: four marks and effects stay, one ring is seen, all can be taken off |
| C13 | neighbours | shield, torch, amulet, a robe on and off, another person puts on rings | as before | pass, 19:41 to 19:46, t9a, the other person wears two of four |
| C14 | achievements | C1 to C3 and a save without one console command | `ach2.py` says the mark is on | pass, 19:10, r9, without rings · with four rings 19:51, n1 · control: one line typed into the game's console turns the mark off, 20:04, n1 |
| C15 | cost | the handlers of the module over C1 to C10 | count, sum and worst call in the log, nothing while nothing changes | read, t9a and n1: core 116 us at the worst, body 5 to 10 ms in the frame of a new model, the game's own making of it inside · no scene of its own |
| C16 | neighbours | the Ring of Disrobing 00081E68, a ring that covers the whole body, as the fourth | its script strips the hero, the ring stays alone, everything can be put on again | pass, 19:53, n1 |
