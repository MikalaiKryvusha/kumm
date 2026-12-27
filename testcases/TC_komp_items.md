# Test cases — a weapon and an armour get their own number at birth

**Created:** 2026-12-24 22:07 +03:00 Minsk · seat `quality047` · **Under test:** KrinikOblivionItemManager, branch `feature/item-quality` of both Oblivion repositories
**Test basis:** [plan 184](../../OblivionRemastered/plans/184_epic183_phase1_number.md), [epic 183](../../OblivionRemastered/plans/183_EPIC_item_quality.md) · the curve and the scale in [idea 37](../ideas/oblivion/37_item_level_and_quality.md) · the rule of the level, Unliminium 3.6
**Offline part:** [komp_items183.py](tools/komp_items183.py), the module on the game's own code. It proves the throw, the piles, the copies and the refusal of a foreign byte. It proves nothing about the save and nothing about Unreal.

**Dimensions covered:** kind of thing (weapon, armour, other) · count of a row (1, several) · holder (chest, shop, person, creature) · way (taken, sold, bought back, stolen, laid down, worn, repaired, enchanted) · life (save, cold start, refill). **Left out on purpose:** things given by name and things laid by hand, phase 4 · arrows, clothes and jewels · Fixed Vanilla, it does not get the module.

**Stand.** A run of `game046l` on a disposable hero, a copy of a save. Chests the save has not opened yet. The module writes one line for each birth into `KrinikOblivionItemManager.log` beside itself: form, holder, level, step. The inventory is read from outside by `komp_items_live.py`: form, count, number.

## Version 0.7.0 decisions, 27 December 2026

[Interview 071](../interviews/interview_071_komp_next_steps.md), answers 4–7, supersedes earlier tentative exclusions. These are future gameplay cases. Measurements on numbered probe items do not satisfy them.

| Case | Action and acceptance | Status |
|---|---|---|
| I4 | Roll an ordinary weapon and armour on a creature, in a chest, at a smith, on a rack and as a reward. Each new instance gets one persistent quality. Selling, retrieving and reloading do not reroll. A scripted reference alone does not determine eligibility. | pending |
| I4S | Load a strictly authored story object. No random quality roll. An approved lore value, good or bad, remains fixed. No invented fixed values if none were approved. Verify quest recognition and the agreed reward upgrades. | pending |
| I5 | For a level 40 hero draw 50 for the chest, then 0 and 99 for two finds. Expect chest level 25 and item levels 1 and 31. Item quality is independent. A failed transfer and retry must not reroll the chest or a find. | pending |
| I5L | Record Luck with the observations. No unapproved coefficient or change to the 80/20 mechanic. Agree the Luck interaction and its graphs separately before implementation. | pending owner discussion |
| I6 | Compare normal steel swords of levels 5 and 30 with equal wear on the same enemy. Damage is equal. Vary quality alone as a positive control. | pending |
| I7 | Upgrade an accumulated save with an enchanted sword, worn armour and a previously owned item in a chest. All remain normal with their wear, enchantment, weight, damage and location. A failed first load, retry and cold restart cannot convert them into new finds. | pending |

## The measurement before the module

The probe, not a module. Each row twice, in the second pass in the opposite order. The machine is quiet, the game stands in front, house rule 7.

| # | Case | Expected | Status |
|---|---|---|---|
| M1 smoke | A sword with own fields lies in the row of a chest, the hero takes it for the first time | without the repair at 6616AF5 its fields are blank, with it they are its own | |
| M2 | 1000 swords with own fields in the bag, standing still for 30 s | the walk 6647F90 takes less than 0.1 ms a frame with the bit taken away. **If not, the way is not taken** | |
| M3 control | The same with the bit set | clearly dearer, else M2 measured nothing | |
| M4 | 1000 and 10 000 made records of weapons | time of a load, memory, longest frame at the birth, pause of the garbage collection of Unreal, beside the same place without them | |

Offline, 24 December 2026 22:24, [komp_item_walk.py](tools/komp_item_walk.py): the walk alone takes 22 100 steps for 1000 swords of one kind with the bit taken away and 7 079 100 with it. It says nothing about the time of a frame.

## A game without the module

His word of 22:19, «чтобы не стала для нас головной болью». One sword of quality out of a pile, four numbers after each step: rows in the bag, level, quality, damage. By `care047`, one command, it stays as a guard.

