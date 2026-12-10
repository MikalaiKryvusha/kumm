# GUI, UI и UX — сфера знаний

> **Создано:** 2026-10-19 агентом по слову владельца; папку завёл владелец 14:57. Устройство — `manuals/README.md`.
> Разведка источников — `researches/22_gui_ui_ux_sources_recon.md`.
> [ВЛАДЕЛЕЦ] 2026-10-19 ≈ 15:10, чат: «по gui ui ux важно скомбирировать: - общий дизайнерский опыт от "акул" из мира дизайна - лучшие
> практики Godot, так как мы непосредственно с ним работаем - лучшие практики Unreal Enginee, так как в меню автор его выбрал».

[ИИ] Как понята тема: интерфейс игры — меню, настройки, экраны загрузки и модов, игровые панели. Наш путь (АР14, методичка §9): экран
сначала макет HTML/CSS в KUIPS, токены в одном файле, в игре — родной интерфейс Godot с темой из токенов, иконки SVG; касание ≥ 48 dp,
ползунок масштаба, лендскейп 16:9 первым; облик — Oblivion Remastered (медь, старое золото, бумага, кожа); экран настроек — как в играх на
UE5 (табы сверху, колонка настроек, превью справа, (i) с пояснением).[/ИИ]

## Конспект

`manuals/gui_ui_ux/SUMMARY.md` — приносит хук `tools/hooks/manuals.mjs --manual gui` (правка `game/Ui/`, темы `base.ui`, макетов
`design/`, `src/Unliminium.Ui/`, команды KUIPS): десять правил и три слоя в одном конспекте — дизайнеры, Godot, Unreal, плюс токены.

## Глубже — когда конспекта мало

Сырьё в `raw/` (только на этом компе; пересобрать — `bash tools/manuals/gui_sources.sh`). Три слоя по слову владельца и токены:

**1. Опыт сильнейших дизайнеров**
- Game Accessibility Guidelines — ≈ 108 правил: крупные и разнесённые элементы, изменяемый размер интерфейса, шрифт, контраст —
  `raw/game-accessibility-guidelines/INDEX.md`.
- Xbox Accessibility Guidelines — числа: текст на ПК ≥ 18 px при 1080p, на телефоне 72 px при 400 dpi, масштаб текста до 200 %, иконки
  растут вместе с текстом — `raw/xbox-accessibility-guidelines/INDEX.md`.
- Цели касания — Apple HIG (44×44 pt, минимум 28×28) — `raw/touch-targets/`; Android «at least 48dp×48dp» — онлайн (страница
  переадресует): https://developer.android.com/guide/topics/ui/accessibility/apps.
- Nielsen Norman Group — 10 эвристик юзабилити (чек-лист проверки каждого макета) — `raw/nngroup-heuristics/`.
- Онлайн, не скачано: Game UI Database (≈ 55 тыс. экранов 1 341 игры; 403 и неясные права) — https://www.gameuidatabase.com/; книги
  Селии Ходент — платные, бесплатны только статьи (https://celiahodent.com/resources/).

**2. Godot**
- Документация Godot — UI (контейнеры, якоря, скины, вариации типов темы, навигация фокусом), несколько разрешений (canvas_items + expand,
  `content_scale_factor` как настройка игрока, DPITexture для SVG) — общая копия `manuals/godot/raw/godotengine__godot-docs/repo/tutorials/ui/`,
  `…/tutorials/rendering/multiple_resolutions.rst`.
- Maaack Godot-Menus-Template — самый популярный открытый шаблон меню, настроек и загрузчика (GDScript — читать устройство) —
  `raw/Maaack__Godot-Menus-Template/`.
- ThemeGen — тема Godot из кода с семантическими цветами и вариантами (наша идея «токены → ThemeBuilder») — `raw/Inspiaaa__ThemeGen/`.

**3. Unreal Engine 5**
- Common UI (маршрутизация ввода в слоях интерфейса, стили отдельно от виджетов, навигация геймпадом), его быстрый старт, оптимизация UMG
  (Invalidation, Retainer, без привязок-атрибутов, один корневой Canvas), настройки Lyra (реестр → коллекции → панель, у каждой настройки
  описание, «условие правки» выключает настройку и говорит почему) — `raw/unreal-ui/INDEX.md`.
- [ИИ] Перенос на Godot (чтение разведчика, разведка 22): стек активируемых экранов → стек сцен Control под `App`; маршрут ввода →
  `_gui_input`/`accept_event()` и фокус; стили → тема и вариации из токенов; Invalidation → статичные Control без `_process` в кадре; реестр
  настроек Lyra → наша схема `settings.json`; условие правки → выключенная строка с причиной в (i).[/ИИ]

**4. Токены**
- W3C Design Tokens (первая стабильная версия 2025-10-28) — стандартный JSON токенов — `raw/design-tokens__community-group/`.
- Style Dictionary — токены → форматы платформ (у нас — тема Godot) — `raw/style-dictionary__style-dictionary/`.

Поиск: `rg -n -i "<слово>" manuals/gui_ui_ux/raw/ manuals/godot/raw/godotengine__godot-docs/repo/tutorials/ui/`
