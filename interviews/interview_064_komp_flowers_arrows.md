# Цветки в алхимии и лежащие стрелы, 0.4.7

> Created: 2026-12-25 14:19 +03:00
> Status: ✅ ANSWERS RECEIVED 2026-12-25 14:20 +03:00 · Q1 = A, Q2 = 200 · carried into the cards 2954 and 3787, the code is written by the chats «Пишем сами» and mods-tail
> Source: [OWNER] 25 December 2026 14:17 Minsk, in the chat with the coordinator · «вопросы неси в интеравтивном контуре». The flowers themselves he chose at 14:16 · «2. Цветки»

Цветки вы уже выбрали, их код мы начали писать. Осталось два вопроса, оба для 0.4.7.

## QUESTIONS

### Q1. Отмечать ли цветками зелья, которые мастер варит из одной травы

<!-- archaeology: search "масте|трава|отмет|цветк|меню|алхим" → 290 hits · read: ideas/oblivion/nexus-2954.md, .work/team047/HANDOVER_own.md, ../OblivionRemastered/plans/185_epic176_alchemy.md, ../OblivionRemastered/researches/201_skills_beyond_100.md · prior: «2. Цветки» 25 December 2026 14:16, in the chat. It settles how the mark looks and says nothing about the master -->
<!-- Origin: the seat «пишем сами» · 25 December 2026 13:58 · second question of its page. One herb gives its first effect alone, 67A3B11. The counts are the mean of 400 bags out of the 163 herbs of the pack that have four effects, counted at 14:19. -->

![Фильтры алхимии с цветками у двух эффектов](assets/064/flowers.webp)

Цветки показывают, на какой эффект в сумке хватает трав. Обычному герою нужны две разные травы с общим эффектом. Мастер варит зелье и из одной травы, но получает только её первый эффект.

Мы посчитали по травам сборки, сколько строк будет отмечено:

| Разных трав в сумке | Строк в списке | Отмечены, если нужны две травы | Отмечены, если хватает и одной |
|---|---|---|---|
| 10 | 23 | 9 | 12 |
| 20 | 32 | 18 | 21 |
| 40 | 40 | 31 | 32 |

**Адресат ответа:** [карточка мода](../ideas/oblivion/nexus-2954.md).
<!-- Рекомендация агента — A. -->

- **A) (рекомендую)** Отмечать. Цветки для любого героя означают одно и то же: это зелье можно сварить сейчас. У мастера отмечено на одну–три строки больше.
- **B)** Не отмечать. Цветки стоят только там, где есть две разные травы. За такую бутылку мастер получает 10 очков опыта, а за бутылку из одной травы 5.
- **C)** Предложу свой вариант.

**Answer:** A) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 25 декабря 2026, 14:20 (+03:00) -->

### Q2. Сколько стрел может лежать в мире одновременно

<!-- archaeology: search "сколь|стрел|лежит|мире|преде" → 337 hits · read: ideas/oblivion/nexus-3787.md, .work/team047/HANDOVER_rules.md · prior: ten minutes for a lying arrow, 13 December 2026 13:22, plan 96. The number of arrows has never been asked -->
<!-- Origin: the seat mods-rules · 25 December 2026 14:01, advice of 50 by the seat mods-tail 14:14. Read in the executable, iArrowMaxRefCount 15, not seen in the game. The price of 50 arrows in frames is not measured. -->

Стрелы, которые вы выпустили, теперь будут лежать десять минут вместо полутора. В игре есть и второй предел: по её коду в мире лежат не больше 15 стрел, шестнадцатая убирает самую старую. Лучник упрётся в этот предел раньше, чем пройдут десять минут.

Как 50 лежащих стрел влияют на кадры, мы ещё не измеряли. Измерим до выпуска.

**Адресат ответа:** [карточка мода](../ideas/oblivion/nexus-3787.md).
<!-- Рекомендация агента — A. -->

- **A) (рекомендую)** 50 стрел. После долгого боя почти все промахи можно собрать.
- **B)** 15 стрел, как сейчас. Десять минут пролежат только последние пятнадцать.
- **C)** Предложу своё число.

**Answer:** C) — 200 стрел <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 25 декабря 2026, 14:20 (+03:00) -->

## Что будет после ответов

Мы впишем ваши ответы в карточки обоих модов и проверим цветки и стрелы в общем прогоне 0.4.7.
