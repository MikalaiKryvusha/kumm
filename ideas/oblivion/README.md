# Oblivion mod ideas

[Native four rings](../../plans/82_EPIC_native_four_rings.md) supersedes [Redux](nexus-2457.md) for the planned Full 0.5.0. Preserve the published build.

[Steam achievements in Full 0.5.0](../../plans/komp050_achievements.md) · [Baka](nexus-145.md) and [Universal](nexus-125.md) are alternatives for evaluation. No installation decision yet.

[Mainspring Loader](nexus-5799.md) · [Quickbar](nexus-5803.md) · [Nexus coverage](nexus_coverage.md). [OWNER] 20 December 2026 14:46 Minsk · «там на нексусе еще есть раздел комментариев, там часто много полезного люди пишут, и я просил вести это в досье по всем нашим модам». For each mod read its description and Posts including replies. Keep original text locally outside the public tree, record date, page coverage, issues and author responses here. Mark partial coverage explicitly, including hidden replies. Refresh when reviewing a version or a reported issue.

13 December. [Plan 96 test results](../../../OblivionRemastered/researches/98_plan96_results.md) · [Choices and comparisons](../../../OblivionRemastered/researches/97_plan96_choices.md). Full candidates remain private. The 647-file installation belongs to that historical run. See [current state](../../STATUS.md) for the active build.

One note per proposed Nexus mod. Record effects, observed overlaps, the chosen integration path and defects in its note. Use the [current owner decisions](../../../OblivionRemastered/researches/92_mod_report.md) for the next Full batch. The [historical catalog](../../games/OblivionRemastered/PACK_CANDIDATES.md) records earlier choices.

