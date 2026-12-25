# Responsive Combat AI

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу». [AI] Proposed for 0.5.0. [/AI] [Issue 35](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/35), closed when a pack holds it.

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). [OWNER] 21:02 Minsk. «Я говорил, что нужен». Approved for integration. [AI] 86 styles do not overlap trial Full. Only shared setting is iNumberActorsInCombatPlayer, 50 vs 80. Suggest preserving 80. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/2792?tab=posts). Comment coverage is partial, no complete transcript.

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** —
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 2792](https://www.nexusmods.com/oblivionremastered/mods/2792) ? [owner brief](28_oblivion_krinik_additional_mod_candidates.md)

**Effect.** Changes enemy combat parameters and pacing.

**Whom it touches,** counted 25 December 2026 over the installed 0.4.6 by the last record of everybody, `python -B -X utf8 testcases/tools/komp_styles.py <Responsive Combat AI.esp>`. A style hangs on the record of a person or creature, who has none is not touched.

| | Changed | Without a style | Another style |
|---|---|---|---|
| Creatures, 1066 | 750 | 27 | 289 |
| People, 2744 | 477 | 2240 | 27 |

- Changed: goblins, grummites, zombies, skeletons, wraiths, most ghosts and liches, rats, wolves, bears, boars, mountain lions, trolls, ogres, atronachs, clannfears, scamps, spider daedra, xivilai. Of people the archers and mages of bandits, marauders and vampires, conjurers, half of the necromancers and of the dremora.
- Not changed: bandits, marauders and vampires with a blade or a club, their bosses, highwaymen, the Mythic Dawn, most guards. Minotaurs and slaughterfish have styles the mod leaves alone. The page of the author promises «especially bandits», of them only the archers and mages.
- Of its 86 styles the longest pause between two actions is shorter in 82, a blow is held back for less time in 79, blocks are more frequent in 49, attacks in 44, dodges in 42, power attacks in 27. Nothing goes down.

**How it is checked.** [OWNER] 25 December 2026 14:53 Minsk · «бой я сам проверю. Ты лишь проверь, что мод загружается и раотает под копотом». Our part is case R7 of the common run of 0.4.7: the engine holds the numbers of the plugin in memory.

**Compatibility.** Shares GMST 0000AA07 with Actor Limit and Corpse Fix.

**Integration and remaining work.** Include the styles in the next trial. Verify the winning combat setting and test combat in game.

**Defects and verification.** Overlap is confirmed. The original was held. [Evidence](../../testcases/reports/2026-12-10_komp_batch7.md)

## Original Nexus description

Nexus API 1.2, retrieved 2026-12-13. External material, local reference only.

    [b][size=6]Description:[/size]


    [size=3]Responsive Combat AI seeks to redefine the combat AI in Oblivion Remastered. Originally AI was sluggish and slow, especially among bandits, human enemies, and wolves. This seeks to enhance combat AI to make it more fun and engaging with less predictability.
    [u]
    [/u][/size][u]What this mod does:[/u]

    [list]
    [*]Lowers idle times between attacks, power attacks, and evasive dodge behaviors. Enemies before would attack and then stand for sometimes seconds at a time, as if they weren't actually fighting for their lives. Now enemies fight as if their life depends on it. They chain attacks, fast and consistently.
    [*]Increases dodge chance. I'm unsure of how this really works, but it should increase their behavior in evasive maneuvers, mainly in creatures that dodge, like wolves.
    [*]Increases to attack and power attack chances. Enemies and creatures will now more frequently attack, whereas before some enemies had a 20% chance to attack and 30% chance to dodge, still leaving a 50% chance to stand and do nothing for an additional idle time of 3 seconds before rerolling the chances. Enemies will utilize power attacks more frequently and make quick use of your stagger, to end you swiftly.
    [*]Increases block chances. Block chances have been increased 100% mostly across the board, sometimes more. Not to be mistaken to 100% chance, but a 100% increase. For example, a bandit has a 20% chance to block. Now they have a 40% or more chance to block on every roll.
    [*]Affects most animals and human enemies.
    [/list]
    [size=4]Compatibility

    [/size]Should be compatible with most mods, even Animal AI behavior mods, but load this last in your load order for best results.


    [size=5]INSTALLATION
    [list]
    [*]Drag Reponsive Combat AI.esp into Oblivion Remastered\OblivionRemastered\Content\Dev\ObvData\Data
    [*]Add Reponsive Combat AI.esp to the bottom of plugins.txt in Oblivion Remastered\OblivionRemastered\Content\Dev\ObvData\Data
    [/list][/size][/b]
