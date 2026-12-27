# [Unlimited Rings Redux](https://www.nexusmods.com/oblivionremastered/mods/2457)

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Owner wants a fixed four rings, no selection menu. Redux omits player enchantments and modded rings, hides visuals. Do not silently include the full configurable edition. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/2457?tab=posts). Comment coverage is partial, no complete transcript.

## Original Nexus description

Nexus API 1.0.4, retrieved 2026-12-13. External material, local reference only.

    [size=3]To maintain balance, this version reintroduces a configurable ring limit through scripting. You can choose how many rings your character is allowed to wear—from modest increases to full freedom.[/size]

    [b][size=4]Important Notes:[/size][/b]
    [list]
    [*][size=3]This mod [b]only works with vanilla rings[/b]. (i.e., rings that exist in the Construction Set).[/size]
    [*][size=3][b]Pre-made[/b] and [b]pre-enchanted[/b] rings are fully supported.[/size]
    [*][size=3][b]﻿Custom-enchanted[/b] rings made by the player are [b]not[/b] affected by this mod.[/size]
    [*][size=3][b]Mod-added[/b] rings will [b]not[/b] be affected unless they are manually added to this mod.[/size]
    [*][size=3]It [b]removes the visual appearance of equipped rings[/b] on the player’s hands—you won't be able to see them anymore, even if equipped.[/size]
    [/list][b]
    [size=4]Available Limits:[/size]
    [/b][size=3]2, 4, 6, 8, 10, 20, or [/size][b][size=3]Unlimited[/size]

    [b][size=4]Features:[/size][/b][list]
    [*][size=3]Equip more rings than in vanilla Oblivion Remastered[/size]
    [*][size=3]Fully automated and script-driven[/size]
    [*][size=3]No setup required, just install and play[/size]
    [*][size=3]Optional limits for better balance[/size]
    [*][size=3]Limit selection menu appears automatically when you load the game for the first time[/size]
    [/list][/b]
    [size=3]This version is fully automatic—just install, enable, and play. The ring limit selection menu will appear automatically when you load into the game.
    To reset your selection, you can run the command "StartQuest RingConfigQuest" in the ObvConsole to reselect the number of rings or remove and re-add [i]UnlimitedRingsRedux.esp[/i] in your Plugins.txt file.
    [/size]
    [b][size=4]Manual Installation:[/size][/b]
    [size=3][b]   ﻿1. [/b]Extract the mod's [b]ZIP file[/b] into the game's [b]Data[/b] directory. The default installation paths are:
       ﻿   ﻿Steam:
       [color=#ffd966]   ﻿   ﻿C:[/color][color=#ffd966]\Program Files (x86)\Steam\steamapps\common\Oblivion Remastered\OblivionRemastered\Content\Dev\ObvData\Data
    [/color]   ﻿   ﻿Gamepass:
    [color=#ffd966]   ﻿   ﻿   ﻿C:\XboxGames\The Elder Scrolls IV- Oblivion Remastered\Content\OblivionRemastered\Content\Dev\ObvData\Data[/color]
    [b]   ﻿2. [/b]After extracting you should see the mod's .esp file in the same directory as your Plugins.txt.
    [b]   ﻿3. [/b]Edit Plugins.txt, adding the name of the plugin to the list, should looks like this:
    [/size]
    [quote][size=3]﻿Oblivion.esm
    DLCBattlehornCastle.esp
    DLCFrostcrag.esp
    DLCHorseArmor.esp
    DLCMehrunesRazor.esp
    DLCOrrery.esp
    DLCShiveringIsles.esp
    DLCSpellTomes.esp
    DLCThievesDen.esp
    DLCVileLair.esp
    Knights.esp
    AltarESPMain.esp
    AltarDeluxe.esp
    AltarESPLocal.esp
    UnlimitedRingsRedux.esp[/size][/quote]
    [b][size=4]Compatibility:[/size][/b]
    [size=3]This mod may conflict with any other mod that alters how rings are equipped.[/size]

    [b][size=4]Credits:[/size][/b]
    [size=3]This mod is a port of [/size][b]Unlimited Rings[/b][size=3] by [/size][i]Qazaaq[/i][size=3], originally based on [/size][i]Unlimited Rings 1.0[/i][size=3] by [/size][i]timmypod[/i][size=3].[/size]

## Full 0.5.0 · native four-ring investigation

[OWNER] 21 December 2026 17:26 Minsk · «нельзя было мод сделать номмально, иболированно, чтобы он просто переопределял нативное ограничение внутри игры?» · «Именно» in response to investigating an isolated native implementation first. The approved behavior remains four rings. The fifth request must leave the existing set intact until the player removes one. No replacement menu.

**Verified in the staged 0.4.1 files.** The current implementation is a Krinik adaptation of Mandrasath’s [Unlimited Rings Redux](https://www.nexusmods.com/oblivionremastered/mods/2457). The console helper comes from GodschildGaming’s [Dynamic Magic Crafting](https://www.nexusmods.com/oblivionremastered/mods/3484). The pack does not include that mod’s enchanting system. See the [credits](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/blob/launcher-v0.5.0/README.md) and [equipping evidence](../../bugs/166_DONE_komp_ring_slots.md).

In the local 0.4.1 catalog, all four Full combinations include UnlimitedRingsRedux.esp, the ring main.lua, OBRConsole.lua, worn.dll and KrinikFourRings.dll. None of the four Fixed variants contains that set. The ESP SHA-256 is 6f095595e92ae10b8a46dffcd285cd218f6457ffb5fe9c0d7b067bc1526f1727. Counted 263 CLOT entries. All 263 clear the 0xC0 ring mask in BMDT and link to distinct scripts via SCRI. There are also 265 SCPT, 264 GLOB and two QUST records. Both DLLs reference the ESP name. Source landmarks in the local pack040 tools are rings113.py (selection and BMDT rewrite), worn117.cpp (reduxRing reads the attached script’s file), four_rings.hpp (atLimit rejects a fifth before equip). [Classic equipment slots](https://cs.uesp.net/wiki/GetEquippedObject) are a reference for the two ring positions. The remaster's actual conflict handling still needs a controlled test.

**Hypothesis.** A self-contained OBSE64 plugin can preserve the original item records and control only player ring conflicts. The current native check proves early refusal, not third and fourth native equips. Removing the ESP alone loses identification. Do not remove the released implementation from a player's installation to test this.

**Decision, 21 December 2026 17:29–17:30 Minsk.** Replace this dependency in Full 0.5.0 with our own native implementation. The [approved scope](../../plans/82_EPIC_native_four_rings.md) and [first investigation](../../plans/83_epic82_phase1_native_slots.md) supersede earlier exploratory checklists. Keep 0.4.1 intact.

### Two positions per hand · design option

[OWNER] 21 December 2026 17:28 Minsk · «или было бы правильнее ввести в игру слоты дополнительные: на два пальца правой руки и два пальца левой руки?» Two positions per hand in the planned implementation. Specific fingers and labels remain open. No new menu decision.

[AI] First prove two stock positions plus one additional position per hand managed inside the plugin. Four equipped instances must apply their own effects exactly once. Derive visible placement from that state. Removing one ring frees only its position. Test equipping a replacement into that position and persistence across a cold reload. Never borrow unrelated armor slots. Compare with extending native slots only if a verified engine extension supports the same cases. Capture first and third person and inventory preview with bare hands, gauntlets, weapon drawn and after appearance changes. Record the compatibility and frame cost separately.

[Ring Visibility Fix](https://www.nexusmods.com/oblivionremastered/mods/5871?tab=description) describes two-ring attachment and reload bugs in the remaster. This is a research lead on rendering. It does not demonstrate four equipped rings or provide approval to add a dependency.

**Replaced in 0.5.0 since 25 December 2026** by KrinikOblivionFourRings, [plan 83](../../plans/83_epic82_phase1_native_slots.md). Seen in the game: this mod marks all four rings with the right hand, and its call of the console did not switch the mark of the achievements off.
