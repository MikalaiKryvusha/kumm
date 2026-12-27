# Как растёт урон оружия

> Created: 2026-12-27 15:45 +03:00
> Status: Все три ответа Николая получены 27 декабря 2026 года в 16:28 по Минску и внесены в [эпик 176](../../OblivionRemastered/plans/176_EPIC_skills_without_end.md) и [план 189](../../OblivionRemastered/plans/189_EPIC_next_versions.md).
> Source: 27 декабря, ответ Николая на второй вопрос интервью 071. Сравнение лука и холодного оружия.

## QUESTIONS

### Q1. Как должен расти урон оружия?

<!-- archaeology: search "долже|расти|урон|оружи" → 201 hits · read: interviews/interview_071_komp_next_steps.md, ../OblivionRemastered/plans/176_EPIC_skills_without_end.md, .work/ft_060_combat/researches/NEW_combat_skills.md · prior: 071 chose the three weapons, 176 requires discussion before coding -->
<!-- Origin: combat team, 27 December. Full has a linear uncapped reader. -->

При навыке 100 все варианты совпадают. При 400 стальным мечом сейчас нужно 4 удара по бурому медведю, по логарифму в обоих вариантах понадобится 6.

**Адресат ответа:** [Боевые навыки](../../OblivionRemastered/plans/176_EPIC_skills_without_end.md).

- **A) (рекомендую)** Применить логарифм к прибавке от навыка. При навыке 25 медведю хватит 32 ударов. Прибавка растёт по логарифму с самого начала, а меч наносит урон даже при нулевом навыке.
- **B)** Применить логарифм ко всему урону. При нулевом навыке меч не наносит урона. При 25 понадобится 40 ударов. По такому правилу сейчас растёт сила зелий.
- **C)** Оставить прямую. При навыке 25 понадобится 38 ударов, при 400 хватит четырёх.
- **D)** Предложу свой вариант.

**Answer:** A) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 27 декабря 2026, 16:28 (+03:00) -->

### Q2. Что получает выстрел из укрытия?

<!-- archaeology: search "получа|выстр|укрыт" → 90 hits · read: interviews/interview_071_komp_next_steps.md, ../OblivionRemastered/plans/176_EPIC_skills_without_end.md, .work/ft_060_combat/researches/NEW_combat_skills.md · prior: the existing sneak multiplier is known, no decision on a second contribution of Marksman -->
<!-- Origin: combat team, 27 December. Separate the effect of Sneak from the weapon skill. -->

Стрельба и скрытность равны 100. В открытом бою на медведя уходит 7 стрел. Если первую стрелу выпустить из укрытия, она наносит тройной урон и всего нужно 5 стрел. Что даст дальнейший рост стрельбы?

**Адресат ответа:** [Стрельба из укрытия](../../OblivionRemastered/plans/176_EPIC_skills_without_end.md).

- **A) (рекомендую)** Растёт урон самой стрелы. Скрытность усиливает его по прежнему правилу. Стрельба влияет на урон один раз.
- **B)** Стрельба усиливает и саму стрелу, и бонус за первый выстрел из укрытия. Размер второго бонуса обсудим отдельно.
- **D)** Предложу свой вариант.

**Answer:** A) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 27 декабря 2026, 16:28 (+03:00) -->


**Комментарий владельца (27 декабря 2026, 16:28 (+03:00)):** За увеличенный урон из скрытности влияет навык скрытности. <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 27 декабря 2026, 16:28 (+03:00) -->

### Q3. Когда выпускать боевые навыки?

<!-- archaeology: search "выпуска|боевы|навык" → 151 hits · read: interviews/interview_071_komp_next_steps.md, ../OblivionRemastered/plans/176_EPIC_skills_without_end.md, ../OblivionRemastered/plans/189_EPIC_next_versions.md · prior: 071 requests both ranged and melee, release grouping is unresolved -->
<!-- Origin: combat team, 27 December. The release plan separates approved mods from the generator. -->

В работу уже взяли лук, клинки и дробящее оружие. Если один навык будет готов раньше остальных, как поступить?

**Адресат ответа:** [Порядок выпуска](../../OblivionRemastered/plans/189_EPIC_next_versions.md).

- **A) (рекомендую)** Выпустить все три вместе. Лучник и воин перейдут на общее правило одновременно.
- **B)** Выпускать по готовности. Первое изменение появится раньше, но у оружия какое-то время будут разные правила роста урона.
- **D)** Предложу свой порядок.

**Answer:** A) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 27 декабря 2026, 16:28 (+03:00) -->
