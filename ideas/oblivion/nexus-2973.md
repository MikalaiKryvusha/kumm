# Enhanced Goblin Wars

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу». [AI] Proposed for 0.5.0. [/AI] [Issue 34](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/34), closed when a pack holds it.

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Approved Frequent 1.0.0, 13 December 13:12. Keep Goblin Jim changes and UORP collision updates. Comments report lost interior fog values and mention compatibility patches. Compare edited cells and avoid overriding parent records unnecessarily. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/2973?tab=posts). Comment coverage is partial, no complete transcript.

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** Retained Frequent 1.0.0 has 74 overrides. UORP also alters GoblinHeadScript and Goblin Jim. Assessment in batch 7.
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 2973](https://www.nexusmods.com/oblivionremastered/mods/2973) ? [owner decisions](../../plans/66_epic65_phase1_baseline_and_catalog.md)

**Effect.** Adds recurring conflicts between goblin tribes.

**Compatibility.** Frequent 1.0 shares GoblinHeadScript and Goblin Jim changes with UORP. Diverse NPC Level Cap also touches Goblin Jim; the examined Descension had zero common records.

**Integration and remaining work.** Combine the two meaningful UORP record changes and test the goblin war route. The historical played list confirms the mod.

**Defects and verification.** The overlapping Tamriel record fields matched in the compared copies. [Early evidence](../../testcases/reports/2026-12-10_komp_batch7.md) · [D21 theft and recovery](../../testcases/reports/2026-12-30_coord063.md#totems) · [remaining trigger case](../../bugs/331_DONE_komp_totem_return.md#d21-result-and-daily-trigger).

30 December 2026. [Quest scripts](https://cs.uesp.net/wiki/Global_Scripts) run at intervals. A return does not guarantee another check on the same game day. D21 Full uses one daily counter, two tribe draws and one probability check after a distinct pair. Keep the existing quest interval and all marker choices. Compare the counter once at the existing event. Do not add a per-frame retry. Measure the combined 1 ms gameplay budget on the release candidate.

## Original Nexus description

Nexus API 1.0.0, retrieved 2026-12-13. External material, local reference only.

    Goblin Wars are super neat to me. I love seeing the little green guys fight over primitive objects they worship. The only issue, to me, is that they're pretty static. Only two wars are started when the player begins their quest to close the Gates of Oblivion, and the rest must be orchestrated by the player.

    Goblin Wars are static no longer! Every 5 in-game days, a new Goblin War has a 20% chance to trigger. Surrounded by shadow, sneaky Goblin thieves steal a rival's totem when no one's watching, and place it in their respective lair. The War Chief of the wronged tribe will embark with a group of Greenskins to the opposition's lair, and attempt to take back what is theirs! That is, if they're able to cross Cyrodiil alive... Whether they succeed or not, they'll be causing trouble in the countryside and cities alike. They will pursue their holy totems anywhere and everywhere, be it a necromancer's sanctum, or the middle of the Imperial City Market.

    For observation and testing purposes, an optional file includes an [b]Amulet of Goblin Friendship[/b]. On equip, Goblins belonging to any tribe are marked as friendly to the player. The Amulet is located across the water from the Imperial Sewers, at Vilverin. Go to the bandit's camp near the entrance, and by the edge of the wall closest to the waterfront, is a crate. The crate is shot full of arrows, and an apple lies around it. Open it up, and inside is your prize!


    [b]Keep in mind[/b]:
    - Selling a totem will make it impossible for another to spawn
    - Putting a totem in a container will make it inaccessible to War Chiefs
    - The totems are not [b]actually [/b]taken by thieves. It's simulated. Use your imagination!
    - The optional Amulet requires TesSyncMapInjector, which may not work for everyone


    [b]Installation is simple[/b]:
    - ([b]Optional[/b], required [b]only [/b]for Amulet) Install the required mods, [url=https://www.nexusmods.com/oblivionremastered/mods/32]UE4SS for Oblivion Remastered[/url] & [url=https://www.nexusmods.com/oblivionremastered/mods/1272]UE4SS TesSyncMapInjector
    [/url]- Download this mod :)﻿
    - Drop "EnhancedGoblinWar.esp", (and optionally "GoblinAllyAmulet.esp" & "SyncMap" folder) into your "Oblivion Remastered\OblivionRemastered\Content\Dev\ObvData\Data" folder
    - Update plugins.txt (found within the same folder) with the new esp(s)' name(s)
    And [b]quite importantly, for those with the optional Amulet[/b]:
    - Move AltarDeluxe.esp to the bottom of your load order in plugins.txt


    [center]Enjoy my mods? [url=https://ko-fi.com/naiadgrl]Consider dropping a lil' somethin in my Ko-fi﻿[/url]﻿! Every donation is hugely appreciated![/center]
