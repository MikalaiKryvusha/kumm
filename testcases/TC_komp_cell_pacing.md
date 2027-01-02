# KrinikOblivionCellPacing · the things of a new cell come a few at a time

> **Created:** 2027-01-01 · coordinator 56
> **Parent:** [OWNER] 1 January 2027 01:09 to 01:37 Minsk · [his words](../PROJECT_HISTORY.md#what-eats-the-frames), «Можно создание предметов участка размазывать по кадрам?»
> **Status:** ✅ every case has passed on 1 January 2027, [report](reports/2027-01-01_coord57.md), the module lies in .work/ft_060_d16/github/mods/KrinikOblivionCellPacing, 0.1.1 build 2 since d40, goes into 0.6.0 by [his word of 03:37](../PROJECT_HISTORY.md#pacing-goes-into-060), in the candidate d35 since 03:49
> **Outbound:** [the mechanism](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md#the-queue-of-a-cell) · [report](reports/2027-01-01_coord56.md)

**Goal, Achieve:** a hero who travels past a place of a mod meets no frame that makes a whole village.

**Accepted when:** every row below has pass or fail, and rows 1 to 6 pass. Scale: frames over 50 ms on the 143 s of shore at 340 units a second. Meter: `.work/coord56/laps.py d32:pace:pacing`. Target: at most a third of the 24 without the module.

**Basis:** the game's own limit of 3 ms for such a queue. The module keeps it, with one allowance for all queues, and leaves loading screens alone.

| # | Kind | Action | Expected | Status |
|---|---|---|---|---|
| 1 | smoke | the shore at the pace of a hero with d32 | frames over 50 ms at most 8, the log names the module «on» | pass, 6 in d33, 8 in d35 as a part of the pack, 04:36 |
| 2 | smoke | stand at the inn, Tamriel 4 10, after a load there, census by cost_census.lua | as many things of the mod as without the module | pass, 1114 and 1114, d33rupacing56b |
| 3 | use | the door of the inn in and out, a chest beside it opened, one thing taken | prompt, window and thing as without the module | door and talk pass, d33rupacing56a. The crate pass, d35rupace57a, a pair of shoes taken, both sides counted |
| 4 | use | fast travel to the Imperial City and to Bruma, a load of a save there | the loading screen no longer than without the module, the nearest things there when the picture comes | pass. A door and a console travel 3.5 and 9.0 s against 3.4 and 8.8. The map to the Waterfront about 5 s, a quick load at the inn about 6 s, complete in the first bright picture, d35rupace57a and b. Bruma by the map was not played |
| 5 | boundary | the full lap at 2100 units a second | the queue empties, nothing is missing at the end, no crash | pass, 02:32, 65 hitches against 70. d35 twice, 62 and 62, over 50 ms 14 and 16 against 35 |
| 6 | neighbour | people and creatures of the main queue, the paired pacing of OblivionPerfFix | its log says nothing new, the people of the inn stand there | pass, Agni and a guest, d33rupacing56a |
| 7 | control | the module out of the folder | the frames over 50 ms come back | pass, 24, 01:34 on 1 January |
| 8 | failure | a byte of any place is another one | the module stays off and says where, nothing changes | pass offline, test_pacing.py, 6 of 6 |
| 9 | look | the way to the inn in front of the hero, a picture a second | nothing appears close to him that one would notice | pass, d35rupace57b, 18 pictures in 9 s over a border with 421 things two cells ahead. Through the wood from the south the village is hidden |

| 10 | neighbour | a ride by coach, player.MoveTo to a stable of every town, a short loading screen | the hero stands on the ground, as without the module | pass, 8 of 8 against 9 of 9, d35enfall57f, [the rides](reports/2027-01-01_coord57.md#the-rides) |
| 11 | failure | the last command of a queue is the end, the game deletes the queue in the run | nothing is written into it, a queue with answer 2 or 3 gets its limit of 3 back | pass offline, test_deleted_queue, red in build 1. [Bug 338](../bugs/338_DONE_komp_pacing_freed_queue.md) |
| 12 | boundary | a village, a quiet time of 0.4, 5, 12 and 60 s, a village | the first frame there costs no more than in the first village | pass offline, test_pause, red in build 1. In the game by the laps of d40, [report](reports/2027-01-01_coord60.md#laps) |

Not covered: a horse at full gallop, a second mod with a village, Game Pass.
