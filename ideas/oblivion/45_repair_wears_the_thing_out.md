# A repair by the hero takes a part of the thing for good

**Created:** 2026-12-27 17:47 +03:00 · **Parent:** [the page of the mods, epic 180, phase 4](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · **Status:** 💡 his idea for the future, no version, no work begun
**Outbound:** his rules of Unliminium, chapter 6.7, `D:/work/unliminiumProject/rules/06_loot.md:218` · his concepts of Silent Storm: Krinik Retribution, `D:/work/ai_sandbox/Silent-Storm-Krinik-Retribution/design/concepts/` · [skills without an end, epic 176](../../../OblivionRemastered/plans/176_EPIC_skills_without_end.md) · [the quality of things, idea 37](37_item_level_and_quality.md)

[OWNER] 27 December 2026 17:46 Minsk, on the card of Shade's Repair and Armorer Tweaks · «И в будущем сделаем износ как в Unliminium и моих концет документах на Silent Storm Krinik Retribution - ремонт безвозвратно деградирует вещь.»

**Goal vector.** Achieve: a beloved sword is a thing one cares for. The hero mends it anywhere, and each time a little of it is gone for good. A smith does it without that loss, for gold and a way into town. Avoid: a hero who loses what he has already mended in an older save.

Today the mod stays as it is: things wear out five times slower, a repair gives five times the experience.

## The law he already has, Unliminium 6.7

- The hero mends with Craft and a hammer: value of the repair = (strength + intelligence + craft) / 2 + level of the hammer. Loss of the limit = limit / (10 · ({value vs D100} + 1)).
- A smith gives the whole durability back, the limit stays, the price is what was missing, in gold.
- The player chooses between the two himself.

## Accepted when

1. Situation. A sword with a limit of 100 and 40 left. Action. The hero mends it. Result. It is whole again and its limit is lower by the law, the bag shows both numbers. Check. The stand reads the thing before and behind it, after a save and a load too.
2. Situation. The same sword. Action. A smith mends it. Result. The limit stays, the gold is gone. Check. The same two numbers and the purse.

## Before any code

Where a thing can keep a limit of its own is the question of [the storage of an item](../../reports/komp_item_storage_2026_12_24_ru.md), the quality of things answers it first, 0.7.0. Armorer gets its law in epic 176. Both are talked over with him.