[OWNER] 2026-12-13 01:01 Minsk. Prefer the broader mod in overlapping areas. Adapt the narrower mod to retain its requested features. Base wilderness work on ORWO Unleveled 1.6 and verify the resulting records and encounters. [Field comparison and integration priorities](../../../OblivionRemastered/researches/92_mod_report.md#приоритет-при-совмещении-модов). <!-- attribution-ok: OblivionRemastered/plans/96_mod_queue.md, December 13 selection and Animals decisions -->

The [original owner brief](28_oblivion_krinik_additional_mod_candidates.md) preserves the initial list.

## Does a player have it

Before a mod is proposed to Nikolai, its line here is read. The table is written by one command after every release, by the lists of mods of the public packs and by his words of 12 to 14 and of 23 December 2026:

`python -B -I -X utf8 testcases/tools/komp_cards.py <public repository> [mods.json of the next pack] write`

A card stays a dossier of its mod and never gets a DONE in its name, the numbered ideas beside the cards do.

<!-- komp_cards -->
| Nexus ID | Mod | Does a player have it |
|---:|---|---|
| 18 | [No Hit Marker](nexus-18.md) | since 0.3.0 or earlier |
| 27 | [Ultra Plus for Oblivion](nexus-27.md) | in no pack, no decision written down |
| 58 | [Difficulty Slider Fixed](nexus-58.md) | our own: KrinikOblivionDifficultySettings, 0.4.3 |
| 99 | [Unleveled Item Rewards](nexus-99.md) | in no pack, no decision written down |
| 108 | [H.U.E - Handmade Unique Eyes](nexus-108.md) | since 0.3.0 or earlier |
| 125 | [Universal Achievement Unblocker](nexus-125.md) | in no pack, no decision written down |
| 145 | [Baka Achievement Enabler](nexus-145.md) | in no pack, no decision written down |
| 157 | [Balanced Unleveled Rewards - Remastered](nexus-157.md) | he does not take it: 13 December |
| 164 | [Better Reticle](nexus-164.md) | since 0.3.0 or earlier |
| 177 | [No Vignettes](nexus-177.md) | since 0.3.0 or earlier |
| 182 | [Balanced NPC Level Cap - Remastered](nexus-182.md) | he does not take it: 13 December, levels of our own |
| 219 | [Quest NPCs Run OBR](nexus-219.md) | since 0.3.0 or earlier |
| 221 | [Leveled Creature and Item Diversity](nexus-221.md) | since 0.3.0 or earlier |
| 222 | [Better Infoboxes](nexus-222.md) | since 0.3.0 or earlier |
| 234 | [NPC Socialization Tweaks](nexus-234.md) | he does not take it: 25 December |
| 256 | [Staffed - Staves and Weapons Charge Increased](nexus-256.md) | since 0.3.0 or earlier |
| 258 | [Adjusted Timescale](nexus-258.md) | since 0.3.0 or earlier |
| 259 | [No Starting Map Markers](nexus-259.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December |
| 281 | [Valuable Clutter](nexus-281.md) | since 0.3.0 or earlier |
| 286 | [Simple Faster Horses](nexus-286.md) | in no pack, no decision written down |
| 304 | [Ayleid Mana Wells](nexus-304.md) | in no pack, no decision written down |
| 309 | [Better Oblivion Crisis - Daedra Roam Wilderness - OBR](nexus-309.md) | 🎯 he wants it, in no pack: for 0.5.0, 25 December, rare Daedra |
| 321 | [Enemy's Weapon Stays on Corpse](nexus-321.md) | since 0.3.0 or earlier |
| 353 | [Body Type Selector](nexus-353.md) | in no pack, no decision written down |
| 377 | [Guaranteed Magic Experience](nexus-377.md) | our own: KrinikCast, 0.4.0 |
| 384 | [Alternative Sprint](nexus-384.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December, he looks at it first |
| 445 | [Young Textures Revamped](nexus-445.md) | since 0.3.0 or earlier |
| 473 | [NL-Tag Remover](nexus-473.md) | since 0.3.0 or earlier |
| 479 | [Additional Map Markers](nexus-479.md) | since 0.3.0 or earlier |
| 496 | [Alchemy Overhaul](nexus-496.md) | since 0.4.0 |
| 524 | [Improved Graveyard](nexus-524.md) | in no pack, no decision written down |
| 567 | [Auto Upgrade Leveled Items](nexus-567.md) | since 0.3.0 or earlier |
| 604 | [No More Milk Drinkers](nexus-604.md) | in no pack, no decision written down |
| 609 | [Classic Blackwood Company Armor](nexus-609.md) | since 0.4.0 |
| 673 | [Younger Dunmer Lady Head Mesh](nexus-673.md) | since 0.3.0 or earlier |
| 698 | [Shadowmere DB Saddle Fix](nexus-698.md) | since 0.4.0 |
| 706 | [Ascension Remastered - Vanilla-Plus Loot and Balance](nexus-706.md) | in no pack, no decision written down |
| 732 | [Higher Thieves' Guild Fence Amounts](nexus-732.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December |
| 791 | [Climates Revised](nexus-791.md) | since 0.3.0 or earlier |
| 833 | [UE4SS Game Settings Loader](nexus-833.md) | he does not take it: 25 December |
| 855 | [Ruins of Sutch](nexus-855.md) | since 0.4.0 |
| 944 | [Colored World Map 8K-4K](nexus-944.md) | in no pack, no decision written down |
| 998 | [Finger of the Mountain Fix](nexus-998.md) | he does not take it: 23 December |
| 1098 | [Supreme Magicka](nexus-1098.md) | in no pack, no decision written down |
| 1102 | [Essential Quest NPCs](nexus-1102.md) | in no pack, no decision written down |
| 1119 | [Auto Local Map - Smarter Map Opening](nexus-1119.md) | since 0.3.0 or earlier |
| 1129 | [Lumen Remastered](nexus-1129.md) | in no pack, no decision written down |
| 1201 | [Slow Motion Shortcut Wheel](nexus-1201.md) | since 0.4.1 or earlier, listed since 0.4.6 |
| 1206 | [Press Space To Confirm (Enter Rebind)](nexus-1206.md) | since 0.3.0 or earlier |
| 1212 | [M To Close Map](nexus-1212.md) | since 0.3.0 or earlier |
| 1228 | [Xorberax’s Attack-Cancelling](nexus-1228.md) | since 0.4.0 |
| 1272 | [UE4SS TesSyncMapInjector](nexus-1272.md) | since 0.4.0 |
| 1284 | [Realistic High Quality Skin](nexus-1284.md) | since 0.3.0 or earlier |
| 1365 | [More Enemies](nexus-1365.md) | he does not take it: 13 December |
| 1414 | [Skill Leveling XP Curvature Increased](nexus-1414.md) | since 0.3.0 or earlier |
| 1433 | [High Quality Underwear and Color Options](nexus-1433.md) | since 0.3.0 or earlier |
| 1458 | [RaceMenu Utilities](nexus-1458.md) | our own: KrinikOblivionCharacterSaver, 0.4.0 |
| 1464 | [A More Complete World Map 8K - 4K](nexus-1464.md) | in no pack, no decision written down |
| 1496 | [Better Cyrodiil Travel](nexus-1496.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December |
| 1614 | [Ultra Quality 8K Body Textures - Imperials](nexus-1614.md) | since 0.3.0 or earlier |
| 1659 | [Faster Sleep and Wait – OBSE](nexus-1659.md) | since 0.3.0 or earlier |
| 1671 | [Colovian Cuts - Hairstyles with Physics](nexus-1671.md) | in no pack, no decision written down |
| 1701 | [Not so deadly trap](nexus-1701.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December, campfires alone |
| 1791 | [Guards Revised](nexus-1791.md) | he does not take it: 13 December |
| 1797 | [Wither's Lodge](nexus-1797.md) | 🎯 he wants it, in no pack: for 0.5.1, 25 December |
| 1834 | [County Gates](nexus-1834.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December |
| 1846 | [Oblivion Damage Formula And Magicka Cost Skills Scaling Uncapper (OBSE)](nexus-1846.md) | since 0.3.0 or earlier |
| 1921 | [Better Sneak](nexus-1921.md) | our own: KrinikOblivionStealth, 0.4.3 |
| 1962 | [Shadows Reworked (with fog reduction)](nexus-1962.md) | in no pack, no decision written down |
| 1971 | [Enhanced Light Radius (View Distance)](nexus-1971.md) | our own: KrinikOblivionGraphics, 0.4.2 |
| 2060 | [Precise Soul Gem Capture OBSE - ASI](nexus-2060.md) | in no pack, no decision written down |
| 2118 | [Lived In - Imperial Waterfront](nexus-2118.md) | he does not take it: 4405 holds all four of Lived In |
| 2189 | [Unchainned Textures](nexus-2189.md) | in no pack, no decision written down |
| 2195 | [Dungeon Detection Fix](nexus-2195.md) | since 0.4.5 |
| 2207 | [ORWO - Oblivion Remastered Wilderness Overhaul](nexus-2207.md) | 🎯 he wants it, in no pack: for 0.5.0, 25 December |
| 2225 | [Little Locations](nexus-2225.md) | since 0.4.0 |
| 2228 | [Dynamic AI Behavior - Animals](nexus-2228.md) | 🎯 he wants it, in no pack: for 0.5.0, 25 December |
| 2269 | [Descension - Vanilla-Plus Loot Balance](nexus-2269.md) | he does not take it: 25 December |
| 2303 | [Rabbit’s Real Lights and Landscapes](nexus-2303.md) | our own: KrinikOblivionGraphics, 0.4.2 |
| 2357 | [Sheep](nexus-2357.md) | he does not take it: 25 December, the price of a sheep |
| 2369 | [Which Key OB64](nexus-2369.md) | in no pack, no decision written down |
| 2440 | [Delete Spells - OBSE - ASI](nexus-2440.md) | since 0.4.1 or earlier, listed since 0.4.6 |
| 2457 | [Unlimited Rings Redux](nexus-2457.md) | since 0.4.0 |
| 2466 | [Ultimate Bandit Overhaul](nexus-2466.md) | he does not take it: 13 December |
| 2471 | [Frostcrag Spire](nexus-2471.md) | since 0.4.0 |
| 2499 | [Simple Creature Level Cap](nexus-2499.md) | he does not take it: 13 December, levels of our own |
| 2520 | [Less Bulky Fur Armor](nexus-2520.md) | in no pack, no decision written down |
| 2522 | [Smooth Beautiful Faces](nexus-2522.md) | in no pack, no decision written down |
| 2570 | [Reduced Procedural Slope Leaning](nexus-2570.md) | since 0.3.0 or earlier |
| 2656 | [Smart Souls - Enhanced Soul Trapping (Smart Soul Gems)](nexus-2656.md) | our own: KrinikOblivionSmartSoulGems, 0.4.5 |
| 2716 | [More expensive books](nexus-2716.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December |
| 2727 | [Cluttered Bruma](nexus-2727.md) | 🎯 he wants it, in no pack: for 0.5.1, 25 December, he looks at it first |
| 2745 | [Bow Headshot UE4SS (fix 1x sneak damage WIP)](nexus-2745.md) | our own: KrinikOblivionCombat, 0.4.3 |
| 2792 | [Responsive Combat AI](nexus-2792.md) | 🎯 he wants it, in no pack: for 0.5.0, 25 December |
| 2821 | [Brighter Torches](nexus-2821.md) | since 0.3.0 or earlier |
| 2852 | [Rabbit’s Real Lights Imperial City](nexus-2852.md) | since 0.3.0 or earlier |
| 2892 | [Unmarked Locations Pack - Imperial City Isle](nexus-2892.md) | 🎯 he wants it, in no pack: for 0.5.1, 25 December |
| 2954 | [Alchemy Menu Enhanced](nexus-2954.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December, our own |
| 2967 | [Valuable Clothing and Jewelry](nexus-2967.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December |
| 2973 | [Enhanced Goblin Wars](nexus-2973.md) | 🎯 he wants it, in no pack: for 0.5.0, 25 December |
| 2998 | [Player Camera – Stop Looking at My Back](nexus-2998.md) | since 0.3.0 or earlier |
| 3100 | [Lumière - Lights of Cyrodiil](nexus-3100.md) | since 0.3.0 or earlier |
| 3125 | [Lived In - Imperial Dock](nexus-3125.md) | he does not take it: 4405 holds all four of Lived In |
| 3170 | [Dark Brotherhood - Infinitum](nexus-3170.md) | since 0.4.0 |
| 3200 | [Unlimited Shop Investments](nexus-3200.md) | since 0.4.0 |
| 3233 | [HD Reworked Iron Armor](nexus-3233.md) | since 0.3.0 or earlier |
| 3264 | [Fighter's Guild - Infinitum](nexus-3264.md) | since 0.4.0 |
| 3289 | [Better Dialogue Menu, and Dialog UI Tweaks beside it](nexus-3289.md) | our own: KrinikOblivionDialogueNames, 0.4.3, the name alone |
| 3354 | [KillSlowMotion](nexus-3354.md) | our own: KrinikOblivionSlowMotion, 0.4.1 |
| 3371 | [Arena - Infinitum](nexus-3371.md) | since 0.4.0 |
| 3395 | [HD Reworked Ebony Armor](nexus-3395.md) | since 0.3.0 or earlier |
| 3433 | [Lanterns of Cyrodiil](nexus-3433.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December |
| 3484 | [Dynamic Magic Crafting](nexus-3484.md) | our own: KrinikOblivionMagicAltars, 0.4.5 |
| 3488 | [Lived In - Imperial Gateway](nexus-3488.md) | he does not take it: 4405 holds all four of Lived In |
| 3529 | [Thieves Guild - Infinitum](nexus-3529.md) | since 0.4.0 |
| 3734 | [Mages Guild - Infinitum](nexus-3734.md) | since 0.4.0 |
| 3776 | [Less Alchemy Double Yield Potion Crafting](nexus-3776.md) | he does not take it: 25 December, his chain of bottles |
| 3782 | [Marksman Fatigue Perk Rebalanced](nexus-3782.md) | he does not take it: 25 December, a reference for our Marksman |
| 3786 | [Map Icon Completion Markers](nexus-3786.md) | he does not take it: not for now, 23 December |
| 3787 | [Longer Arrow Duration](nexus-3787.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December |
| 3795 | [Dynamic Fog Control](nexus-3795.md) | since 0.4.0 |
| 3858 | [Radiant Mages Guild Dungeon Quests](nexus-3858.md) | since 0.4.0 |
| 3876 | [Pell's Gate - Quaint addon](nexus-3876.md) | 🎯 he wants it, in no pack: for 0.5.1, 25 December |
| 3904 | [HD Reworked Khajiits](nexus-3904.md) | since 0.3.0 or earlier |
| 3944 | [Vicious Trolls Sound Replacer Remastered](nexus-3944.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December |
| 3950 | [Playful Flame Atronach Sound Replacer Remastered](nexus-3950.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December |
| 3965 | [Magic Skill Leveling Fixed](nexus-3965.md) | since 0.3.0 or earlier |
| 3967 | [Wayshrines - Quaint addon](nexus-3967.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December |
| 3987 | [Fix Character Glow](nexus-3987.md) | since 0.3.0 or earlier |
| 4015 | [Rabbit’s Real Lights West Weald Inn](nexus-4015.md) | since 0.3.0 or earlier |
| 4028 | [ORWO - Ghosts and Spirits](nexus-4028.md) | 🎯 he wants it, in no pack: for 0.5.0, 25 December |
| 4040 | [Max Possible Oblivion Gates](nexus-4040.md) | 🎯 he wants it, in no pack: for 0.5.0, 25 December, a limit and seven days |
| 4041 | [No Chameleon Visual Effect](nexus-4041.md) | our own: KrinikOblivionChameleon, 0.4.2 |
| 4043 | [Miaura's Elven Gardens Enchanted](nexus-4043.md) | 🎯 he wants it, in no pack: for 0.5.1, 25 December, the Elven Gardens alone |
| 4046 | [Master Of Oblivion Remastered](nexus-4046.md) | he does not take it: 13 December |
| 4049 | [Lived In - Arcane University](nexus-4049.md) | he does not take it: 4405 holds all four of Lived In |
| 4171 | [Inns - Quaint addon](nexus-4171.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December |
| 4173 | [Dangerous Waters](nexus-4173.md) | 🎯 he wants it, in no pack: for 0.5.0, 25 December |
| 4197 | [Rabbit’s Real Lights Cheydinhal](nexus-4197.md) | since 0.3.0 or earlier |
| 4277 | [Little Locations - Russian](nexus-4277.md) | since 0.4.0 |
| 4316 | [Rabbit’s Real Lights Wawnet Inn](nexus-4316.md) | since 0.3.0 or earlier |
| 4400 | [House Basements - For Player Homes](nexus-4400.md) | since 0.4.0 |
| 4405 | [Lived In - Empire Heart](nexus-4405.md) | 🎯 he wants it, in no pack: for 0.5.1, 25 December |
| 4428 | [Blessings Rework](nexus-4428.md) | 🎯 he wants it, in no pack: for 0.4.8, 25 December |
| 4433 | [Stop combat guard fix](nexus-4433.md) | since 0.4.5 |
| 4452 | [Passive Weapon Enchantment Recharging](nexus-4452.md) | since 0.3.0 or earlier |
| 4460 | [Rabbit’s Real Lights Bruma](nexus-4460.md) | since 0.3.0 or earlier |
| 4475 | [Address Library for OBSE Plugins](nexus-4475.md) | since 0.3.0 or earlier |
| 4497 | [Outer Suburbs ALL-IN-ONE](nexus-4497.md) | 🎯 he wants it, in no pack: for 0.5.1, 25 December |
| 4498 | [SpellSneak](nexus-4498.md) | our own: KrinikOblivionStealth, 0.4.3 |
| 4518 | [Wider Single Beds](nexus-4518.md) | in no pack, no decision written down |
| 4567 | [HD Reworked Leather Armor](nexus-4567.md) | since 0.3.0 or earlier |
| 4676 | [Oblivion Unreal Fixes](nexus-4676.md) | in no pack, no decision written down |
| 4957 | [Unique Container Sound](nexus-4957.md) | since 0.4.5 |
| 4978 | [Container and Inventory Menu Fix](nexus-4978.md) | since 0.4.5 |
| 4991 | [Physical Material Swapper](nexus-4991.md) | in no pack, no decision written down |
| 4994 | [Active Effects HUD Icons Fix](nexus-4994.md) | since 0.4.5 |
| 5087 | [Rabbit’s Real Lights Skingrad](nexus-5087.md) | since 0.3.0 or earlier |
| 5213 | [Brazier Meets Wood](nexus-5213.md) | since 0.4.5 |
| 5229 | [Nirnroot Glow Fix](nexus-5229.md) | since 0.4.5 |
| 5262 | [Leyawiin Grass Ground Fix](nexus-5262.md) | since 0.4.5 |
| 5349 | [Idle Dialogue Remaster](nexus-5349.md) | he does not take it: 23 December |
| 5470 | [Knights of the Nine - Infinitum](nexus-5470.md) | since 0.4.0 |
| 5478 | [Radiant Knights of the Nine Dungeon Quests](nexus-5478.md) | since 0.4.0 |
| 5505 | [Oh Well](nexus-5505.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December, our own |
| 5519 | [Simple Bounty System](nexus-5519.md) | since 0.4.0 |
| 5532 | [Display Case Glare Fix](nexus-5532.md) | since 0.4.5 |
| 5577 | [Clutter Glare Fix](nexus-5577.md) | since 0.4.5 |
| 5672 | [Dead Skeleton Fix](nexus-5672.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December, our own |
| 5689 | [Anvil Lighthouse Fire SFX Fix](nexus-5689.md) | since 0.4.5 |
| 5720 | [IC Arboretum Echo Fix](nexus-5720.md) | since 0.4.5 |
| 5724 | [County Bounties - Bounty Quests for Oblivion Remastered](nexus-5724.md) | since 0.4.0 |
| 5728 | [Nenalata Ruin Muffle Fix](nexus-5728.md) | since 0.4.5 |
| 5732 | [Cabin Window Fix](nexus-5732.md) | since 0.4.5 |
| 5743 | [Soul Gem Purge](nexus-5743.md) | in no pack, no decision written down |
| 5758 | [Spell Light Dynamic Shadows](nexus-5758.md) | our own: KrinikOblivionMagicLight, 0.4.1 |
| 5759 | [Shield Spell Durability Bug Fix](nexus-5759.md) | since 0.4.5 |
| 5763 | [Longer Unvoiced Dialogue](nexus-5763.md) | he does not take it: 23 December |
| 5767 | [Configurable Unvoiced Dialogue](nexus-5767.md) | since 0.4.5 |
| 5780 | [Invisibility and Chameleon Visuals Fix](nexus-5780.md) | our own: KrinikOblivionChameleon, 0.4.2 |
| 5797 | [Loud Nirnroot Range](nexus-5797.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December, our own, four times farther |
| 5799 | [Mainspring Loader MSPR](nexus-5799.md) | since 0.3.0 or earlier |
| 5801 | [Bow Undraw MSPR](nexus-5801.md) | since 0.3.0 or earlier |
| 5803 | [Quickbar MSPR](nexus-5803.md) | since 0.3.0 or earlier |
| 5804 | [Resource HUD - MSPR](nexus-5804.md) | since 0.3.0 or earlier |
| 5805 | [Enemy Threat](nexus-5805.md) | since 0.3.0 or earlier |
| 5809 | [Arena Alive](nexus-5809.md) | in no pack, no decision written down |
| 5842 | [ReAjusted-Unenchanted Staves](nexus-5842.md) | since 0.4.5 |
| 5850 | [Prison Chains Redux](nexus-5850.md) | since 0.3.0 or earlier |
| 5851 | [No More Shield Effect Outline](nexus-5851.md) | since 0.4.0 |
| 5862 | [Robe Clipping Fixes](nexus-5862.md) | since 0.4.0 |
| 5865 | [Amulet Position Fix](nexus-5865.md) | he does not take it: 25 December, no fault on our version of the game |
| 5868 | [Wet and Cold Breath](nexus-5868.md) | 🎯 he wants it, in no pack: for 0.4.9, 25 December, our own |
| 5873 | [Auto arrow](nexus-5873.md) | in no pack, no decision written down |
| 5874 | [Welkynd and Varla Stone Sound Restoration](nexus-5874.md) | since 0.4.5 |
| 5880 | [Roll Up The Scrolls](nexus-5880.md) | he does not take it: put off, 23 December |
| 5884 | [UE4SS Stability Fixes](nexus-5884.md) | since 0.4.5 |
| 5886 | [Show All Active Quest Markers on Map](nexus-5886.md) | since 0.4.5 |
| 5889 | [Foliage Motion Fix - Reduced Shimmer](nexus-5889.md) | our own: KrinikOblivionTweaks, 0.4.5 |
| 5891 | [Gas Trap Bug Fix](nexus-5891.md) | since 0.4.5 |
<!-- /komp_cards -->

<!-- mods31 -->
## The 31 mods he chose on 23 December 2026

[Page of the verdicts for him](../../researches/oblivion/nexus_verdicts_ru.html). He decided on 23 December 2026 at 23:15, his words stand in every card. Nothing of it has been in the game.

| Nexus ID | Mod notes | Decided |
|---:|---|---|
| 5886 | [Show All Active Quest Markers on Map](nexus-5886.md) | taken by him |
| 5577 | [Clutter Glare Fix](nexus-5577.md) | taken by him as it is |
| 5532 | [Display Case Glare Fix](nexus-5532.md) | taken by him as it is |
| 5672 | [Dead Skeleton Fix](nexus-5672.md) | our own, after 0.4.5 |
| 5732 | [Cabin Window Fix](nexus-5732.md) | taken by him as it is |
| 5689 | [Anvil Lighthouse Fire SFX Fix](nexus-5689.md) | taken by him as it is |
| 5728 | [Nenalata Ruin Muffle Fix](nexus-5728.md) | taken by him as it is |
| 5720 | [IC Arboretum Echo Fix](nexus-5720.md) | taken by him as it is |
| 5262 | [Leyawiin Grass Ground Fix](nexus-5262.md) | taken by him as it is |
| 5505 | [Oh Well](nexus-5505.md) | our own, after 0.4.5 |
| 5213 | [Brazier Meets Wood](nexus-5213.md) | taken by him as it is |
| 5229 | [Nirnroot Glow Fix](nexus-5229.md) | taken by him as it is |
| 998 | [Finger of the Mountain Fix](nexus-998.md) | not taken |
| 2195 | [Dungeon Detection Fix](nexus-2195.md) | taken by him as it is |
| 4433 | [Stop combat guard fix](nexus-4433.md) | taken by him as it is |
| 5891 | [Gas Trap Bug Fix](nexus-5891.md) | taken by him as it is |
| 5759 | [Shield Spell Durability Bug Fix](nexus-5759.md) | taken by him as it is |
| 4978 | [Container and Inventory Menu Fix](nexus-4978.md) | taken by him as it is |
| 4994 | [Active Effects HUD Icons Fix](nexus-4994.md) | taken by him as it is |
| 5884 | [UE4SS Stability Fixes](nexus-5884.md) | taken by him as it is |
| 3786 | [Map Icon Completion Markers](nexus-3786.md) | not made for now |
| 5767 | [Configurable Unvoiced Dialogue](nexus-5767.md) | taken by him as it is |
| 5763 | [Longer Unvoiced Dialogue](nexus-5763.md) | not taken |
| 234 | [NPC Socialization Tweaks](nexus-234.md) | not taken, 25 December |
| 2954 | [Alchemy Menu Enhanced](nexus-2954.md) | our own after 0.4.5, first ways to mark a line in the style of the game, not plain green |
| 4957 | [Unique Container Sound](nexus-4957.md) | taken by him as it is |
| 5349 | [Idle Dialogue Remaster](nexus-5349.md) | not taken |
| 5880 | [Roll Up The Scrolls](nexus-5880.md) | put off, or a trial with imagegen and upscayl |
| 4676 | [Oblivion Unreal Fixes](nexus-4676.md) | open, no verdict yet |
| 2369 | [Which Key OB64](nexus-2369.md) | open, no verdict yet |
| 5873 | [Auto arrow](nexus-5873.md) | open, no verdict yet |
<!-- /mods31 -->
