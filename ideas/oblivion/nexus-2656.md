# [Smart Souls - Enhanced Soul Trapping (Smart Soul Gems)](https://www.nexusmods.com/oblivionremastered/mods/2656)

2026-12-13 · [Plan 96](../../../OblivionRemastered/plans/96_mod_queue.md). Research only for SmartSoulGems. No installation. Review English text for the RU edition, check for a matching Russian translation and reconcile with KrinikOblivionRussianLocalisation.

## [Discussion](https://www.nexusmods.com/oblivionremastered/mods/2656?tab=posts)

[AI] Public discussion review, not a complete transcript. A player reports a death-time crash under 2.0. Exact and Upgrade are not cumulative overflow. Test without a second soul-trapping mod.

## Original Nexus description

Nexus GraphQL mod 2656, version 2.0, updated 2025-06-23T13:56:24Z, retrieved 2026-12-13. External text for reference only.

    [center][size=5][b][color=#FF8C00]Smart Souls [/color][/b][/size]
    [size=3][color=#9ACD32][b]Knocking some sense into those petty souls[/b][/color][/size]
    [b]version 2.0[/b]

    [size=3][b][size=3][b]Requires[url=https://www.nexusmods.com/oblivionremastered/mods/282] [/url][url=https://www.nexusmods.com/oblivionremastered/mods/282]Oblivion Remastered Script Extender﻿[/url]﻿ [size=3][b][size=3][b]and [url=https://www.nexusmods.com/oblivionremastered/mods/4475]Address Library[/url]﻿[/b][/size][/b][/size][url=https://sfse.silverlock.org/][/url][/b][/size][/b][/size][/center]
    [b][u]Description[/u][/b]

    This OBSE64 plugin lets you customize how the soul trap and soul capture game mechanisms work. By default, the game will try to store captured souls in the smallest compatible soulgem in the inventory. This can be annoying if the smallest soulgem you have is a Grand Soulgem and the critter you killed was a rat - an utter waste.

    Smart Souls lets you chose one of the following soul trap modes to fix this issue:
    [list]
    [*]Default - Default Oblivion behaviour. Souls will be captured in the smallest soulgem in the inventory that can contain them.
    [*]Exact - Souls will only be captured in the soulgems that match their size or Azura's Star.
    [*]Upgrade - Souls will be captured in the smallest soulgem that can contain them as long as they are either empty or already contain a smaller soul.
    [/list]
    It also lets you restrict Black Soulgems to just NPC souls, allows you to capture non-NPC souls in Black Soulgems and upgrade prefilled soulgems, i.e., those that you find in chests and whatnot. All of the above can be configured in the bundled INI file which contains detailed information on every available setting.

    [b][i]Note[/i][/b]: There's only onekind of Black Soulgem in the game that can capture souls at all. It has the editorID `BlackSoulGem` and a formID of `00000192`. All other kinds of Black Soulgems found in the game are either prefilled with grand souls (meaning they can't be upgraded) or quest items.



    [u][b]Compatibility[/b][/u]

    Compatible with Steam game versions supported by the address library.



    [b][u]Credits[/u][/b]

    [color=#F4A460][i]Special thanks[/i][/color] to :[list]
    [*]Ian Patterson - For the script extender and stalwart support of Bethesda modding.
    [*]shad0wshayd3[i] [/i]- For the plugin template and kick-starting the CommonLibOB64 project.
    [*]The CommonLibOB64 contributors - For supporting an open reverse-engineering ecosystem for Oblivion Remastered.
    [/list]


    [u][b]Change Log[/b][/u]

    [spoiler][quote]
    2.0 - Add support for the address library
    1.2 - Fix bug that prevented NPC souls from being detected correctly
    1.1 – Option to allow non-NPC soulsin Black soulgems, potential fix for plugin loading failures
    1.0 – Initial release[/quote][/spoiler]
