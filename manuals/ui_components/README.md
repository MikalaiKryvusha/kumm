# Компоненты интерфейса — сфера знаний

> **Создано:** 2026-10-21 агентом по слову владельца (идея 12, план 61). Устройство сферы — `manuals/README.md`.
> Разведка — `researches/47_ui_component_library_recon.md`.
> [ВЛАДЕЛЕЦ] 2026-10-21 ≈ 09:07–09:08, чат (дословно — `ideas/12_component_sheet_and_design_schemes.md`): «лист с компонентами - иди на
> разведку в интернте, что это такое, напиши конспект, зарегистрируй хук на чтение этого методологического пособия - переиспользуемые
> компоненты, которые переиспользуются везде по приложению» · «таким образом дизайны ui/ux будут согласованы, консистентны и в одном
> "подчерке" и стиле по всему приложению - игре».

[ИИ] Как понята тема: лист компонентов — это то, что индустрия зовёт библиотекой компонентов (UI kit, часть дизайн-системы): каталог
переиспользуемых элементов интерфейса — кнопок, стрелок, вкладок, карточек, поп-апов, диалогов — с вариантами, состояниями и правилами,
куда что ставится. У нас каталог — отдельный лист KUIPS, а в игре компонент — вариация типа темы Godot или свой класс Control.
Сестринская сфера — `manuals/design_schemes/` (дизайн-схема каждой цветовой темы).[/ИИ]

## Конспект

`manuals/ui_components/SUMMARY.md` — приносит хук `tools/hooks/manuals.mjs --manual components` (правка макетов `design/`, `game/Ui/`,
`src/Unliminium.Ui/`, команды KUIPS): что такое лист компонентов, путь «сначала загляни в лист», что пишется о компоненте, как он ложится
на KUIPS и Godot.

## Глубже — когда конспекта мало

Сырьё в `raw/` (только на этом компе; скачано `python tools/manuals/page_source.py ui_components <слаг> …`, список URL — в разведке 47
«Sources»):

- Brad Frost, «Atomic Design», гл. 2, 3, 5 — атомы → молекулы → организмы → шаблоны → страницы; имена компонентов без привязки к экрану;
  «родословная» компонента; синхронность каталога и продукта — `raw/brad-frost-atomic-design/INDEX.md`.
- Brad Frost, «A Design System Governance Process» — десять шагов: сначала библиотека, потом разговор, «снежинка» или система —
  `raw/bradfrost-governance/INDEX.md`.
- NN/g, «Design Systems 101» — стиль-гайд · библиотека компонентов · библиотека паттернов; поля записи компонента —
  `raw/nngroup-design-systems/INDEX.md`.
- GOV.UK Design System — живая страница компонента (кнопка) и правила приёма нового компонента (Useful · Unique → Usable · Consistent ·
  Versatile) — `raw/govuk-design-system/INDEX.md`.
- Figma — главный компонент и экземпляры, варианты, свойства компонента, публикация библиотеки — `raw/figma-components/INDEX.md`.
- Storybook — каталог компонентов «историями» состояний, args, автодокументация — `raw/storybook-docs/INDEX.md`.
- Material Web (M3) — типы кнопок, состояния, цепочка токенов компонент → система → значение — `raw/material3-web-components/INDEX.md`.
- Unreal — шаблоны виджетов UMG, `UCommonButtonStyle` (состояния как данные: Normal · Selected · Disabled × hover · pressed) —
  `raw/unreal-widget-templates/INDEX.md`; обзор Common UI — `manuals/gui_ui_ux/raw/unreal-ui/`.
- Riot, клиент League of Legends — модальные окна из фронтенд-UI-kit — `raw/riot-league-client-ui-kit/INDEX.md`.
- Godot — вариации типов темы и экземпляры сцен — общая копия `manuals/godot/raw/godotengine__godot-docs/repo/tutorials/ui/gui_theme_type_variations.rst`,
  `…/tutorials/scripting/nodes_and_scene_instances.rst`.

Поиск: `rg -n -i "<слово>" manuals/ui_components/raw/ manuals/godot/raw/godotengine__godot-docs/repo/tutorials/ui/`
