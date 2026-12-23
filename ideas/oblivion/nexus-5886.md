# Show All Active Quest Markers on Map

**Created:** 2026-12-23 21:15 +03:00 · **Parent:** [KOMP mod intake](README.md) · **Status:** read in full, not installed, never started in our game. **Decided:** Nikolai takes it into Full, 23 December 2026 21:36 to 21:37, passed on by the seat main050. **In the composer since 23 December 23:25,** seat mods045: our build of 0.9.4, source `github/mods/ShowAllActiveQuestMarkersOnMap` with GPL-3.0, way (2) for the goals, the markers of other quests on the compass off. All 2100 Russian entries give whole sentences, `test_nexus_mods.py`. Not in the game yet, the look and the cost come with [the run](../../testcases/TC_komp_mods045.md)
**Outbound:** [compass and names](hud_compass_and_names.md) · [Additional Map Markers 479](nexus-479.md) · [No Starting Map Markers 259](nexus-259.md) · [Auto Local Map 1119](nexus-1119.md)

**Source:** [Nexus Mods 5886](https://www.nexusmods.com/oblivionremastered/mods/5886), SmcBoyardee, 0.9.4 of 17 December 2026, beta, one file 24661 · [source code](https://github.com/SmcBoyardee/ShowAllActiveQuestMarkersOnMap), commit 1326e35, the same version.

[OWNER] 23 December 2026 20:50 Minsk · «моды, которые хочется взять в сборку» · «проверить на конфликтность, нужна ли адаптация, нужна ли ликализация, оптимально ли сделаны».

**Read on 23 December 2026, 20:57 to 21:14:** the description, the Files tab, all three posts, the permissions and the AI note, through the browser with his account. Bugs tab and change list are empty. All 4,278 lines of the source except the text table, which was counted by a script. OblivionPerfFix 2.0.2 was read in its own source, the version of the pack. Nothing was started.

## Its cost, measured on candidate c4, 24 December 2026

With the names of the quests beside the compass: 0.180 ms in every frame, 11.4 ms the longest in a minute, the search of the game itself 0.002 ms, a fight and a journal of 28 entries, run r2. All mods together have 1 ms in the worst frame, house rule 7. So `QuestNames=0` stood in our ini in c5, the map keeps its markers, names and clicks, the world map is counted once at 17 ms when it opens.

**Corrected on 24 December, 02:13, by the review of the batch:** the name was not the cost. `RefreshHudQuests` ran for the keys `]` and `[` ten times a second, through the whole journal, and asked the game for the places of one quest each time. Since c6 the next quest is looked for when the key is pressed, from the tracked one on until one has a place, and nothing is gathered when nobody reads it. The name is back, `QuestNames=1`, the settings are the defaults of the source. [NOT-TESTED in the game, case M5886 cost and keys]

## What the player gets

- Map, world and local: a marker for every quest he is on, not only for the tracked one. Pointing at one shows the name of the quest and a short goal, a click tracks this quest, a second click stops. The tracked one has a gold outline. Where markers overlap, the label lists all of them.
- Compass: the name of the quest beside the distance, and the markers of all other quests at 45 % opacity.
- Keys `]` and `[` switch the tracked quest while playing, with a message.
- Everything can be switched off in one ini file, read at the start of the game.

## a) Conflicts: none found, two places to look at in the game

One library, one ini, one licence. No archive, no plugin, no line in Engine.ini, no Lua. So no asset and no record can collide.

| Neighbour in Full 0.4.4 | What was compared | Result |
|---|---|---|
| Our game file 1.512.105.0 | the 17 calls and one more place the mod changes, read from the file, `sites5886.py` | 17 of 17 are the calls it expects. It tests each one itself and leaves a part off when a call is another |
| 26 libraries of Full | the numbers and addresses of the 25 functions of the mod, `hooks_overlap.py` | no small library names them. Three hits were chance, looked at one by one. Six numbers stand somewhere in the large UE4SS.dll, not looked at, it resolves the engine by patterns and not by this library |
| OblivionPerfFix 2.0.2, the closest neighbour: it keeps map icons between two openings | its source, `map_spread.cpp` and `map_icon_build_once.cpp` | other places inside the same functions. A kept icon is handed out by its name, a quest icon has none and is always made new, so a changed quest icon never turns into a town |
| Better Map Menu 2159, Better HUD 13 | the 14 names the mod looks up in their widgets, `widget_names.py` | all 14 are there. The author plays with Better Map Menu himself |
| Maps 944, 1464, our Russian gold map | what they replace | pictures only. The author plays with 1464 |
| Additional Map Markers 479, No Starting Map Markers 259, Little Locations | what the mod touches | only icons of the kind «quest» (13), places keep theirs. The triangle leaves its lowest 12 units free, so a town below it can still be clicked |
| Auto Local Map 1119, M To Close Map 1212 | their scripts | they turn the page, centre, zoom and close. No icon, no quest call |
| Our compass, `feature/compass` | `tools/pack050/hud.py` | it changes two pictures and the size of the root, all names stay. **All quests appear on it at once,** faint, unless `OtherQuests=0` |
| Other branches of 0.5.0 | the list of branches | none does the same |

**To look at in the game:** a compass full of markers with the guild and bounty quests of Full, and long Russian quest names under our smaller compass.

## b) Adaptation: none to run, small to fit

It is made for 1.512.105.0 and finds everything in our game file. For the pack: the ini with our defaults, and the Russian goals, see c). `[` and `]` are free: no script and no ini of the pack names them. On a Russian keyboard they are «х» and «ъ», the mod asks for the key and not for the letter. Not checked: a gamepad, the author has not tried one either.

