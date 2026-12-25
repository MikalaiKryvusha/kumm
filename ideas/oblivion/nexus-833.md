# [UE4SS Game Settings Loader](https://www.nexusmods.com/oblivionremastered/mods/833)

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «не хочу». [AI] Not taken, this word is the newest one. 3787 loses its loader with it: the ten minutes are to be set by a module of ours. [/AI]

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Required by 3782, 3787 and 3776 INIs. Steam 0.1.1. Better Sneak loads its own presets separately. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/833?tab=posts). Comment coverage is partial, no complete transcript.

## Original Nexus description

Nexus API 0.1.1, retrieved 2026-12-13. External material, local reference only.

    Finally updated properly. My [url=https://www.nexusmods.com/oblivionremastered/mods/1272]TesSyncMapInjector[/url] mod kinda took my attention away from this one >-> but I am back to this one to give it some needed updates and hopefully balance out work between the two.

    There are 2 paths this mod checks for configurations

    1) Oblivion Remastered\OblivionRemastered\Binaries\{Win64 or WinGDK}\OBSE\Plugins\GameSettings

    2) Oblivion Remastered\OblivionRemastered\Binaries\{Win64 or WinGDK}\GameSettings

    The fist path will only load game settings that are in the original Oblivion and also in the Unreal VOblivionInitialSettings, the second path is restriction free and will attempt to load any settings if there is a matching VOblivionInitialSettings or PhysicsSettings (Thank you [url=https://www.nexusmods.com/oblivionremastered/users/3197381]BluBalllZ[/url] for the suggestion and example code).

    [b][color=#f1c232][size=5][u]NOTE:[/u][/size][/color]
    [/b]This mod does change game settings on the construction set side if setInternalGameSettings is true in config.lua, this might cause conflicts with [url=https://www.nexusmods.com/oblivionremastered/mods/746]Game Settings Loader[/url] by [url=https://www.nexusmods.com/oblivionremastered/users/2148728]powerofthree[/url] and any esp files changing game settings too.

    [color=#f1c232][size=5][b][u]Installation:[/u][/b][/size][/color]

    I recommend manual installation for now while I figure out how to make my mods play nice with both vortex and mod organizer 2 auto installs.
    I included the file path of base oblivion directory for those that need it just follow the zip file folders or extract into the base game folder. Otherwise make sure to extract GameSettingsLoader folder into your ue4ss\Mods folder.
