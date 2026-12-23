# Люди, алтари и качество вещей в 0.5.0

> Created: 2026-12-23 19:35 +03:00
> Status: **🟡 awaiting the owner's answers**
> Source: [OWNER] 23 December 2026 19:33 Minsk, in the chat with helper7 · «если есть вопроссы, оформляй интерфью»

## QUESTIONS

### Q1. Кто из людей получит собственный уровень в 0.5.0

<!-- archaeology: search "людей|получа|собственн|урове" → 90 hits · read: ../OblivionRemastered/plans/132_EPIC_actor_levels.md, ../OblivionRemastered/researches/105_unliminium_levels_ru.md, GOAL.md · prior: «Хорошо, в 0.4.0 не трогаем их» plans/132, 15 December 2026 19:35, about persons of quests and the story, only for 0.4.0. -->
<!-- Origin: helper7 · 23 December 2026 · the generator makes creatures today, people come next. Counted in Oblivion.esm: 2482 persons, 251 of 349 guards stand at hero + 10, most bandits at hero - 1 to hero - 3. -->

В генераторе каждый зверь и гоблин получает свой уровень один раз и не растёт вместе с героем. Следующими идут люди.

Возьмём героя 20 уровня. Сейчас обычный стражник всегда на 10 уровней сильнее героя, большинство бандитов на 1–3 уровня слабее. С генератором бандит окажется любым от 1 до 25 уровня и таким останется.

Персонажей сюжета и заданий предлагаю не трогать, как вы решили для 0.4.0.

**Адресат ответа:** [План генератора](../../OblivionRemastered/plans/132_EPIC_actor_levels.md).
<!-- Рекомендация агента — A. -->

- **A) (рекомендую)** Только враги без имени: бандиты, мародёры, некроманты, вампиры, маги-отступники. Стражники остаются сильнее героя, порядок в городах не ломается.
- **B)** Враги без имени и стражники. Один стражник будет 3 уровня, другой 25. Преступнику станет проще жить.
- **C)** Все, кроме сюжета и заданий. Горожане почти не дерутся, разницу вы увидите редко, а риск задеть задания вырастет.
- **D)** Предложу свой вариант.

**Answer:** D) — стражники однажды сгенерируются и новые появляться не будут? или игра их тоже умеет спавнить? <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 23 декабря 2026, 19:41 (+03:00) -->

### Q2. Заклинания мага, у которого интеллект ниже 50

<!-- archaeology: search "преде|силы|заклинан|интеллек" → 102 hits · read: interviews/interview_054, ../OblivionRemastered/plans/96_mod_queue.md, ../OblivionRemastered/researches/99_komp_choices_ru.md, ../OblivionRemastered/researches/102_komp_review_ru.md · prior: «на 100 были пределы 200.200.240» plans/96, 13 December 2026. Nothing is said about Intelligence below 50, the table of research 102 begins there. -->
<!-- Origin: helper7 · 23 December 2026 · the module of the altars is being written, this is the one number the agreed table leaves open. -->

При интеллекте 100 вы утвердили силу заклинания до 200. При 50 формула даёт 100, как в обычной игре.

Ниже 50 она опускается дальше. Орк-воин с интеллектом 30 создаст огненный шар силой только до 60, хотя сейчас может до 100.

**Адресат ответа:** [Алтари, расчёт](../../OblivionRemastered/researches/102_komp_review_ru.md).
<!-- Рекомендация агента — A. -->

- **A) (рекомендую)** Ниже 50 оставить пределы обычной игры. Никто ничего не теряет, орк создаёт шар силой до 100.
- **B)** Считать по формуле до конца. Орк создаёт шар силой до 60, интеллект важен с первого уровня.
- **C)** Предложу свой вариант.

**Answer:** B) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 23 декабря 2026, 19:41 (+03:00) -->

### Q3. Насколько хуже обычной вещь низкого качества

<!-- archaeology: search "сколь|хуже|обычно|вещи|низко|качест" → 194 hits · read: ideas/oblivion/37_item_level_and_quality.md · prior: «Низкие качества - те же проценты но снижение характеристик» idea 37, 23 December 2026 03:06. The per cents themselves cannot be taken away as they stand: minus 160 % leaves less than nothing. -->
<!-- Origin: the seat creatures · 23 December 2026 03:07 · asked in idea 37, never answered. Not urgent, the first stage of the generator does not wait for it. -->

Вы хотите пять ступеней качества вверх: +10, +20, +40, +80 и +160 %, и пять таких вниз. Последняя ступень вниз не получается: минус 160 % меньше нуля.

Обычный меч наносит 20, лучший 52. В таблице показан урон худших.

| Ступень ниже обычной | Делить | Вычитать |
|---|---|---|
| 1 | 18 | 18 |
| 2 | 17 | 16 |
| 3 | 14 | 12 |
| 4 | 11 | 4 |
| 5 | 8 | невозможно |

**Адресат ответа:** [Уровень и качество вещей](../ideas/oblivion/37_item_level_and_quality.md).
<!-- Рекомендация агента — A. -->

- **A) (рекомендую)** Делить на множитель такой же ступени вверх. Есть все пять ступеней, худший меч наносит 8.
- **B)** Вычитать проценты и остановиться на четырёх ступенях вниз. Худший меч наносит 4 и почти бесполезен.
- **C)** Предложу свой вариант.

**Answer:** A) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 23 декабря 2026, 19:41 (+03:00) -->


**Комментарий владельца (23 декабря 2026, 19:41 (+03:00)):** И частота встречи того или иного качества предмета полностью подчиняется случайности по кровой гауса. Если память не изменяет - в свароге делали ей. Но могу ошибаться. <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 23 декабря 2026, 19:41 (+03:00) -->
