# Test cases — the bugs of 0.7.0, phase 1

**Created:** 2027-01-02 18:25 +03:00 · **Under test:** the rows of [plan 191](../../OblivionRemastered/plans/191_epic190_phase1_bugs.md) · **Build:** named in the report of each run, the first one is e1
**Test basis:** the tickets of the milestone Mod Pack 0.7.0, each one says what a player sees and what should happen · the documents in bugs/ and ideas/oblivion/ named beside each case

## 1. Goal vector

Avoid: a fault of the list comes back or is declared dead without anybody having looked. A repair keeps the feature, house rule 59, so every case asks for both: the fault is gone and the thing still works.

## 2. Requirements under test

| # | Requirement | Fit criterion |
|---|---|---|
| R1 | WHILE the hero stands on lying snow under the open sky, the pack shall show breath before him, people and horses within 12 m | log of the module, breath above 0 in each of three places · a still of each |
| R2 | WHILE the hero stands on grass, under a roof or in a world of Oblivion, the pack shall show none | breath 0 within ten seconds behind the last step on snow |
| R3 | WHEN a text names a level, an attribute or a thing, it shall name the one the script uses | komp_text_numbers.py and komp_key_twins.py, 0 differences in eight variants |
| R4 | WHEN a save is loaded, the game shall reach play | 40 of 40 under load, in both editions |
| R5 | WHEN a frame lasts over 700 ms on the way, the witness shall write the stack of every thread | one file for each such frame, none for a loading screen |
| R6 | WHEN a spell hits a living creature, the creature shall stay visible | 60 frames a second, no frame without it in ten casts |

## 3. Coverage

| Dimension | Covered | Left out, with the risk |
|---|---|---|
| ground | snow in the mountains, snow in a town, snow and grass side by side, stone with snow round it | ice, low: no path leads over it |
| weather | clear, snowfall, fog | thunderstorm, low: it asks the same question |
| who breathes | hero on foot, hero mounted, a guard, a horse | animals, by design, the module chooses people and horses |
| edition and language | Full RU for the looks, Full EN for 49 and 59, Fixed RU and EN for 60 and the loads | every voice variant, the files do not touch voices |
| loads | quick loads in a row, a cold start, a load behind a journey | a slow disk, named: issue 7 of 0.4.2 was there |

## 4. Cases

Without the game, by the files and the offline tests:

| # | Case | Technique | Status |
|---|---|---|---|
| F1 | recipe070 with no row → d70 byte for byte, 9feadbe9aa3f | control | pass, 2 January 2027 18:30, e0, eight variants, .work/coord80/e0.log |
| F2 | recipe070 with an unknown row → refused, nothing written | error guess | pass, 2 January 2027 18:29, «no such row» |
| F3 | Journal of Sanguine, stage 10, RU, both editions → «8-го уровня», and no other row of the table differs | boundary | pass, help81, d71 and d72, all variants |
| F4 | The altar with 0, 2, 3 and 4 essences, chaos and swiftness, two languages, 32 presses of the compiled script → each names its own attribute and its own essence | decision table | pass, help81, 32 combinations of each language and voice |
| F5 | The clock passes midnight of 7 January between the arrival and the look → no window | boundary | pass, help81, one stale call becomes none |
| F6 | Every relative link of every .md in eight variants → a file of the same variant | all pairs | pass, help81, 0 broken links in eight variants |
| F7 | The breath module on a stand: snow, grass, snow again, roof, dead body, mount, pause, load → breath and none as R1 and R2 say, no question outside its pulse | state | pass, 17 of 17, test_breath.lua |
| F8 | The witness on a stand: a frame of 699 ms, of 701 ms, a loading screen → none, one, none | boundary | [NOT-TESTED] |

In the game, `SEAT=coordNN trial.sh`, the disposable hero:

| # | Case | Ticket | Status |
|---|---|---|---|
| G1 | The lodge west of Bruma, clear weather, noon, ten seconds → breath before the hero and a horse. Down to the green grass → none | 54 | [NOT-TESTED] |
| G2 | Cloud Ruler Temple, a guard beside the hero, clear weather → both breathe. Into the hall → none | 54 | partial, 2 January 20:02, hero and horse at the gate by night and day, [report](reports/2027-01-02_coord81.md#snow), a guard is left |
| G3 | Full EN, the list of loads with a hero «Криник» → the heading shows the name, a Latin one looks as before | 49 | [NOT-TESTED] |
| G4 | The altar of essence, three essences of chaos → «(Удача +1)», luck is higher by one, three essences are gone | 59 | partial, 2 January 20:40, luck 50, 51, 52 by two gifts, three essences gone each time, [report](reports/2027-01-02_coord82.md#altar). The line «(Удача +1)» was gone before the picture, left |
| G5 | Soul Trap at a rat, a wolf, a bandit, a skeleton and a horse, twice each, filmed at 60 frames → never a frame without the creature | 57 | [NOT-TESTED] |
| G6 | From the pier of Anvil, aim at the door of the inn, step away, aim again → the name of the inn both times | 46 | [NOT-TESTED] |
| G7 | GetTimeSeconds before and behind a door, then a stagger, a door, a swing and a block → the swing is cancelled | idea 50 | [NOT-TESTED] |
| G8 | Fixed Vanilla, 40 quick loads with 12 of 16 processor threads busy → 40 of 40 | 58 | [NOT-TESTED] |
| G9 | First person, bow on the back, before and behind a talk → no shadow of bow and quiver alone | 312 | [NOT-TESTED] |
| G10 | The class editor in Russian, Sneak, Light Armor, Block, Heavy Armor → Russian texts with highlights | 254 | [NOT-TESTED] |
| G11 | A gate the game closes by itself behind a victory, the hero walks in → the world behind it or a refusal, no crash | 170 | [NOT-TESTED] |

## 5. Control cases

| # | Control → expected | Status |
|---|---|---|
| K1 | G1 on d70 → no breath in clear weather, the fault is there | [NOT-TESTED] |
| K2 | F4 on the script of d70 → the speed text for luck, red | pass, red on d70, .work/help81/red.log |
| K3 | G3 on d70 → an empty heading | seen on 30 December, [issue 49](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/49) |
| K4 | The witness switched off → no file, and the cost of the frame is the same | [NOT-TESTED] |

## 6. Exit

Stop when every case has a status and every row of plan 191 has an end. A new fault found on the way gets its row there first, and its case here.
