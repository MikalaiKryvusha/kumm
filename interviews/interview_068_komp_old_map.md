# Быстрые переходы после обновления сборки

> Created: 2026-12-26 12:39 +03:00
> Status: ✅ ANSWER RECEIVED 2026-12-26 12:42 +03:00 · Q1 = A. Решение внесено в план проверки и в заметки к выпуску на обоих языках.
> Source: [Открытие мест на карте](interview_044_komp_map_discovery.md) · [Проверка старого сохранения](../testcases/reports/2026-12-26_komp050_t11.md)

## QUESTIONS

### Q1. Как сохранить быстрые переходы после обновления с 0.4.6?

<!-- archaeology: search "сохрани|быстр|перехо|обновлен" → 268 hits · read: interviews/interview_044_komp_map_discovery.md, interviews/interview_063_komp_mods42.md, interviews/interview_065_komp_050_pictures_version.md · prior: visible towns, travel after a visit. Upgrade handling remains undecided. -->
<!-- Origin: The coordinator, 26 December 2026. Full trial t11, seen_0339 and kept_1621. -->

В 0.4.6 герой мог перенестись к конюшне Брумы. После обновления он видит её на карте, но должен посетить снова. В проверенном сохранении из 43 названий для перехода осталось одно.

**Адресат ответа:** [план проверки сборки](../../OblivionRemastered/plans/187_epic186_phase1_trial_run.md).

- **A) (рекомендую)** Оставить правило первого посещения для всех. До Брумы довезёт возчик. Предупредим об этом в заметках к выпуску.
- **B)** Для старых героев отдельно проработать сохранение переходов. Новым героям по-прежнему придётся посетить город.
- **D)** Предложу свой вариант.

**Answer:** А <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 26 декабря 2026, 12:42 (+03:00) · chat -->
