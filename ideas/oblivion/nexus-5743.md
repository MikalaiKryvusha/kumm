# [Soul Gem Purge](https://www.nexusmods.com/oblivionremastered/mods/5743)

2026-12-13 · [Plan 96](../../../OblivionRemastered/plans/96_mod_queue.md). Research only, not selected. No installation. Review English text for the RU edition, check for a matching Russian translation and reconcile with KrinikOblivionRussianLocalisation.

## [Discussion](https://www.nexusmods.com/oblivionremastered/mods/5743?tab=posts)

[AI] Public discussion review, not a complete transcript. Purging a gem differs from accumulating charge. Comments not retrieved.

## Original Nexus description

Nexus GraphQL mod 5743, version 1.0, updated 2026-10-27T22:42:27Z, retrieved 2026-12-13. External text for reference only.

    [size=5][b]Soul Gem Purge[/b][/size]
    [i]Empty the small souls out of your Grand and Black Soul Gems, as many as you want.[/i]

    Soul trap fills whatever gem it finds, so a stray mudcrab can land in a Grand Soul Gem and a Black Soul Gem can end up holding a rat. In vanilla you're stuck with them: you either waste them on a weak enchantment or recharge, or carry them around forever. Soul Gem Purge gives you three lesser powers to get those gems back.
    [size=4][b]
    Features[/b][/size]
    [list]
    [*][b]Three lesser powers[/b], added to your spells automatically:
    [list]
    [*][b]Purge Lesser Souls[/b]: Petty and Lesser souls [/*]
    [*][b]Purge Common Souls[/b]: Common souls [/*]
    [*][b]Purge Greater Souls[/b]: Greater souls [/*]
    [/list][/*]
    [*][b]You choose how many.[/b] Casting a power opens the game's own quantity slider, the same one used to sell or pick up part of a stack. It goes from 1 to the number of gems you carry with that size of soul. Pick a number, press OK, and that many come back empty. [/*]
    [*][b]Grand and Black Soul Gems[/b] both work. Each gem comes back as the same kind of gem it was. When you purge only some of them, Black Soul Gems are emptied first, since they're the harder ones to come by. [/*]
    [*]Works on souls you trapped yourself and on pre-filled gems found as loot. [/*]
    [*][b]Grand souls are never touched[/b], and neither are Azura's Star or the smaller gem sizes. [/*]
    [*][b]Cancel changes nothing.[/b] [/*]
    [*]Lesser powers: [b]unlimited uses, no magicka cost[/b]. [/*]
    [/list][size=4][b]Requirements[/b][/size]
    [list]
    [*][url=https://www.nexusmods.com/oblivionremastered/mods/282]OBSE64[/url] 0.2.2 or newer; launch the game with [b]obse64_loader.exe[/b] [/*]
    [/list]Game Pass and Epic are not supported.
    [size=4][b]
    Installation[/b][/size]

    Install with a mod manager, or extract the archive into your game folder ([i]...\steamapps\common\Oblivion Remastered\[/i]). You should end up with:
    [list]
    [*]OblivionRemastered\Content\Dev\ObvData\Data\SoulGemPurge.esp [/*]
    [*]OblivionRemastered\Binaries\Win64\OBSE\Plugins\SoulGemPurge.dll [/*]
    [/list]Make sure [b]SoulGemPurge.esp[/b] is enabled in your load order (mod managers do this for you; manually, add the line [b]SoulGemPurge.esp[/b] to plugins.txt in the Data folder). The powers are added the first time you load a save with the mod. [size=4][b]Uninstall[/b][/size] Delete the two files and remove SoulGemPurge.esp from your load order.
    [size=4][b]
    Compatibility[/b][/size]
    [list]
    [*]Doesn't edit any vanilla records, so it should work alongside other mods. (Report any bugs if not)[/*]
    [*]Mods that add their own soul gems aren't covered; only the vanilla Grand and Black Soul Gems are. [/*]
    [/list][size=4][b]Troubleshooting
    [/b][/size]If a power says it needs its OBSE64 plugin, the game wasn't started with obse64_loader.exe. For anything else, check [i]OblivionRemastered\Binaries\Win64\OBSE\Plugins\SoulGemPurge.log[/i] and include it in your bug report.