| # | Case | Expected | Status |
|---|---|---|---|
| P1 smoke | Chest, bag, sale and back, ground and back, altar, save · a run **without the module**, load, save · a run with it, load | without the module an ordinary sword, nothing is missing. With it level and quality are back. **If not, stop: the way falls** | |
| P2 | The same without the whole pack, its plugins gone too | an ordinary sword, the save loads. With the pack back it stays ordinary | |
| P3 | The plugin of the pack stands above a foreign plugin that changes the same sword | the module enters the script at the start, the fields stay | |
| P4 | A bag with three ordinary swords, one of quality I and two of quality II, save, load | three rows again with 3, 1 and 2, no thing more or less | |
| P5 | A sword of quality on a quick key and one in the hand, save, cold start | both on their places | |
| P6 | Ten records of quality are in the game, then another save is loaded without leaving it, one with a thing the hero has enchanted himself | that thing has its name, numbers and looks, the swords of quality of the loaded save have theirs, also their looks, no two objects share a number. In the Unreal part of the next save the rows `Enchant_` are as many as records in memory, none of the save before | |
| P7 | A sword of quality is laid into a chest, the hero goes far away and comes back, then save and cold start | the sword lies there with its level and quality, both times | |

## Offline

| # | Case | Expected | Status |
|---|---|---|---|
| S1 | The module on the known file, then on files with one altered byte at each of its places | connected once, refused each time, not a byte changed after a refusal | |
| S2 | A row with one sword | one entry, count 1, number of the list kept, the number is valid | |
| S3 | A row with three swords | three lists of count 1, three numbers, each with the number of the list | |
| S4 | A row with gold, a potion, arrows, a shirt | the same bytes as without the module | |
| S5 | 100 000 throws of the step | each step within 0.3 points of 22.53, 19.21, 11.91, 5.36, 1.76, 0.50 | |
| S6 | Level of a parent of 1, 40, 300, 32767, all 100 faces | ⌈parent × face / 80⌉, at least 1, at most 32767 | |
| S7 | Copies of the list for a chest and for the ground and back | the number is the same | |
| S8 control | The module with the throw switched off, with the split switched off, with the number written into a potion too | S2, S3, S4 turn red | |

## In the game, the number

| # | Case | Expected | Status |
|---|---|---|---|
| N1 smoke | Start with the module, load the hero, open a chest with a list of weapons | the log says «on» and names each weapon and armour once, the reader sees the same numbers in the chest | |
| N2 smoke | Take a weapon out of it, save, close the game, start, load | the same number, no new birth for this chest in the log | |
| N3 smoke | Sell this weapon, save, load, buy it back | the same number, one weapon | |
| N4 | Lay it on the ground, save, cold start, pick it up | the same number | |
| N5 | A bandit of a list: read his things, kill him, take them | the numbers of the living are those of the dead | |
| N6 | Wear it, blunt it in a fight, repair it with a hammer and at a smith | the same number | |
| N7 | Two swords of one kind with different numbers in the bag | one row «2» as without the module, taking and selling one leaves one | |
| N8 | Three days later the chest and the shop are filled anew | old things gone, new ones with new numbers, not more things than the stock list gives | |
| N9 control | The same chest from the same save without the module | things without a number, the same names and values on the page | |

**Neighbours,** the same run: the soul gems of the bag keep their charge and their wear · a torch burns down and is put away · stealing marks a thing as stolen · a companion gets and gives a weapon · the quick keys.

## Quality and enchantment on one thing

His word of 24 December 2026 22:08, epic 183, acceptance 4. After each case all of it is read: quality, level, enchantment, name with the sign once.

| # | Case | Expected | Status |
|---|---|---|---|
| Q1 | A sword of quality II and level 7 is enchanted at the altar, a second one of quality II and level 12 stays in the bag | the first has II, 7, the enchantment and the sign behind its new name. The second is unchanged and not enchanted | |
| Q2 | A weapon that comes enchanted out of a chest | its enchantment works, it has a quality, damage, weight and price follow it | |
| Q3 | A sigil stone on an armour of quality −I | as Q1 | |
| Q4 | The enchanted sword of Q1 is used up and recharged by a gem and by a mage | the charge goes up to the maximum of the enchantment, quality and level stay | |
| Q5 | A staff out of a chest | it shoots, its charge is that of its kind, the quality stands in the card | |
| Q6 | The sword of Q1 is blunted, repaired by hand and by a smith | full health of its kind, the rest as before | |
| Q7 | The sword of Q1 is sold, the game saved, closed and started, then it is bought back | the same thing | |
| Q8 | The name in the field of the altar is left as it is, with its sign | the sign stands once | |
| Q9 | The probe raises a sword from quality I to II | the record is another one, level and properties stay | |

## A thousand things

| # | Case | Expected | Status |
|---|---|---|---|
| K1 | 1000 swords of different level and quality in the bag, in a chest at home and at a trader, save, cold start | the lists are equal. Weight of the save, time of the load and of a frame before and after are written down | |

## In the game, the record, probe only

| # | Case | Expected | Status |
|---|---|---|---|
| R1 smoke | The probe build: a chest gives a plain steel weapon of a step other than normal | damage, weight and price by the table of idea 37, the numeral behind the name, the model is drawn in the hand | |
| R2 smoke | Save, close, start, load | the same thing with its numbers, name and model. **If not, stop: the design of phase 2 falls** | |
| R3 control | The probe without folding | after the cold start the thing is gone or doubled | |
| R4 | Twenty chests | no pair of kind and step has two records | |
