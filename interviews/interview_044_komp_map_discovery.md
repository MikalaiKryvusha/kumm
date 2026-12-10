# Интервью 044. Открытие мест на карте

> Topic: Определить, какие метки игрок видит до первого посещения.
> Source of the idea: поручение Николая от 10 декабря и [отчёт по модам Oblivion Remastered](../reports/komp_mod_research_2026_12_10_ru.md).
> Created: 2026-12-10 16:53 +03:00
> Status: ✅ Ответы внесены 2026-12-10 18:00 +03:00

## Данные для выбора

Пожелание отложить быстрое перемещение до посещения городов уже зафиксировано. Правило показа новых меток не установлено.

Additional Map Markers и No Starting Map Markers затрагивают 16 общих записей мира и ячеек. Две записи также меняет Overhaul. У Additional Map Markers есть файл Already Visible. Доступность быстрого перемещения проверяем отдельно. На декабрьском стенде русский файл Overhaul заменил одноимённый JSON основного мода.

[No Starting Map Markers](https://www.nexusmods.com/oblivionremastered/mods/259) · [Additional Map Markers](https://www.nexusmods.com/oblivionremastered/mods/479?source_placement=requirements&tab=description) · [Overhaul](https://www.nexusmods.com/oblivionremastered/mods/3404?tab=posts) · [Вариант Already Visible](https://www.nexusmods.com/oblivionremastered/mods/479?tab=files) · [Русский файл Overhaul](https://www.nexusmods.com/oblivionremastered/mods/3915?tab=description)

## QUESTIONS

### Q1. Показывать ли на карте новые достопримечательности заранее?

- Ситуация. У No Starting Map Markers города видны заранее. Additional Map Markers открывает свои места по мере посещения.
- Действие. Игрок смотрит карту новой игры.
- Результат. Выбираем, давать ли подсказки о новых местах заранее.
- Проверка. Сверить значок и быстрое перемещение до и после визита.

**Answer target:** `games/OblivionRemastered/PACK_CANDIDATES.md`, решения по 259, 479, 3404 и 3915

<!-- archaeology: rg -ni "No Starting Map Markers|Additional Map Markers" interviews plans GOAL.md MASTER_PLAN.md → 1 hits · read: plans/63_EPIC_oblivion_russian_base_and_bench.md · prior: unrelated — Пожелание отложить быстрое перемещение до посещения городов уже зафиксировано. Правило показа новых меток не установлено. -->

- **A) (рекомендую) Новые места обнаруживаются в пути**
  - Ситуация. Город и новый колодец не посещены.
  - Действие. Игрок открывает карту.
  - Результат. Город виден и закрыт для перемещения. Колодец появится после визита.
  - Проверка. Сверить два значка.
- **B) Показывать новые места серым**
  - Ситуация. Новый колодец не посещён.
  - Действие. Игрок открывает карту.
  - Результат. Значок колодца виден заранее. Перемещение откроется после визита.
  - Проверка. Сверить видимость и флаг посещения.
- **D) Свой ответ**

Рекомендую A. Города дают ориентиры, а новые места игрок находит по дороге.

**Answer:** A) <!-- owner-review: by Mikalai Kryvusha (KOT KRINIK) · 10 декабря 2026, 17:10 (+03:00) -->

## Внесённые решения

| Вопрос | Что принято в работу |
|---|---|
| Q1 | Новые достопримечательности появляются после посещения. Города видны заранее, быстрое перемещение открывается при первом посещении. |
