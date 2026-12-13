# KrinikOblivionNPCManager — isolated Full trial

- Compile the real ORWO, Crisis and Dangerous Waters inputs. Read back the resulting ESP and resolve each master. Check all eleven wilderness and eight water lists. Check nonempty probability separately from conditional Daedra probability at levels 1, 10, 17, 18 and 25 for all five phases. Preserve overlapping entries, regional roles, levels, empty trophy rolls and count ranges. Reject missing sources and invalid rates.
- Validate both Full catalogues and verify Fixed against plan 96. Check order, hashes and no extra source plugin overwrites. Verify the isolated test install and the restored Full RU receipt.
- Guard the live saves. Enter the world with a temporary character via the benchmark remote, confirm live widgets/state, exercise list selection, inspect resulting actor types and counts, save captures. Check logs, stability, and the restoration of saves and files. A preset test does not establish automatic stage changes.

## Observed 13 December 2026

- `python -B -I -X utf8 testcases/tools/komp_npc_manager.py` solved all five rates from the generated plugins and confirmed both cooked languages, unchanged Fixed profiles and 115 lists. `komp040_world96.py` confirmed 218 translated keys and the 670/636 baseline after lamp selection.
- Private stand using NPC and EndNPC, 680 RU files. The first 677-file traversal had an extra developer-query crash after the scene. See [bug 10](../../OblivionRemastered/bugs/10_npc_manager_stand.md). The following two fresh runs reached Tamriel. Observed the developer remote and the native log. `.work/npcmanager/runtime.log` records list requests and actors. Video groups2.mp4 shows the scene partially obstructed by the lantern, actor numbers are from the live query. `.work/npcmanager/runtime2.log` records the synthetic soul test in UE4SS. Map/load refresh was also checked with Lua callbacks after adding invalidation. The final rebuilt DLL was not re-run in a full campaign. The game is closed and the original 647 files were hash-verified.

## Animal adaptation and cooldown

Expect ten ORWO creature overrides in each Full language. Strip SCRI and compare every field, including translated names. Confirm no StartCombat, no absolute AI reset, and independent reversible modifiers. Calendar checks span 23:59, midnight and a backward time jump. Alert animals may approach or flee; a passive dog must not be commanded to fight. Positive smoke only on a fresh stand. For gate reopening preserve the three UORP quests, cap 90 and delay random reopening per reference by seven in-game days; no permanent 100% chance. Verify immediately before and at the seven-day boundary.

## Location levels, private probe 106

With the installed Full RU backed up, start a temporary character via the remote. Check the widget tree and game state. Derive a location level from the player at the first visit and two distinct fixed levels from the location using deterministic D100 faces. Spawn copies of the same bandit type and a scaling control. Observe the actual actor levels and reference IDs through the game API. Grow the player. Expect the two private levels to stay unchanged while the control follows the player. Leave the cell, return, save and reload after a visible change of state. Check the location value, actor identities and levels again, including a new inhabitant from the earlier parent if possible. Verify restoration of saves, settings, plugins, and the 647-file Full. No campaign save. This does not cover natural respawn or quest bosses.

A second probe uses unmodified Vilverin encounters and two test globals. A third uses two stock NPC records with the same original type assigned to different placed references, with a separate scaling control. Observe changes on return and quickload. For SmartSoulGems verify nominal capacity at 100, monotone logarithms both ways, symmetry at 50 and 150 with integer rounding, and unchanged stored charge.

## KrinikOblivionLevelingSystem · approved 21:40–21:42

The location-level hypothesis is superseded. No site roll, no state per dungeon. Face 0…99, minimum 1, round up hero × face / 80 once on spawn. Expected for a level 20 hero is 1…25. Existing actors keep their exact FormID, level and outfit after an increase to 40 and 60, travel and reload. Verify each of the 25 ordinary bandit templates for each supported level and all 100 results using independent probability counts. Check that the selected equipment is resolved from the bandit's own level. Do not equate this evidence to checking all mobs or natural respawn.

Validate the actual RU/EN profiles: each hash, plugin order, no additions to Fixed, 86 styles retaining 80 for combat, map flags, goblin totem home paths, book exclusions, loader, preset assets. Use Review and EndReview through the same planner as the launcher. New-game test without using a campaign save. Check the game UI tree and inspect live gear, a save and reload, a file-based appearance round-trip, and restoration.

## Character Saver and Russian Names

Expect a separate native parchment page. The left list scrolls. Select to show a matching portrait, name, race, sex and origin on the right, deselect to hide and disable import and delete. Decline each modal to preserve files and hero. Confirm export, enter an English or Russian name and save. Check the file contains the PNG portrait as Base64, no separate photo, the name in the list has no extension, and the saved value matches the selected hero. Verify import from the selected file and deletion restricted to one confirmed test file. Test Cyrillic including Ёё, controls and saved character in stats and load UI. Verify files restored.
