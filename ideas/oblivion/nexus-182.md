# Balanced NPC Level Cap - Remastered

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Diverse 1.0.2 candidate. 1427 NPC records. 994 shared IDs per trial Full. No approval yet. One public complaint about level 50 balance. Keep Simple vs Diverse distinct. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/182?tab=posts). Comment coverage is partial, no complete transcript.

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** —
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 182](https://www.nexusmods.com/oblivionremastered/mods/182) ? [owner brief](28_oblivion_krinik_additional_mod_candidates.md)

**Effect.** Owner brief: Добавляет ограничения уровней NPC в основной игре и дополнениях. Проверить пересечения с Ascension и подходящий патч для All Original Voices.

**Compatibility.** Identify the candidate file and compare the changed records, loose paths and container chunks to the active build. Use the existing catalog evidence as the starting point.

**Integration and remaining work.** Verify the exact version, dependencies and applicable localization. Record any overlap before installing.

**Defects and verification.** Record reproducible defects from the candidate check or later gameplay. Consult the current catalog evidence. [Evidence](../../games/OblivionRemastered/PACK_CANDIDATES.md)

## Original Nexus description

Nexus API 1.0.2, retrieved 2026-12-13. External material, local reference only.

    [center][color=#fff2cc][size=6][b]Balanced NPC Level Cap[/b][/size][/color]
    [size=3][color=#999999]Requirements:
    None[/color][/size][/center][center]
    [b][color=#ffff00][size=4]Note: This is a port of [url=https://www.nexusmods.com/oblivion/mods/50094]Balanced NPC Level Cap[/url]﻿ for the original Oblivion. There may be some issues as modding is not officially supported yet.[/size][/color][/b][/center]

    [line]
    [color=#fff2cc][size=5][b]Description[/b][/size][/color]

    [size=3]Balanced NPC Level Cap adds consistent and balanced level caps to all NPCs in Oblivion.[/size]

    [size=3]For those that aren't aware, most NPCs in Oblivion have no maximum level and will always match the player's level, with an occasional small plus/minus offset. This does not appear to have been changed in the Remaster. The intention of this feature was that all locations and enemy types would provide a constant challenge level to the player, However, in practice, it usually strips away much of the sense of variety and progression. To make things worse, non-optimum leveling choices can mean that enemies eventually begin to outpace the player in power level, and this makes the game less fun overall.[/size]

    [size=3]The fix? Simply add maximum levels for NPCs. [/size][size=3]NPC level caps have been determined using an algorithm applied to [u][b]all NPCs in the game[/b][/u]. The results were manually checked for consistency.

    This mod comes in two flavours:
    [/size][list]
    [*][size=3][b]Simple[/b] - Caps all leveled NPCs at the level they would be when the player is at level 30. This allows enough room for NPCs to increase their skills and remain a challenge in the late-game. The range of level caps lies in 20-50.[/size]
    [*][size=3][b]Diverse[/b] - Uses an algorithm to assign level caps to NPCs based on factors such as the type of NPC, their minimum level, and where they are encountered. Level caps are lower in general. Bandit-type NPCs will have lower level caps than tough enemies like Vampires and Dremora. The typical range of level caps varies between 10-30.[/size]
    [/list][size=3]
    [size=3]The equivalent version of this mod for creatures is [url=https://www.nexusmods.com/oblivionremastered/mods/2499]Simple Creature Level Cap[/url]﻿.[/size][/size]

    [size=4][b][u]Additional Information[/u][/b][/size]
    [spoiler][size=3]
    [/size][size=4][b][u]Simple[/u][/b][/size][size=3]

    This sets all NPC level caps to the equivalent level of the NPC when the player is level 30, with a few minor alterations to some NPCs. For example, Bandits have level offsets ranging from -4 to +0, so their maximum levels will range from 26 to 30. In general, NPC level caps range from 20-50.

    Azani Blackheart is now the highest level NPC in the game, with a cap of 55 and offset of +25. This is fairly logical, as he's an end-game boss of the Fighter's Guild questline. For some reason, Vilena Donton has a HUGE offset of +40 in the vanilla game, meaning that this old warrior is actually the toughest NPC in vanilla Oblivion. She has now been capped at 50, placing her just below Azani. Dremora Valkynaz have an offset of +0, meaning they should normally have been capped at level 30; however, I have instead capped them at 40 as I believe they should provide more challenge considering they're the toughest Dremora.

    [/size][size=4][u][b]Diverse[/b][/u][/size][size=3]

    In general, NPC level caps fall into two ranges:[/size][list]
    [*][size=3]10-20 - Common NPCs inhabiting the game world or encountered as random enemies in dungeons, such as Bandits, Marauders, Necromancers, and Conjurers.[/size]
    [*][size=3]20-30 - Tougher NPCs, like guards, Vampires, Dremora, or bosses.[/size]
    [/list]
    [/spoiler]

    [line]
    [color=#fff2cc][size=5][b]Installation[/b][/size][/color]
    [size=3]
    [/size][list=1]
    [*][size=3]Download either of the main files.[/size]
    [*][size=3]Navigate to your [color=#00ff00]Steam\SteamApps\common[/color] folder.[/size]
    [*][size=3]Add the .esp file in the download to the [color=#00ff00]\Oblivion Remastered\OblivionRemastered\Content\Dev\ObvData\Data[/color] folder.[/size]
    [*][size=3]Open the plugins.txt file in the [color=#00ff00]\Oblivion Remastered\[size=3][color=#00ff00]OblivionRemastered\[/color][/size]Content\Dev\ObvData\Data\[/color] folder.[/size]
    [*][size=3]At the bottom of the file, add the line [i][color=#00ffff]Balanced NPC Level Cap.esp[/color][/i] or [color=#00ffff][i]Diverse NPC Level Cap.esp[/i][/color] depending on the version you downloaded.[/size]
    [/list]

    [size=3]Since this mod edits a lot of NPCs, probably load it high up (if that is even possible) so that other mods can overwrite it.[/size]

    [line]
    [color=#fff2cc][size=5][b]Uninstallation[/b][/size][/color]

    [size=3]Reverse the above steps.[/size]

    [line]
    [color=#fff2cc][size=5][b]Compatibility[/b][/size][/color]

    [size=3]This mod edits a huge number of NPC records, and so will conflict with any other mods that edit the same records. Since we do not have tools for resolving conflicts yet, you're best bet is to put this mod high up in plugins.txt and hope that means that other mods can overwrite it...[/size]

    [line]
    [color=#fff2cc][size=5][b]My Mods[/b][/size][/color]

    [b][size=3][color=#ffd966]I spend a lot of time creating and supporting my mods, so any donations are gratefully received.[/color][/size][/b]

    [b][center][size=4][url=https://www.nexusmods.com/oblivion/users/13822205/?tb=mods&pUp=1]Click Here to See All of My Mods[/url][/size][/center][/b]

    [line]
