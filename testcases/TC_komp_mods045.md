# TC · The small mods and the map of pack 0.4.5

> **Created:** 2026-12-23 23:42 +03:00 Minsk · seat mods045, session 48192f64
> **Parent:** [plan 178](../../OblivionRemastered/plans/178_komp045.md) · cards `ideas/oblivion/nexus-<number>.md` · [bug 281](../bugs/281_DONE_komp_lua_second_thread.md)
> **Status:** r1 on c3, [report](reports/2026-12-24_komp045_r1.md), r2 and r3 on c4, [report](reports/2026-12-24_komp045_r2_r3.md), c5 and c6 with all four editions, [report](reports/2026-12-24_komp045_c5_c6.md). A status below names its build when it is not of r1
> **Outbound:** runner `testcases/tools/komp-mods045/run.py`, the report goes to `testcases/reports/`

**Goal:** Achieve. Every mod Nikolai took does its one thing in the candidate and disturbs none of the others, the map opens as before without a second thread.
**Basis:** the pages and files of the mods as the cards describe them, the behaviour of AutoLocalMap 1.4.2 as its author wrote it.
**Dimensions covered:** town, dungeon and open world for the map; near and far for the gas; day and night for windows and Nirnroot; Russian text. **Left out on purpose:** English edition (the files are the same, only 5886 differs, its English goals pass on the bench), gamepad, frame cost in front.

**Smoke first:** S1 to S3 pass before the rest counts.

| Case | Steps | Expected | Status |
|---|---|---|---|
| S1 the game starts with the candidate | start, Continue, 32 s in the world | no crash, every library of the table below has written its line | fail: 5759, repaired |
| S2 the map in a dungeon | Wendelbek, open the inventory, turn to the map | the page is the local map, the log names the level | not run |
| S3 the map outside | lake Rumare, the same | the page is the world map | pass |
| K1 the map in a town | Leyawiin, the same | local map | fail, repaired |
| K2 opened on the map itself | dungeon, town, outside: the action of the key | local, local, world | fail in a town, repaired |
| K3 from the quests | dungeon, quests, then the map | the page of the game stays | not run |
| K4 to the world by the button | dungeon, press the button of the map | world map, zoomed out, the hero in the middle | not run |
| K5 the other tabs | turn through all seven | each opens, no error in the log | not run |
| K6 the cost | the line «cost so far» after the cases | written down here | not run |
| M5577 | an alembic in the mages guild of Chorrol | the glass is there and is not white | pass by eye |
| M5532 | a display case in the same house | the glass is not white, the things inside are seen | pass by eye |
| M5732 | cabins of the Serpent's Wake and of the Marie Elena at noon | daylight through the panes | pass by eye |
| M5262 | a street of Leyawiin | the street stands, no grass from under the feet while he runs | pass by eye |
| M5229 | a Nirnroot at midnight | it glows | pass by eye, the small one in r1, the one outdoors on 5 of 5 stills of r2, `.work/mods045/runs/r2/M5229_*.webp`, looked at by docs045 on 24 December 01:58. The pulse beside the hum was not looked at |
| M5213 | braziers of Fort Ash | wood burns in them, the frame is no slower | pass by eye, [cost](reports/2026-12-24_komp045_leaves_cost.md) pass |
| M5891 | Wendelbek, 40 s further than 640 units from every trap, then beside one | health stays, then falls, and stays again after he has left | pass on c5 |
| M5886 | the world map with the quests of the save | a marker for every quest, name and a Russian goal under the pointer | pass on c5 with the real pointer, a click tracks the quest |
| M5886 cost and keys, c6 | two minutes in the world with several quests, read «cost:» in its log. Then `]` three times, `[` once, real keys, the game in front, then both keys in the open inventory | below 0.02 ms each and no peak above 1 ms, the search of the game itself apart. Every press tracks the next quest that has a marker, the log names how many were asked and the time. In the inventory nothing | keys pass on c6, the cost too except for the peak: 0.6 to 3.4 ms in five minutes without a key |
| M4994 | Protect, then Defend before it ends | the icon stays | pass |
| M5759, M4978, M5767, M5884 | their logs | the lines below | pass on c5 and c6. The wear of 5759 and three gems of 4978 in one chest were seen too, [report](reports/2026-12-24_komp045_c5_c6.md). A line without a voice was not |

**Lines of the libraries:** ShieldArmorWearFix «OK - armor wear now ignores Shield» · ActiveEffectsFix and InventoryMenuFix without an error · ConfigurableUnvoicedDialogue «lines without a voice: duration now read» and «line timer (exe+67618A0) now waits» · RemasteredCrashFixes, one line for each guard · ShowAllActiveQuestMarkersOnMap «map hooks installed», «hover titles installed», «local map hover titles installed», «compass quest names installed», «cost: …».

**What this run cannot show:** the ear: 5720, 5728, 5689, 4957. The hand: the keys `]` and `[` of 5886, the key M of MToCloseMap, both read the real keyboard. The behaviour behind 4433, 5759, 4978 and 5767, only that they stand in the game. The number of 2195, `test_nexus_mods.py` proves it in the plugin.

**Neighbours:** the compass and its clock on the same stills · towns on the world map still named with the quest markers · the staves behind the new plugins in the load order · the camera and the menu after ten travels.
