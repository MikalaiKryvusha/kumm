# The fighters guild pays by the level of the ordered monster

**Created:** 2026-12-27 17:47 +03:00 · **Parent:** [the page of the mods, epic 180, phase 4](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · **Status:** 💡 his idea for the future, no version, no work begun
**Outbound:** [the generator, epic 139](../../../OblivionRemastered/plans/139_EPIC_komp050.md) · [levels of Unliminium](../../../OblivionRemastered/researches/105_unliminium_levels_ru.md) · [GOAL](../../GOAL.md)

[OWNER] 27 December 2026 17:34 Minsk, on the card of Fighters Guild Infinitum · «Норм. Можно сделать зависимость от уровня заказанного монстра. А уровень монстров - рандом по формуле 80/20, как в Unliminium. Но это идея на будущее.»

[OWNER] 17:47, on the card of the tasks of the mages guild in the dungeons, Nexus 3858 · «Модно было бы и тут в будущем привязать рост наград к росту уровня угрозы, который растет от уровня героя рандомом по формуле 80/20, на будущее идея.» · 17:48, on the card of the fighters guild once more · «модно будет в будущем проработать рост наград от уровня угрозы, а уровень угрозы рандомом по 80/20 определять от уровня героя, как в Unliminium.» [AI] One law for both guilds: the level of the threat is thrown from the level of the hero, the reward follows the threat. [/AI]

**Goal vector.** Achieve: the reward of a repeated hunt follows from the creature the guild has ordered, and that creature has its level by the 80/20 throw of our generator. Avoid: a purse that grows with the hero alone, whatever he has killed.

Today the mod stays as it is, his decision of the same minute: at level 50 a repeated hunt pays 800 or 1600 gold, [audit_balance.md](../../researches/oblivion/mod_audit/audit_balance.md).

## Accepted when

1. Situation. The hero has level 20, the guild orders one creature twice, the throws give it level 12 and level 31. Action. He brings both proofs. Result. The second purse is larger by the rule of the reward, the talk names the price before he agrees. Check. The stand reads both levels and both payments.
2. Situation. The ordered creature is generated. Action. The hero saves, loads and meets it. Result. Its level and the promised price are the ones of the order. Check. The same two numbers before and behind the load.

## Before any code

The generator comes first, 0.7.0. The law of the price is talked over with him.
