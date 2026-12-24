# [Dynamic Magic Crafting](https://www.nexusmods.com/oblivionremastered/mods/3484)

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Approved by Nikolai 13 December 13:12. Logarithmic diminishing returns, all five agreed limits, no zero fees. Users reported scaling spells but unchanged enchantments. Check both altar paths. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/3484?tab=posts). Comment coverage is partial, no complete transcript.

[OWNER] 2026-12-12 22:45 Minsk · Nikolai wants this subject to compatibility. Scope if included is Full RU and EN. No installation at the time of this decision. [Batch decisions](../../../OblivionRemastered/researches/92_mod_report.md). <!-- attribution-ok: OblivionRemastered/researches/92_mod_report.md, December 12 owner decision log, and KUMM commit 70a1c81a -->

Played list line 65. Compare magic limits with Better Enchanting, including Intelligence 50, 100 and above 100. Inspect UE4SS registration, saved settings and UI.

**13 December · [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md).** Separate evaluation, outside the main candidate. Lua callback stand confirmed stock settings zero both gold multipliers at 100 intelligence. Built a separate spells-only variant and verified three slider values at 50, 100 and 150 with test doubles. No in-game altar result.

[OWNER] 2026-12-13 · [Discussion and decision record](../../../OblivionRemastered/researches/99_komp_choices_ru.md). Target a grand enchantment limit of 800 and spell limits 200/200/240 at Intelligence 100. Continue growth with diminishing returns. Both crafting fees fall to a small positive fixed price at 100 and stay there. Ten gold is illustrative. Curve and implementation open. No deployment.

[OWNER] 12:22 Minsk · «а других камней объем тоже пересчитываться буедт? хотелось бы». Recalculate all five enchantment limits. [AI] Preserve Better Enchanting ratios at 100 Intelligence: 120, 160, 240, 400, 800. No change to weapon charge economy implied.

[OWNER] 12:22–12:23 Minsk · «и звезды азуры?» · «и темных камней?». Include Azura's Star and ordinary black soul gems. [AI] In Oblivion.esm the SLCP byte is 5 for 00000193, 00000192, 0001EC14, 000382E0 and 00015B8E. Apply the limit of the actual trapped soul. Keep special quest items such as 00015208 separate.

## Original Nexus description

Nexus API 0.0.8, retrieved 2026-12-13. External material, local reference only.

    [color=#ffd966][b][size=6][center]~ Description ~[/center]
    [/size][/b][/color]This mod dynamically scales Constant Enchant Effects, Effect Magnitude, Effect Area and Effect Duration by the players intelligence stat. The scaling is as follows
    DefaultValue*((Player's Int/100)*2) for example magnitude is 100 by default, using the formula if the player has 50 intelligence then the output is 100 though if the player has 100 intelligence the new max magnitude is 200.

    These values can be change in config.lua. You can limit the scaling or even disable it if you just want to set the values.
    [color=#ffd966][size=6][b][center]~ Installation ~[/center][/b][/size][/color]Install into your ue4ss mods folder in WinGDK\ue4ss\mods or Win64\ue4ss\mods. Example for steam install path:
    [u][color=#ffff00][code]﻿C:\Program Files (x86)\Steam\steamapps\common\Oblivion Remastered\OblivionRemastered\Binaries\Win64\ue4ss\Mods[/code][/color][/u]
    [color=#ffd966][size=6][b][center]~ Credits ~[/center][/b][/size][/color][url=https://www.nexusmods.com/oblivionremastered/users/52013341]odashikonbu[/url] for their [url=https://www.nexusmods.com/oblivionremastered/mods/2205]Console Framework UE4SS
    [/url]waterface in the xSE RE discord for pointing out the internal settings for spell making.

## Verdict of the audit, epic 180, 24 December 2026: the mod is not in the pack, its folder holds our four rings

> Read whole by the seat lua046, `main.lua`, `OBRConsole.lua` and the exports of `worn.dll` as they lie in 0.4.4.

- **Nothing of Dynamic Magic Crafting works in Full.** Of its archive only `OBRConsole.lua` is left, 20 lines that send a console command. `main.lua` and `worn.dll` are ours, KrinikFourRings 1.0.0 build 1, from `tools/pack040/ring116.lua` and `ring128.py`. The limits of the altars belong to KrinikOblivionMagicAltars since 0.4.5. The guide does not name 3484, that is right.
- **No second thread.** `ExecuteWithDelay` stands in a branch for a UE4SS without `ExecuteInGameThreadWithDelay`. Every variant brings UE4SS 4.0.0, which has it. The way through the file `worn.tmp` is dead too, `worn.dll` exports `scan_memory`.
- **When it works:** a click in the inventory, a new inventory window, a travel. No timer, no frame.
- **Verdict: repair, small.** The dead branches go when the module gets a home and a folder of its own name, finding 15 of the [architecture review](../../testcases/reports/2026-12-24_komp045_architecture.md). No hurry, the player sees no difference, and [epic 82](../../plans/82_EPIC_native_four_rings.md) replaces the module altogether.
- **Not measured:** a click on a thing walks through the whole inventory in Lua until it finds it. With hundreds of things that may be felt. Measure one click in a full bag before epic 82 or drop the question with it.
