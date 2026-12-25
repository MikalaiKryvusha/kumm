# Loud Nirnroot Range

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу» · «пишем сами x4 дистанцию». [AI] Proposed for 0.4.9. Our own, four times the distance. [/AI] [Issue 24](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/24), closed when a pack holds it.

> **Created:** 2026-12-10 · **Parent:** [KOMP mod intake](README.md) · [owner brief](28_oblivion_krinik_additional_mod_candidates.md)
> **Status:** read by the seat alchemy047b, 2026-12-24 23:03 +03:00, no code, nothing seen in the game. **Decided:** the variant ×4, owner brief, «Нужен вариант ×4». `coord047` gave it to our own small mods on 24 December 2026 22:40. The version is open: his order said 0.4.8, [his table of versions](../../reports/komp_approved_mods_versions_ru.md) says 0.4.9
> **Outbound:** [cases](../../testcases/TC_komp_nirnroot5797.md)

**Source:** [Nexus 5797](https://www.nexusmods.com/oblivionremastered/mods/5797), Chokamah, version 1, 19 November 2026, files 24281 ×2, 24282 ×4, 24283 ×8. Page text and list of files read by the public GraphQL on 24 December 2026, the comments and the files themselves were not.

**What a player gets.** The hum of a Nirnroot is heard from about 80 m and not from 20, it fades slowly, so one follows it to the plant.

**How the author does it.** A UE4SS script finds the sound component of each Nirnroot and scales how far it carries. No file of the game is changed. By his page only ×8 was tried in the game, ×2 and ×4 are the same script with another number. He will not look after the mod.

## What our files say

Steam 1.512.105.0, Oblivion.esm and the list of the game's container, read on 24 December 2026.

- The plant: records FLOR 00066538 NirnrootPlant and 00066A26 NirnrootPlantSmall. In Unreal `Forms/worldobjects/flora/BP_NirnrootPlant` and `BP_NirnrootPlantSmall`.
- The sound of the remaster: one event for it, `WwiseAudio/Environment/Object_Emitters/Small/emt_nirnroot`, and `…/Stop/Object_Emitters/emt_nirnroot_stop`.
- The old records AMBNirnRootLP 00064207 and AMBNirnRootSmallLP 0006B1CF carry 2100 and 1000 units of the game, 30 and 14 m. Whether the remaster reads them at all is not known.
- The sound component of the engine, AkComponent, has two fields for this: `bOverrideAttenuationScalingFactor` and `AttenuationScalingFactor` (mapping of run 51).

## The way

[AI] Two numbers in the two blueprints, override on and 4, and no script at all: the plant is born with them, nothing is looked for, nothing runs in a frame. That is the native place, and it cannot come too late as a script can. Shipped as a small archive like the other changed assets of the pack. [/AI]

Open, in this order:

1. Is the component a template inside of the two blueprints, or does the native class VFlora or the pairing make it? Take both out by `retoc-5.8 to-legacy -f NirnrootPlant` and read them by `testcases/tools/komp_cooked_read.py`. It was not done on 24 December: the memory of the machine was short and the release of 0.4.6 was running.
2. When it is made by native code: a script that is told of a new plant, `NotifyOnNewObject` on the two classes, never a search. Our UE4SS allows it on the second loading thread, [engine notebook](../../../OblivionRemastered/researches/132_instances.md).
3. Does anything else use `emt_nirnroot`? The garden maze of the Shivering Isles plays the same wave in the old records, AMBXPGardensMazeLP. The change of the blueprints leaves it alone.

**Neighbours in the pack.** Nirnroot Glow Fix 5229 changes the two meshes, Respawning Nirnroot 2488 the records. Neither touches the blueprints, by their cards, the files were not compared.
