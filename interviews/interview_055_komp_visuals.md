# KOMP 0.4.0. Вид героя и сведения над компасом

> Created: 2026-12-15 05:17 +03:00
> Status: **Closed on 22 December 2026. Q1 is answered, Q2 is obsolete and has no answer**

## QUESTIONS

### Q1. Вид «Хамелеона» при сильных чарах

<!-- archaeology: node .kaif/tools/contour/review.mjs --search "Вид «Хамелеона» при сильных чарах" → 51 hits · read: interviews/interview_051_komp_invisibility_and_chameleon.md, interviews/interview_054_komp_040_scope.md, plans/79_komp_chameleon.md · prior: 054 Q1 and 15 December 01:44 require light cosmetics, readable gear, unchanged detection and no dot pattern. Which trial to play has not been chosen. -->
<!-- Origin: Codex · 2026-12-15 05:17 +03:00 · опыт 79, проба в установленной Full RU. -->

При 100 % меч и лук почти исчезают. В [пробе с общим эффектом](../.work/komp112/chameleon79/index.html) видны клинок, тетива и складки одежды. Разводы слабее, но решётку сквозь ткань я не различил. Вариант с точками исключён. Силу скрытности для врагов сохраняем.

**Адресат ответа:** [Выбор пробного варианта для игры](../plans/79_komp_chameleon.md).
<!-- Рекомендация агента — A. -->

- **A)** Дать мне поиграть с общим эффектом для героя и предметов. Лёгкое просвечивание продолжать искать отдельно.
- **B)** Оставить всё как сейчас, пока сквозь одежду не станет слегка виден фон.
- **C)** Предложу свой вариант.

**Answer:** [OWNER] 15 декабря 2026 года, 20:45 Минск. «Проба 100% принята кандидатом. Хочу немного более сильную прозрачность тела без зернистости и чрезмерных разводов. Скрытность для NPC сохранить полностью». [План проверки](../plans/79_komp_chameleon.md).

### Q2. Дата над компасом

<!-- archaeology: node .kaif/tools/contour/review.mjs --search "Дата над компасом" → 28 hits · read: interviews/interview_002_hosav_ru_perevod.md, plans/79_komp_chameleon.md, games/OblivionRemastered/FULL_010_INVENTORY.md · prior: unrelated — earlier compass question covers Conan. KOMP includes 4370, but its release fallback is undecided. -->
<!-- Origin: Codex · 2026-12-15 05:17 +03:00 · проверка мода 4370 в Full RU. -->

В установленной версии над компасом нет даты. В пробе мод показал надпись «Имперская тюрьма, Морндас, 01:02, 0/0/0». В редакторе надпись наложилась на вкладки. При загрузке героя на берегу она совсем не появилась. [Экран игры](../.work/komp112/editor177b/actual.webp) · [Редактор](../.work/komp112/editor177b/editor.webp).

**Адресат ответа:** [Отображение даты в версии 0.4.0](../bugs/181_DONE_komp_clock_widget.md).
<!-- Рекомендация агента — A. -->

- **A)** Если к выпуску дату не удастся исправить, выпустить 0.4.0 без этой строки. Вернуться к ней в следующей версии.
- **B)** Дождаться правильной даты, времени и названия места. Для выпуска проверить и новую игру, и загрузку сохранения.
- **C)** Предложу свой вариант.

**Answer:** ответа нет, вопрос устарел. [AI] 22 декабря 2026, 17:46 Минск. Он касался выпуска 0.4.0, а эта версия уже опубликована. Время на экране Николай вновь попросил 21 декабря в 18:22, работа идёт по [багу 181](../bugs/181_DONE_komp_clock_widget.md). [/AI]
