# Дизайн-схемы тем — сфера знаний

> **Создано:** 2026-10-21 агентом по слову владельца (идея 12, план 61). Устройство сферы — `manuals/README.md`.
> Разведка — `researches/48_design_schemes_per_theme_recon.md`.
> [ВЛАДЕЛЕЦ] 2026-10-21 ≈ 09:07–09:08, чат (дословно — `ideas/12_component_sheet_and_design_schemes.md`): «Дизайн схемы (я пишу в
> множественном числе, так как у нас есть темы, значит под каждую тему будет своя дизайн схема) - иди на разведку в интернте, что это
> такое, напиши конспект, зарегистрируй хук на чтение этого методологического пособия».

[ИИ] Как понята тема: дизайн-схема — набор именованных решений вида, из которых рисуется каждый экран: роли цвета (поверхность, текст,
акцент, рамка, выбранное, тревога), цвет на каждой заливке, состояния, поверхности с тенями, шкала шрифтов, шкала отступов, линии и
радиусы, движение, материалы (кожа, бумага, литое золото). Тема — другой набор значений для тех же имён; поэтому у каждой из шести тем
`tokens.json` — своя схема. Сестринская сфера — `manuals/ui_components/` (лист компонентов).[/ИИ]

## Конспект

`manuals/design_schemes/SUMMARY.md` — приносит хук `tools/hooks/manuals.mjs --manual schemes` (правка `tokens.json`, `ThemeBuilder`,
макетов `design/`, команды KUIPS): что такое схема, три яруса токенов, как одна схема на тему вытекает из них, что показывает лист схемы,
контраст, наш `tokens.json` сегодня.

## Глубже — когда конспекта мало

Сырьё в `raw/` (только на этом компе; пересобрать — `bash tools/manuals/design_schemes_sources.sh`):

- Material 3 — схема цвета = роли + «on»-цвета, тональные палитры, схема из одного цвета — `raw/material3-color-roles/INDEX.md`.
- Radix Colors — шкала из 12 ступеней, у каждой ступени своя работа; семантические и «переменчивые» псевдонимы — `raw/radix-colors/INDEX.md`.
- GitHub Primer — base → functional → component, режимы, темы высокого контраста — `raw/primer-color/INDEX.md`.
- Atlassian — анатомия имени токена, темы, роли цвета, поверхности и тени, шаг 8 px, шкала шрифтов — `raw/atlassian-tokens/INDEX.md`.
- Adobe Spectrum — primitive · semantic · component, шкалы по целевому контрасту для каждой темы — `raw/adobe-spectrum/INDEX.md`.
- Figma — коллекции и режимы переменных (режим = одно значение на тему) — `raw/figma-variables-modes/INDEX.md`.
- Nathan Curtis, «Naming Tokens in Design Systems» — уровни имени токена, «Theme ≠ Mode» — `raw/curtis-naming-tokens/INDEX.md`.
- WCAG 2.2 — контраст текста 4,5:1, элементов управления 3:1, цвет не единственный признак — `raw/wcag-contrast/INDEX.md`.
- GOV.UK — живая страница схемы цвета: роль, hex, где применять, «не копируйте hex» — `raw/govuk-colour/INDEX.md`.
- Уже на этом компе (в других сферах): W3C Design Tokens, формат и resolver тем — `manuals/gui_ui_ux/raw/design-tokens__community-group/`;
  стили Unreal Common UI — `manuals/gui_ui_ux/raw/unreal-ui/`; вариации типов темы Godot —
  `manuals/godot/raw/godotengine__godot-docs/repo/tutorials/ui/gui_theme_type_variations.rst`.

Поиск: `rg -n -i "<слово>" manuals/design_schemes/raw/ manuals/gui_ui_ux/raw/design-tokens__community-group/`
