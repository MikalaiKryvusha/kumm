# Test cases · trials for the mods a still cannot judge

> **Created:** 2026-12-24 12:40 +03:00 Minsk · seat lua046c
> **Parent:** [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3 · [table of verdicts](../ideas/oblivion/VERDICTS.md)
> **Status:** T8, T14, T15, T18, T19 and `turning` have run on 24 December 2026, [report](reports/2026-12-24_komp046_trials.md), the others have not
> **Outbound:** stand [komp_trials.py](tools/komp_trials.py) · places, armour and quests are cases of [komp_tour.py](tools/komp_tour.py) · numbers of the records [komp_records_live.py](tools/komp_records_live.py)

**Goal.** Achieve: every script, rule and number of the open rows is seen doing what the guide promises, or is named as a fault.
**Test basis.** The sentence of each mod in `docs/guide/mods.json`, and the text of its script.

**The stand.** Full RU, a hero by the lake Rumare, nobody fights and nobody walks, the hero cannot die, noon, the time stands still, no enemy near. All in one start of the game, nothing is saved.

| Case | Row | Steps | Expected | Control | Status |
|---|---|---|---|---|---|
| T1 stones | 1895 | a Welkynd stone of the mod is taken, the day is moved on by one | one stone more, the place is empty, a day later it stands there | on the same day it stays away | [NOT-TESTED] |
| T2 bounty | 5519 | three fingers in the bag, the tray is used | 300 coins more, no finger left | — | [NOT-TESTED] |
| T3 upgrade | 567 | Chillrend of level 1 in the bag, the hero's level rises to 12 or higher | the sword of his step in its place | on the same level it does not change | [NOT-TESTED] |
| T4 attributes | 2323 | strength 120, seven seconds | the whole is 120, the base 95, so the next level can raise it | the numbers at once after the command | [NOT-TESTED] |
| T5 damage | 1846, 2068 | a bow and a sword at skill and strength 50, 100 and 200, read from the page of the inventory | more damage above 100, by the skill and by strength | 100 and 100 | [NOT-TESTED] |
| T6 price of a spell | 1846 | destruction 50, 100 and 200, the page of magic | the price falls from step to step | 50 | [NOT-TESTED] |
| T7 turning | 2998 | view from behind, the camera turns by 130 degrees | weapon away: the hero stays. Weapon drawn: he turns with it | the drawn weapon | [NOT-TESTED] |
| T8 robes | 836, [bug 292](../bugs/292_DONE_komp_robe_shows_trousers.md) | four people of the game and an Imperial with three greaves | the cloth of the robe is whole | the plain robe of the tour | pass, before and after |
| T9 faces from the front | 445, 1284, 108, 673, 3904 | five people, one still each | young skin, clear eyes, nothing white | the profiles of run tour_1227 | [NOT-TESTED] |
| T10 Shadowmere | 698 | the horse of the Dark Brotherhood from two sides | black saddle, brown bridle | — | [NOT-TESTED] |
| T11 a lasting shield | 5851 | an Imperial with an enchanted shield | no blue line around him | — | [NOT-TESTED] |
| T12 torch | 2821 | midnight, a torch in the hand, the light is read | the radius of the mod, twice that of the game | the number in the game's own file | [NOT-TESTED] |
| T13 waiting | 1659 | the page of waiting, first its functions | an hour takes a quarter of a second instead of one | — | [NOT-TESTED] |
| T14 eyes | 108, [bug 294](../bugs/294_DONE_komp_orc_and_daedroth_eyes.md) | two orcs and a daedroth from near, one start with the released archive, one with the new | the iris of the author: a pale ring with fine dots around the pupil | the released archive shows the iris of the game | pass for the orcs, the daedroth is not compared |
| T15 icons | oblivion-ui, [bug 293](../bugs/293_DONE_komp_oblivionui_armour_icons.md) | the page of the inventory with nothing but eleven pieces of armour, twice, the same two starts | every row has the picture of OblivionUI, none is empty or white | the released archive shows the drawn pictures of the game | partly, two iron pieces keep the picture of the game |
| T16 a traveller | 3689 | Pinarus Inventius at midnight, twelve seconds | a burning torch in his hand | the same people by day, run tour_1227 | [NOT-TESTED] |
| T17 lights and places | 2852, 3100, 2225 | `komp_tour.py` with `arena_night,talos_night,wawnet_road_night,little_camp` | lamps burn and light the street, nothing hangs in the air, the camp stands on the ground | the towns of the first row of night stills | [NOT-TESTED] |
| T18 the wheel | 1201, [bug 296](../bugs/296_DONE_komp_wheel_keeps_a_tenth.md) | the wheel is opened, closed, opened once more, the hero dies, the save is loaded from the menu of the death. The last trial of a game | open: a tenth of the speed of the world and of six numbers of regeneration. After the load all seven are those of the game | the released script keeps a tenth of the six | pass with the second repair |
| T19 a blow broken off | 1228, [bug 300](../bugs/300_DONE_komp_attack_cancelling.md) | a sword in the hand, a blow without a block tells its commit, then the block in the windup, 0.15 s, 0.4 s and 0.7 s after the commit | over at once in the windup, at 0.4 s and 0.7 s, refused at 0.15 s, the author's own rule | the first and the last blow, without a block | the old form, one block at 0.66 s, failed on 24 December 2026, 2.0 s with and without. The new form: pass, 6 of 6, 24 December 2026 17:29, the numbers in [bug 300](../bugs/300_DONE_komp_attack_cancelling.md) |
| T20 the clock behind a door | 1228 | the clock of the world by the lake, then in the Imperial dungeon | it goes on. If it begins anew, a stagger from before keeps the block from breaking a blow until the new clock is past it | — | [NOT-TESTED] |

**Left out on purpose:** the ear, the hand on a real key, three days of waiting for ore and nirnroots, a real level-up by sleep.
**Neighbours:** the four modules of ours that touch the same numbers, KrinikOblivionCombat with the damage, KrinikOblivionStealth, the uncapped skills, are installed in every case.
