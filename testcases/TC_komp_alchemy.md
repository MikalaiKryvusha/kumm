# TC · What a brew and a level of Alchemy cost today, before the first skill of 0.4.7

> **Created:** 2026-12-24 18:30 +03:00 Minsk · seat build046j
> **Parent:** [epic 176](../../OblivionRemastered/plans/176_EPIC_skills_without_end.md), chapter Alchemy · [research 201](../../OblivionRemastered/researches/201_skills_beyond_100.md)
> **Status:** the wrappers of plan 185 pass beside the code of the game, no game needed, 22:47 · A1 and A5 pass, A4 and A6 in part, 24 December 2026 18:59 and 19:26, [report](reports/2026-12-24_komp_further166.md) · B1, B2 and B4 pass, 22:14, [report](reports/2026-12-24_komp_alchemy_reading.md). Open: A2, the brew A3, no point at 100 in A4, the load of A6, B3, B5. The cases C wait for the module
> **Outbound:** reader `testcases/tools/komp_skill_points.py`, it reads from outside and writes nothing. The report goes to `testcases/reports/`

**Goal:** Achieve. Nikolai decides about the experience of brewing with numbers the running game has confirmed.
**Basis:** the code of the game, 1.512.105.0: price of a level 68A2CF0, experience 660D4C0, one brew 67A0A40, the script of SimpleUncappedSkills.esp.
**Dimensions covered:** all 21 prices of one hero, major and minor, inside and outside of the specialization · one brew of two herbs at Alchemy 50 · the way over 100 for Alchemy and for Blade.
**Left out on purpose:** three and four herbs, the game makes no difference by the code · the perk of two bottles, it throws a die, step 3 of the code has one reader · Fixed Vanilla, it has other settings.

## The five numbers of the price

| Setting | Address in the code | Game file | Full | From |
|---|---|---|---|---|
| `fSkillUseFactor` | 8FB5928 | 1.0 | 0.33 | Skill Leveling Curvature Increased.esp |
| `fSkillUseExp` | 8FB5918 | 1.0 | 1.7 | the same |
| `fSkillUseSpecMult`, skill of the specialization of the class | 8FB4EB8 | 0.75 | 0.75 | the game file, no plugin |
| `fSkillUseMajorMult`, major skill | 8FB4EC8 | 0.75 | 0.75 | the game file, no plugin |
| `fSkillUseMinorMult`, any other skill | 8FB4ED8 | 1.25 | 0.875 | AltarESPMain.esp |

## Expected at Alchemy 50, one brew of two herbs, 5 points

| The hero | By the code: price · share of a brew | By the old reading: price · share |
|---|---|---|
| minor, outside of the specialization, x 0.875 | 102.7 · **4.9 %** | 223.2 · 2.2 % |
| minor, a mage, x 0.6563 | 77.1 · **6.5 %** | 167.4 · 3.0 % |
| major, no mage, x 0.75 | 88.1 · **5.7 %** | 191.3 · 2.6 % |
| major, a mage, x 0.5625 | 66.0 · **7.6 %** | 143.5 · 3.5 % |

The table shown to Nikolai had no multiplier at all: 255.1, 2.0 %.

## In the game

```
python -B -X utf8 testcases/tools/komp_skill_points.py                    # all 21
python -B -X utf8 testcases/tools/komp_skill_points.py <pid> Alchemy      # one
```

| Case | Steps | Expected | Status |
|---|---|---|---|
| A1 smoke | any save of Full, the reader without a name | 21 prices are those of the column `code`, none that of `other`, exit 0. The own skills are those of the page of the hero | |
| A2 | `player.setav alchemy 50`, the reader | price as in the table above for this hero | |
| A3 | mortar and two herbs with a common effect, one brew by the button of the menu, the reader before and after | the points grow by 5.00, whether one bottle comes or two | |
| A4 | `player.setav alchemy 100`, wait a second, one brew | the own skill stays 100, +594 stays 0, the points do NOT grow | |
| A5 control | `player.setav blade 100`, wait a second out of a menu | the own skill 99, +594 is 1, the page of the hero says 100 | |
| A6 | `set SkillMaxAlchemy to 32767` in the console, a second, one brew, then save, load, `show SkillMaxAlchemy` | the own skill 99, +594 is 1, the points grow by 5.00. If the number is still 32767 after the load, a save KEEPS the global, and a new value in the plugin does not reach a hero who is on his way | |

**A6, what is known without the game:** a save keeps the number, `komp_save_globals.py <save> SkillMax`. Open is only that the load puts it back, the hour of the game stands in the same list and does come back.

## Before the module: what a potion is today

```
python -B -X utf8 testcases/tools/komp_brew201.py guest <lock name>       # A3, A4, B3, B5 and B6 in one start on the hidden desktop, five minutes
```

The stand passes a window of numbers and finds a wrong strength, double points, one bottle at 100 and a window that stays shut. Queue of game046l.

