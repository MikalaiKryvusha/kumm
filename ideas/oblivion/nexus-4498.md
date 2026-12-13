# [SpellSneak](https://www.nexusmods.com/oblivionremastered/mods/4498)

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Approved 13 December 13:34. Magic sneak bonus when undetected. Comments report hit-related crashes in some installations. Review actual logs, no intentional crash reproduction. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/4498?tab=posts). Comment coverage is partial, no complete transcript.

## Original Nexus description

Nexus API 1.0.3, retrieved 2026-12-13. External material, local reference only.

    [b][size=4]Overview
    [/size]
    SpellSneak [/b]is a mod that introduces sneak attacks for spells.

    When the player is sneaking and undetected, spell attacks will deal additional damage to targets, similar to existing melee and ranged sneak attacks.

    Since spells are capable of significantly more single-hit damage than other types of attacks, damage multipliers start out lower and reaching higher multipliers requires significant investment.

    Every 25 points in Destruction or Sneak increases spell sneak attack damage by +0.25x.
    E.g., on a Magical Sneak Attack:
    [list]
    [*]A Novice in both Destruction and Sneak will not deal any additional damage.
    [*]An Apprentice in Destruction who is a Journeyman in Sneak will deal 1.75x damage.
    [*]A Master of both Destruction and Sneak will deal 3x damage.
    [/list]
    UE4SS is required!

    Big thanks to [url=https://next.nexusmods.com/profile/MadAborModding]MadAborModding[/url] and [url=https://next.nexusmods.com/profile/Kemperer]Kemperer[/url] for their extremely useful and informative code snippets and to the folks in the Oblivion Remastered Modding Community Discord for helping to puzzle out how to do some things in UE4SS.

    [size=4][b]Installation
    [/b][/size][size=3]
    [/size][size=2]Option 1: Use Vortex or another mod manager.  Files should go where they need to be.
    Option 2: Locate your game directory (for steam, you can right click the game in your library and select Manage > Browse Local Files) and extract the contents of the zip file into that directory.  To verify, you should have a "SpellSneak" directory at <Game Directory>\OblivionRemastered\Binaries\Win64\ue4ss\Mods\SpellSneak[/size]

    [b][size=4]Configuration
    [/size][/b][size=3]
    [/size][size=2]Config values are available at <Game Directory>\OblivionRemastered\Binaries\Win64\ue4ss\Mods\SpellSneak\Scripts\SpellSneakConfig.lua

    [code]﻿  -- Whether to use modified skill values to calculate
      -- spell crit multipliers instead of base values.
      -- This allows buffs to your skills (including values > 100)
      -- to influence your sneak attack multiplier.
      -- Default: false

      Config.UseModifiedAVs = false

      -- The maximum amount of additional multiplier
      -- that can be gained from increasing skill levels
      -- Add +1 to this value to obtain the in-game
      -- crit multiplier.
      -- Default: 2.0 (i.e., 3x crit mult at 100 Destruction + 100 Sneak)

      Config.MaxCritMult = 2.0

      -- The "damage dealt" multiplier for your chosen difficulty.
      -- Vanilla multipliers are:
        -- Novice:     6.0
        -- Apprentice: 3.5
        -- Adept:      1.0
        -- Expert:     0.286
        -- Master:     0.167
      -- Note that if you are using a difficulty mod, such as BetterDifficulty,
      -- these values may be different.

      Config.DifficultyMultiplier = 1.0
    [/code][/size]

    [b][size=4]Issues / Compatibility / Workarounds
    [/size][/b][size=3]
    [/size][size=2]SpellSneak should be broadly compatible with most mods, including those that add additional spells.

    If you are using a mod that allows attributes to be leveled beyond 100 using modifiers, such as [url=https://www.nexusmods.com/oblivionremastered/mods/2445]Simple Uncapped Skills[/url], you will need to set the config value "Config.UseModifiedAVs" to true for your damage multipliers to be calculated correctly.  You may also wish to adjust "Config.MaxCritMult" if you want those higher values to increase the multiplier beyond 3x.

    Users of [url=https://www.nexusmods.com/oblivionremastered/mods/4242]Mad Spell Pack[/url] may experience an issue where sneak attacks deal damage normally, but the "Magical Sneak Attack for <mult> damage!" message is not visible.  While there is not a direct fix for this issue, it can be circumvented by using an alternative notifications display mod, such as [/size][url=https://www.nexusmods.com/oblivionremastered/mods/2697][size=2]Kwa Stacking Notifications [/size][/url][size=3]

    [/size][size=2]Users of [url=https://www.nexusmods.com/oblivionremastered/mods/1098?tab=description]Supreme Magicka[/url] may wish to disable that mod's implementation of sneak attacks while using SpellSneak.  This can be done with the following console command:
    [code]obvConsole set SMQuest.bDisableSneakAttacks to 1[/code][/size][size=2]

    If you are still using a version of Oblivion Remastered earlier than 1.1 and would like to use SpellSneak, this is possible, but you will need to make a small change to main.lua line 34, replacing:
    [code]﻿    KismetLibrary:ExecuteConsoleCommand(playerController.player, command, playerController, true)
    [/code]with:
    [code]﻿    KismetLibrary:ExecuteConsoleCommand(playerController.player, command, playerController)
    [/code][b]
    [/b]


    [/size]
