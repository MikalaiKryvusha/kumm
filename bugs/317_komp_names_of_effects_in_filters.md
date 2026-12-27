# Bug 317 · The Russian filters of alchemy say «Восстановить Сила», «Восстановить Скорость»

**Status:** 🔴 OPEN · **Severity:** S3, a slip of grammar, nothing breaks
**Version/build:** Full RU 0.5.0, f17 · **When/context:** 2026-12-27 18:48, seen by the seat modpage23 on the picture flowers_ru.webp of the notes
**Fixing:** with [bug 173](173_komp_altar_name.md), the Russian names of spells and potions, not before 0.5.1 is out

## Symptom

The page «Фильтры» of alchemy joins the verb of the effect with the name of the attribute in the nominative: «Восстановить Сила», «Восстановить Скорость». Its neighbours read «Восст. запаса сил», «Сопрот. болезням». A Russian expects «Восстановление силы» and «Восстановление скорости».

## Repro

Full RU, a mortar, the page «Фильтры», the tab «Положительные эффекты». The still: `.work/team21/modpage/new050/flowers_ru.webp`.

## Root cause / Hypotheses

Not read yet. The likely cause: the game builds the name of an effect on an attribute out of two texts, «Восстановить» and the name of the attribute. The names of attributes are used elsewhere in the nominative, so the repair belongs into the join and not into the name.

## Fix plan

1. Find who joins the two texts, the game or our module of the filters.
2. Give effects on attributes a name of their own in Russian, all eight attributes, restore, damage, drain, fortify and absorb alike.
3. Case: the filters, the card of a potion, the altar of spells, both languages.
