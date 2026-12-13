# KrinikOblivionNPCManager — isolated Full trial

- Compile the real ORWO, Crisis and Dangerous Waters inputs. Read back the resulting ESP and resolve each master. Check all eleven wilderness and eight water lists. Check nonempty probability separately from conditional Daedra probability at levels 1, 10, 17, 18 and 25 for all five phases. Preserve overlapping entries, regional roles, levels, empty trophy rolls and count ranges. Reject missing sources and invalid rates.
- Validate both Full catalogues and verify Fixed against plan 96. Check order, hashes and no extra source plugin overwrites. Verify the isolated test install and the restored Full RU receipt.
- Guard the live saves. Enter the world with a temporary character via the benchmark remote, confirm live widgets/state, exercise list selection, inspect resulting actor types and counts, save captures. Check logs, stability, and the restoration of saves and files. A preset test does not establish automatic stage changes.

## Observed 13 December 2026

- `python -B -I -X utf8 testcases/tools/komp_npc_manager.py` solved all five rates from the generated plugins and confirmed both cooked languages, unchanged Fixed profiles and 115 lists. `komp040_world96.py` confirmed 218 translated keys and the 670/636 baseline after lamp selection.
- Private stand using NPC and EndNPC, 680 RU files. The first 677-file traversal had an extra developer-query crash after the scene. See [bug 10](../../OblivionRemastered/bugs/10_npc_manager_stand.md). The following two fresh runs reached Tamriel. Observed the developer remote and the native log. `.work/npcmanager/runtime.log` records list requests and actors. Video groups2.mp4 shows the scene partially obstructed by the lantern, actor numbers are from the live query. `.work/npcmanager/runtime2.log` records the synthetic soul test in UE4SS. Map/load refresh was also checked with Lua callbacks after adding invalidation. The final rebuilt DLL was not re-run in a full campaign. The game is closed and the original 647 files were hash-verified.

## Animal adaptation and cooldown

Expect ten ORWO creature overrides in each Full language. Strip SCRI and compare every field, including translated names. Confirm no StartCombat, no absolute AI reset, and independent reversible modifiers. Calendar checks span 23:59, midnight and a backward time jump. Alert animals may approach or flee; a passive dog must not be commanded to fight. Positive smoke only on a fresh stand. For gate reopening preserve the three UORP quests, cap 90 and delay random reopening per reference by seven in-game days; no permanent 100% chance. Verify immediately before and at the seven-day boundary.