| Case | Steps | Expected | Status |
|---|---|---|---|
| B1 smoke | a hero loaded, `komp_alchemy_numbers.py` | 22 numbers are those of the files, exit 0 | pass, 24 December 2026 22:14 |
| B2 | the same, the four chances | 0.25, 0.25, 1, 1 | pass |
| B3 | Alchemy 50, the window with the pair of Invisibility, first with nothing worn, then with the ring 092ABB, +10 by an ability of the unofficial patch, then with a robe of RobesUnlocker, +5 by a plain enchantment as from the altar | 164 s · open, 191 if an ability counts · 164 again, +474 is 5 | |
| B4 | `komp_alchemy_model.py check`, then `check broken` | exit 0, then exit 1 | pass, no game needed |
| B5 | Alchemy 50, Luck 50, a journeyman's mortar alone, one brew each of Restore Health and of Invisibility, the still of the window | 12 points for 26 s · 164 s, price 28 for both | |
| B6 | Alchemy 100 without the limit lifted, five brews of Restore Health in one window | ten bottles, 16 for 34 s, price 50, no point | |

## The wrappers before the module, no game needed

```
PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_alchemy_wrappers.py check         # then: check broken, quick
```

The code of the game runs in Unicorn with the wrappers of plan 185 in their places. Left out: the menu on the screen, the speed, a real hero.

| Case | Steps | Expected | Status, 24 December 2026 22:47, [report](reports/2026-12-24_komp_alchemy_wrappers.md) |
|---|---|---|---|
| P1 smoke | Restore Health at 25, 50, 100, 200, 400 and Invisibility at 25, 100, 400, strength and duration both by the law, his answer of 25 December | the numbers of the page he chose by, interview 062 | pass |
| P2, P3 | every effect of a herb at six heroes with other Luck and mortars | the potion of 100 times the law, at 100 with Luck 50 the potion of today | pass |
| P4 | the same | the price in gold goes on above 100 in a straight line | pass |
| P5 | rings of 10, 60, 61, 122, 549 and a skill damaged by 30 | every point counts in strength, duration and price, 40 with a ring of 60 brews as 100 | pass, 25 December 13:24 |
| E1, E2 | one to four herbs at 20, 30, 60, 100, 400 | his points for every bottle, as many bottles paid as given, one bottle without the perk | pass |
| E3 | 6000 throws at 25, 100, 200, 400 | the mean of the chain | pass |
| E4 | the chain at 20 with a ring of 10, at 100 with 10, 61 and 549 | the ring opens the chain, 1.83, 2.51 and 9.05 bottles on the mean | pass, 25 December 13:24 |
| N1, N2 | own skill and the part above 99 in seven pairs | the need goes on above 99, the 20 other skills keep theirs | pass |
| N3 | a level at 50 with a thing of 61, at 100 with 549 | the ring makes no level dearer | pass, 25 December 13:24 |
| W1, W2 | brews from 25 to 100 and on to 130 | 404 and 202 brews of the page within 12 %, then the formula within 25 %, dice are dice | pass, 206 brews of four herbs, 172 beyond, the formula says 168 |
| Q1 | 300 brews above 100, five in a second, `quick` for three and two, twelve runs each | no brew without points | pass at 22:59, the wrapper sets the skill back before a brew. Without that 34 of 300 are lost at five a second and 18, from 12 to 25, at three |

## The module, plan 185, when his answers are here

| Case | Steps | Expected | Status |
|---|---|---|---|
| C1 smoke | Alchemy 100, one brew of B5 | the bottle of today, 16 for 34 s: the law is 1 at 100 | pass, run m1349, 25 December 2026 |
| C2 | the same at 5, 25, 50, 200, 400 | the column of plan 185 for his answer, to the whole number | 50 pass, run m1349. 5 and 25 beside the code of the game alone, 200 and 400 pass, run m1357 |
| C3 the way over 100 | a hero with own 99 and the points one brew short, two brews | +594 is 1, then grows, the page of the hero says 100 and more, the price is that of 100 and no more that of 99 | pass from 101 to 105, 25 December 2026 14:30, [report](reports/2026-12-25_komp_brew_rest.md) |
| C4 an old save | a save made before the module, own Alchemy 100 | after the load 99 + 1, the next brew brings points | pass, 14:28, [report](reports/2026-12-25_komp_brew_rest.md) |
| C5 the chain | the dice of the game set, 200 brews at 24, 25, 100 and 200 | 200 bottles at 24, and the means of plan 185 within three deviations | pass over 60 brews at 101 to 105, 20 at 50 to 54 and 5 below 25, the real dice, [report](reports/2026-12-25_komp_brew_rest.md) |
| C6 experience | brews of one, two, three and four herbs, the bottles counted | 5, and his numbers × bottles, once for a brew | pass for one, two, three and four herbs, [report](reports/2026-12-25_komp_brew_rest.md) |
| C7 a raised skill | B3 again | as he answered | pass: a ring +10, the hood of the druid with its enchantment and its ability, on and off, [report](reports/2026-12-25_komp_brew_rest.md) |
| C8 control | the module taken out | B5 again to the whole number | pass, 14:14, [report](reports/2026-12-25_komp_brew_rest.md) |
| C9 neighbours | an eaten herb, a spell, a repair by the hammer, a blow, the blades above 100, the price of the 20 other skills | as before the module | in part: the prices of the 20 other skills and the blades above 100, [report](reports/2026-12-25_komp_brew_rest.md) |
| C10 back to 0.4.6 | the save of C3 in the pack before | the hero loads, 99 and +594 stand, the bottles of C2 keep their numbers | pass, 14:33: 99 and 6, 13 bottles, [report](reports/2026-12-25_komp_brew_rest.md) |

A1 alone settles the formula, it needs no brew and no press of a key. A6 changes the save it is made in, a named test save is wanted.

**Control:** the column `other` has to differ from the price of the game in every row of A1, else the run proves nothing about the formula.
