# Test cases · staves at the altar and in the loot

> **Created:** 2026-12-23 22:12 +03:00 Minsk · by the seat main050b
> **Parent:** `researches/NEW_staves.md` of `feature/staves` · the altars in [TC_komp_altars](TC_komp_altars.md) · [card 5842](../ideas/oblivion/nexus-5842.md)
> **Status:** [NOT-TESTED in the game]. Section A passes without the game
> **Outbound:** [stand](tools/komp_staves.py)

**Basis.** [OWNER] 23 December 2026 Minsk · 21:16 «Хочется взять, чтобы дать игрокам возможность свои посохи зачаровывать» · 21:24 «зачарование мы делаем свое, да» · 22:08 «незачарованные посохи должны стать частью случайного лута, который может быть найден в контейнерах, и в некоторых врагах-магах, шачанах».

**All three ranges have to work.** [OWNER] 23 December 2026 Minsk · 23:28 «посох На касание - он болты не кидает хоть, верно? им нужно каснуться врага, да?» · «а На себя - кастует на самого героя, верно?» · 23:29 «должны работать все три типа посохов». So a range that does nothing is repaired, it does not leave the module.

**Dimensions.** The thing: staff, sword, bow, armour, clothes · the source of the magic: soul gem, sigil stone · the range: target, touch, self · time: at once, after a restart, without the module. Left out: every single one of the 13 models.

## A · Without the game, 23 December 2026

| # | Case | Expected | Status |
|---|---|---|---|
| A1 smoke | The kind of seven things at the altar | a staff 1, the others as the game | pass |
| A2 | The sigil stone, three effects | a staff 1 and «target» where the effect allows it, the others as the game | pass |
| A3 | 216 openings of the page of an effect | the button for spells and staves, a new effect of a staff at the target | pass |
| A4 | 896 answers whether an effect fits | a staff by our rule, the others as the game | pass |
| A5 failure | One altered byte in any place | the module stays off, nothing changes | pass, 204 bytes |

## B · In the game, one run and a restart

| # | Case | Expected | Status |
|---|---|---|---|
| B1 smoke | A blank staff, a grand gem, Fire Damage on the target, create | the staff stands in the list, the words say «target», it lies in the pockets under its new name | pass, t2 |
| B2 smoke | Take it into the hand and cast at a target at 600 units | a ball of fire flies, the target loses what the page said, the staff loses the charge of one use | pass, [t3](reports/2026-12-24_komp045_t3.md): 53 points for 2 s take 70, as a staff of the game would. The charge was not read |
| B3 smoke | Save, quit, start, load | the enchantment is still there and casts | pass, [t3](reports/2026-12-24_komp045_t3.md) |
| B4 | The same save without the module | the staff still has its enchantment | pass, [t3](reports/2026-12-24_komp045_t3.md), it casts too |
| B5 | The button of the range: touch, self with Shield | the words follow, the cast does what they say: touch needs the enemy within reach and throws nothing, self works on the hero | the button gives target, self and touch, pass, [t3](reports/2026-12-24_komp045_t3.md): touch 83 of 84 at 90 units and nothing at 600, self 23 points of Strength |
| B6 | Paralysis and Charm on a staff | they stand in the list and work | not run |
| B7 | A sigil stone on a staff | the effect flies to the target, it survives the restart | not run |
| B8 neighbour | A sword and a bow at the altar | no button, «on strike», the damage as before | pass for the sword, t1 and t2 |
| B9 neighbour | A ring | constant effect, no button | pass, t1 and t2 |
| B10 | Recharge the staff with a soul gem | the charge comes back | pass on c6, 136 from a gem of 300, [report](reports/2026-12-24_komp045_c5_c6.md) |

## C · The loot

| # | Case | Expected | Status |
|---|---|---|---|
| C1 | 10 000 draws of each changed list, before and after | the share of blank staves as written, everything else keeps its proportions | not run |
| C2 smoke | 120 containers of the changed records in the game | blank staves turn up among them | pass, [t2](reports/2026-12-23_komp045_t2.md): 5 of 60 with 10 of 100, 3 of 60 with 3 of 100 |
| C3 | 20 hostile mages and 10 shamans | each fights with a working staff or by hand, nobody alive carries a blank one, some leave one when dead | fail, [t2](reports/2026-12-23_komp045_t2.md): two mages took it into the hand. Death item since 7dd2fbb, pass, [t3](reports/2026-12-24_komp045_t3.md) |
| C4 neighbour | Rindir | his 13 staves and his old goods | pass on c6, 13 of 13 and 11 others |

**Refuted if** a staff loses its magic at a load, a sword gets a button of the range, or a mage stands with a blank staff in his hand.
