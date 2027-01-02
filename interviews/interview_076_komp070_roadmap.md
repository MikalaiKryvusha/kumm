# Версия 0.7.0 · пять решений

> Created: 2027-01-02 18:35 +03:00
> Status: 🟢 Николай ответил 2 января 2027, 18:53 · ответы внесены в план 191, эпик 190, правила заметок и ошибки 196, 277, 278
> Source: 2 января 2027, [дорожная карта 0.7.0](../reports/komp070_roadmap_ru.md). Николай в 18:34 попросил задать вопросы страницей в Tailscale.

## QUESTIONS

### Q1. Какие ошибки чинить первыми?

<!-- archaeology: search "ошибк|поряд|перв" → 444 hits · read: interviews/interview_071_komp_next_steps.md, ../OblivionRemastered/plans/191_epic190_phase1_bugs.md · prior: the bugs are priority 1 of 0.7.0 by his word of 17:17, the order among them was never asked -->
<!-- Origin: coordinator 80, 2 January 2027. The list is ranked by my reading of the bug documents. It feeds plan 191. -->

Сейчас список начинается так: пар изо рта над снегом, замирание игры в дороге на 1–5 с, загрузка без конца, неверный уровень в дневнике Сангвина, существо исчезает под «Захватом душ». Тёмные глаза людей, о которых вы написали в 18:35, я добавлю в этот список.

**Адресат ответа:** [План ошибок](../../OblivionRemastered/plans/191_epic190_phase1_bugs.md).

- **A) (рекомендую)** Мелкие готовые исправления, пар над снегом, глаза людей, затем замирание и загрузка. Первые исправления вы увидите скоро.
- **B)** Сначала замирание, загрузка и вылеты. Они мешают сильнее, но причину двух из них ещё надо найти, и первых исправлений придётся ждать дольше.
- **C)** Сначала глаза людей, потом всё остальное по списку.
- **D)** Назову свой порядок.

**Answer:** A) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 2 января 2027, 18:53 (+03:00) -->

### Q2. Что делать, если к концу февраля готово не всё?

<!-- archaeology: search "февра|перен|негот" → 95 hits · read: interviews/interview_071_komp_next_steps.md, ideas/oblivion/53_maslenitsa_bonfire.md, ../OblivionRemastered/plans/190_EPIC_komp070.md · prior: 071 moved unfinished work to the next version, Maslenitsa has to be public before 8 March -->
<!-- Origin: coordinator 80, 2 January 2027. Maslenitsa is the only part with a day that cannot move. It feeds epic 190. -->

Масленица должна выйти до 8 марта. Допустим, 21 февраля ошибки, навыки и Масленица проверены в игре, а слух людей ещё нет.

**Адресат ответа:** [Эпик 0.7.0](../../OblivionRemastered/plans/190_EPIC_komp070.md).

- **A) (рекомендую)** Выпустить 0.7.0 до 8 марта с тем, что проверено. Слух перейдёт в 0.8.0.
- **B)** Выпустить до 8 марта одну Масленицу отдельной небольшой версией. Сама 0.7.0 выйдет позже, когда готово всё.
- **D)** Предложу свой вариант.

**Answer:** D) — Вы успеем сделать 0.7.0 к середине Января. Не переживай. <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 2 января 2027, 18:53 (+03:00) -->

### Q3. Чинить ли отражения за луком без трассировки лучей?

<!-- archaeology: search "отраж|вода" → 72 hits · read: bugs/196_komp_bow_reflections.md, interviews/interview_055_komp_visuals.md · prior: rays are his setting and the default since 0.5.0, the fault with rays off was never decided -->
<!-- Origin: coordinator 80, 2 January 2027. Bug 196 is open since 19 December. It feeds plan 191. -->

Если трассировка лучей в воде выключена, лук в руках героя закрывает часть отражения: за луком на воде пропадают деревья и берег. Вы играете с лучами, и в сборке они включены с самого начала. Две попытки исправить это без лучей не удались, для третьей мир за луком придётся рисовать отдельно.

**Адресат ответа:** [Ошибка 196](../bugs/196_komp_bow_reflections.md).

- **A) (рекомендую)** Не чинить в 0.7.0. Игрок без лучей по-прежнему увидит пустое место за луком, зато время уйдёт на более заметные ошибки.
- **B)** Чинить в 0.7.0. Отражение за луком вернётся и без лучей, но кадр станет дороже.
- **D)** Предложу свой вариант.

**Answer:** D) — Не чинить ни в 0.7.0 ни в других версиях. Откладываем на неопределенный срок. <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 2 января 2027, 18:53 (+03:00) -->

### Q4. Исправлены ли на ваш взгляд снег и кнопки в лаунчере?

<!-- archaeology: search "лаунч|снег|кнопк|мерца" → 330 hits · read: bugs/277_DONE_komp_launcher_snow_wakes_late.md, bugs/278_DONE_komp_launcher_buttons_flicker.md · prior: both repairs are public since launcher 0.5.4, his word on them is missing -->
<!-- Origin: coordinator 80, 2 January 2027. His two remarks of 23 December 2026. It closes bugs 277 and 278. -->

23 декабря вы показали, что снег в лаунчере на миг застывает, а кнопки мерцают, когда окно вновь становится активным. Исправление вышло в лаунчере 0.5.4. Сейчас у вас 0.6.0.

**Адресат ответа:** [Ошибка 277](../bugs/277_DONE_komp_launcher_snow_wakes_late.md) и [ошибка 278](../bugs/278_DONE_komp_launcher_buttons_flicker.md).

- **A) (рекомендую)** Больше не вижу ни того, ни другого. Обе ошибки закроем.
- **B)** Ещё вижу. Напишу в поле ниже, что именно.
- **C)** Не смотрел. Вы сами снимете лаунчер на видео и проверите по кадрам.

**Answer:** A) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 2 января 2027, 18:53 (+03:00) -->

### Q5. Писать ли следующие выпуски как страницу 0.6.0?

<!-- archaeology: search "образ|замет|стран|выпус" → 374 hits · read: researches/oblivion/KOMP_RELEASE_NOTES.md, bugs/357_release_notes_as_memoirs.md · prior: Steam is the direction of style since December, the rewritten page was offered as the pattern at 18:08 and not answered -->
<!-- Origin: coordinator 79, 2 January 2027, 18:08. It feeds the release checklist. -->

Страница 0.6.0 переписана по вашим замечаниям: короткие строки, картинка под каждой новинкой, в исправлениях сказано, что было раньше и что стало.

**Адресат ответа:** [Правила заметок к выпуску](../researches/oblivion/KOMP_RELEASE_NOTES.md).

- **A) (рекомендую)** Да. Новые заметки будут такими же, а сторож перед выпуском сверит их с этой страницей.
- **B)** Почти. Напишу в поле ниже, что ещё изменить.
- **D)** Нет, покажу другой образец.

**Answer:** A) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 2 января 2027, 18:53 (+03:00) -->
