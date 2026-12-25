# Amulet Position Fix

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «не хочу». [AI] Not taken, this word is the newest one. [/AI]

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md)
> **Status:** read on 23 December 2026 by the seat main050, never started. [AI] Advice: the same repair as our own code in KrinikOblivionTweaks. [/AI] **Decided:** 21:23 «5865, амулет Пишем сами».

[OWNER] 23 December 2026 Minsk · 21:14 «хочется взять»

🔴 **The fault does not exist on our version of the game,** three control runs without the module on 24 December 2026, [cases](../../testcases/TC_komp_amulet.md): two shirts with different numbers, a cave, a town, both views, the necromancer's amulet, a save loaded with the amulet on. The number in use was the right one each time. So the module would repair nothing and leaves 0.4.5. The page is about another build of the game, its author names a file of 160 654 648 bytes. Taken up again when a player shows a sunken amulet.

**Source:** [Nexus 5865](https://www.nexusmods.com/oblivionremastered/mods/5865), LinnuteeInnovations, version 1, file 24556, 9 KB, 11 December 2026. All 7 comments read, the bug «Menu Lags» by its title only.

**What a player gets.** After a load, a door or a fast travel the amulet no longer sinks into the chest of the hero.

**The defect.** The amulet's animation holds `ChestSnappingAlpha`, the outfit holds the right value (`AmuletChestSnappingAlpha`, `AmuletFemaleChestSnappingAlpha` on the upper body part). After an appearance event the two differ. One call of the game's own `VAmuletModularBodyPart:UpdateChestSnappingAlpha(alpha)` puts it right.

- **Conflicts.** One UE4SS folder, no asset, no plugin. [Robe Clipping Fixes](nexus-5862.md) hides amulets under robes, the mod respects `bShouldHideAmulet`.
- **Adaptation.** It compares size and bytes of the exe and switches itself off on ours: 160 654 648 expected, 160 655 144 here.
- **Localisation.** No text.
- **Quality.** Events, no timer. But every event of `OnBodyPartPropertiesChanged`, `OnAttachToLeaderComponent` and `OnAttachedToPhenotype`, of any person near, runs `FindAllOf("PlayerController")`, a search through all objects. Comments of 15 and 22 December: drops when the inventory opens, when the view changes and when a weapon is switched by a hotkey.

**Way for our own.** The same three events, the hero compared by address first, the controller kept until the next load, then the one call. Cases: load, door, fast travel, view change, robe, a woman and a man, the necromancer's amulet that still sinks sometimes by a comment.
