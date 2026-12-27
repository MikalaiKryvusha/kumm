# Bug 317 · The Russian filters of alchemy say «Восстановить Сила», «Восстановить Скорость»

**Status:** 🔴 OPEN · **Severity:** S3, a slip of grammar, nothing breaks
**Version/build:** Full RU 0.5.0, f17 · **When/context:** 2026-12-27 18:48, seen by the seat modpage23 on the picture flowers_ru.webp of the notes
**Fixing:** with [bug 173](173_komp_altar_name.md), the Russian names of spells and potions, not before 0.5.1 is out

## Symptom

The page «Фильтры» of alchemy joins the verb of the effect with the name of the attribute in the nominative: «Восстановить Сила», «Восстановить Скорость». Its neighbours read «Восст. запаса сил», «Сопрот. болезням». A Russian expects «Восстановление силы» and «Восстановление скорости».

## Repro

Full RU, a mortar, the page «Фильтры», the tab «Положительные эффекты». The still: `.work/team21/modpage/new050/flowers_ru.webp`.

## Root cause

**Read on 27 December 2026, 20:43, in the Russian texts of trial d4.** The game holds one template for each verb and puts the name of the attribute or skill into it, always in the nominative:

| Key | Russian now | Wanted |
|---|---|---|
| LOC_HC_EffectItem_sMagicEffectItemFortify | Повышение: {0} | stays |
| LOC_HC_EffectItem_sMagicEffectItemDrain | Понижение: {0} | stays |
| LOC_HC_EffectItem_sMagicEffectItemRestore | Восстановить {0} | Восстановление: {0} |
| LOC_HC_EffectItem_sMagicEffectItemAbsorb | Поглотить {0} | Поглощение: {0} |
| LOC_HC_EffectItem_sMagicEffectItemDamage | Урон {0} | Повреждение: {0} |

Two of the five have the form with the colon already, it is right with every name in the nominative. The words are those of the names of the effects themselves, LOC_FN_ABAT «Поглощение атрибута», LOC_FN_DGAT «Повреждение атрибута». Whether the filters of alchemy read these very keys is to be seen in the game.

The earlier guess: the game builds the name of an effect on an attribute out of two texts, «Восстановить» and the name of the attribute. The names of attributes are used elsewhere in the nominative, so the repair belongs into the join and not into the name.

## Fix plan

- [ ] 1. A row of the composer changes the three texts in the Russian text of Full, and in Fixed Vanilla too when it holds that text, rule 46i. How a text of the game is changed: tools/pack050/soul_sentence.py and words_and_rooms.py of the private half.
- [ ] 2. A test: the three keys say the new form, no other key has changed, the English text is untouched.
- [ ] 3. Case in the game: the filters of alchemy, the card of a potion that restores Strength, the altar of spells, the list of active effects.
