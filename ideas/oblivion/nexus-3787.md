# [Longer Arrow Duration](https://www.nexusmods.com/oblivionremastered/mods/3787)

[OWNER] 26 December 2026 15:52 Minsk · «Ну и окей, значит не работает ограничение, ну и не нужно». Keep the roughly ten-minute real-time lifetime. No enforced upper bound is required. Leave the existing setting in place and add no runtime eviction code. For A4, report the count and first arrow. Verify the stress scene actually holds enough arrows for the A6 comparison. Keep the 0.4.6 control and the expiry and pickup tests.

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу». [AI] Proposed for 0.4.8. [/AI] [Issue 16](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/16), closed when a pack holds it.

✅ **Ready offline, not run in the game,** 25 December 2026, `tools/pack050/arrows.py` and `KrinikArrows.lua` on feature/mods-tail-047. Three numbers have to become 600: `ArrowDurationAfterCollideForEnv`, `ForPawns` and the setting `fArrowAgeMax`. The sixteenth arrow removes the first, `iArrowMaxRefCount`. ✅ [OWNER] 25 December 2026 14:20 Minsk, [interview 064](../../interviews/interview_064_komp_flowers_arrows.md), Q2 · «200 стрел». [AI] So the setting becomes 200, the price of 200 arrows in view is measured in the common run, case A6. [/AI] Cases A1 to A6.

🔧 **Seen in the game on 26 December 2026, trial pack t10,** ten arrows and seven in a body lie at 100 s, one of 300 s goes back into the quiver. The seconds are real ones, as he wants them, a faster world does not change them. They go at 600 s, seen at 03:07. The hidden desktop showed no median slowdown at 201. Foreground GPU cost remains open. In a separate volley all 210 remained, including the first. The maximum beyond this sample is unknown. [Report of t11](../../testcases/reports/2026-12-26_komp050_t11.md), [report](../../testcases/reports/2026-12-26_komp050_t10.md).

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Approved 13 December 13:22. Ten real minutes (600 seconds), explicit exception to world time. Check actual timer semantics. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/3787?tab=posts). Comment coverage is partial, no complete transcript.

## Original Nexus description

Nexus API 1.0, retrieved 2026-12-13. External material, local reference only.

    [color=#e06666][size=4][center][size=5]Longer Arrow Duration[/size][/center]
    [/size][/color]
    [quote][size=2]Simple tiny mod that Increases the duration arrows stick around from 1 1/2 minutes to 15 or 30 minutes[/size][/quote][size=2]

    [color=#f9cb9c]
    [/color][/size][color=#f4cccc][size=3][center][color=#f9cb9c][b]Longer Arrow Duration breakdown[/b][/color][/center][/size][/color][center][color=#f4cccc][size=2]New: 900 Seconds / 15 Minutes     | Default: 90 Seconds / 1 1/2 Minutes.
    [color=#f4cccc][size=2]New: 1800 Seconds / 30 Minutes     | Default: 90 Seconds / 1 1/2 Minutes.[/size][/color]
    [/size]
    [/color][/center][color=#f4cccc][size=3][center][/center][/size][/color][color=#e06666][size=4][b]Requirements:[/b]
    [url=https://www.nexusmods.com/oblivionremastered/mods/833]UE4SS Game Settings Loader[/url]﻿
    [/size][/color][size=4][url=https://github.com/UE4SS-RE/RE-UE4SS]UE4SS[/url][/size]

    [color=#e06666][size=4][b]My Other Mods:
    [/b][/size][/color][url=https://www.nexusmods.com/oblivionremastered/mods/3782]Marksman Fatigue Perk Rebalanced[/url][url=https://www.nexusmods.com/oblivionremastered/mods/3787]
    [/url][b][url=https://www.nexusmods.com/oblivionremastered/mods/3776]Less Alchemy Double Yield Potion Crafting[/url]﻿
    [/b][url=https://www.nexusmods.com/oblivionremastered/mods/3778]Less Arrow Corpse Return
    [/url][url=https://www.nexusmods.com/oblivionremastered/mods/3783]Slightly Higher Skill Requirements for Ranks[/url]