## c) Localisation: needed for the goals

- Names of quests come from the game's own tables, so they are Russian.
- **The short goals are English in the Russian edition too.** The mod finds them by the key of the journal entry (`LOC_LE_…`), and the key is the same in every language: `Objective.h`, `Text`. 2,110 rows, 263 quests, 1,628 different sentences, 11,217 words.
- No Russian translation: the page of the mod lists none, a web search found none. The search page of Nexus itself did not open, a check for robots stood in front of it.
- Three ways: (1) `HoverObjectives=0` and `MessageObjective=0`, Russian names and no goal, no work; (2) a change of a few lines, in Russian the mod shows the end of the journal entry, as it already does for quests it does not know, up to 140 characters; (3) our own Russian table of 1,628 sentences.

## d) Quality: carefully made, one part works more often than it has to

- **Good.** It changes single calls after testing each one, never the player's own list of targets. No search over the scene. The map is built only when the game builds it. Finished quests are left out by the game itself: its builder returns nothing for them (exe+66EC570, flag 2).
- **The compass part runs on every update of the HUD.** Each time it asks for two keys, builds the list of all markers anew and copies their names, and on the interface side it looks up the opacity of every icon by name. Ten times a second it walks the whole quest log and asks one quest for its targets. By the 1 ms rule this has to be measured in the game, an estimate is no number. It could be kept until the list changes.
- The message for a switched quest is recognised by an odd number of seconds, 3.5009765625. It works, but it is a trick.
- Written with an AI by a person who does not program, tested by the author for ten hours in one game. 118 unique downloads on 23 December.
- **Better inside a module of ours?** Not from scratch: the way is the right one, and all the places in the game are found and tested. A build of our own from this source is the sensible form as soon as we want way (2) or (3) and a cheaper compass.

## Advice

[AI] Take it into Full. Map, names, click and keys on. The faint markers of other quests on the compass off by default, Nikolai sees both on pictures. For the goals way (2). [/AI]

**First numbers from the game,** 24 December 2026, run r1 on c3: every part installed, one quest icon, a compass name, 0.08 to 0.32 ms for each update of the HUD, the longest once 15 ms, the search of the game itself included. The library of the branch `0.4.5` since ead8369 names both parts apart.

**Not checked, needs the game:** the log of the mod in Full with all parts installed · the map opened twice in a row with OblivionPerfFix, towns still clickable · overlapping markers · the compass with many quests · the cost per frame · a saved game after «no quest tracked».

The downloaded files and both sources are deleted, the file is 24661 on Nexus. Scripts of the reading: `.work/altars/scripts` (`sites5886.py`, `hooks_overlap.py`, `widget_names.py`). Not in git.
