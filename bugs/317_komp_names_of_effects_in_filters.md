# Bug 317 · The Russian filters of alchemy say «Восстановить Сила», «Восстановить Скорость»

**Status:** 🔧 repaired in the composer of 0.6.0, c6ed90d, to be seen in the game · **Severity:** S3, a slip of grammar, nothing breaks
**Version/build:** Full RU 0.5.0, f17 · **When/context:** 2026-12-27 18:48, seen by the seat modpage23 on the picture flowers_ru.webp of the notes
**Fixing:** done on 27 December 2026 by coordinator 25, the case in the game goes with the trial d6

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

### Full RU d6, 28 December 2026

The [live filter check](../testcases/reports/2026-12-28_komp060_live29.md) passed for the two attributes and inspected 22 lines. The second tab label ends at «Негативные послед» on both pages in 4K. The filter-entry check excludes headers. Preserve both filters and the existing navigation and layout.

- [ ] Update only the two Russian tab labels in ST_AltarStaticTexts, both editions and voices. Preserve all English records. Check the real container against the previous candidate, malformed input, repeat and recovery.
- [ ] Inspect both tabs in Full RU with focus on each. Require readable complete titles, navigation ornaments and controls. Verify the list still switches and shows the correct effects. Leave Fixed and every other outstanding surface open until observed.

- [x] 1. The row `effect_names` changes the texts in the Russian variants of both editions, rule 46i. Two neighbours went with them: «Вы создали {0} новый зелье.» is «Создано зелий: {0}» now, «Вы успешно собрали {0}.» is «Собрано: {0}». How a text of the game is changed: tools/pack050/soul_sentence.py and words_and_rooms.py of the private half.
- [x] 2. `test_effect_names.py`, three cases on 0.5.0 and on the trial d5: the five keys say the new form, no other key has changed, the English text is untouched.
- [ ] 3. Case in the game: the filters of alchemy, the card of a potion that restores Strength, the altar of spells, the list of active effects, the message behind a brewed potion and behind a picked plant. Both editions.
