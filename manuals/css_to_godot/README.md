# CSS мастера → Godot C#

Сфера переноса макетов KUIPS (HTML/CSS) в родной интерфейс Godot. Заведена 2026-10-24 по слову владельца: «может тебе нужен конспект?
Таблица соответстчия CSS -> C#» · «а то ты макеты в одном языке рисуешь, а в игре рисуешь на другие языке - и получается рассинхрон при
переносе». Конспект — `SUMMARY.md` (его приносит хук `tools/hooks/manuals.mjs --manual css`).

## Глубже

- Документация Godot (копия на диске): `manuals/godot/raw/godotengine__godot-docs/repo/classes/` — `class_stylebox*.rst`,
  `class_viewport.rst` (`use_hdr_2d`, `oversampling`), `class_subviewport.rst` (`size_2d_override`), `class_fontvariation.rst`,
  `class_canvasitem.rst` (`use_parent_material`), `tutorials/rendering/hdr_output.rst`, `tutorials/shaders/shader_reference/canvas_item_shader.rst`.
- Наш код: `game/Ui/HeroKit.cs` (`Ornate.*`), `game/Ui/SrgbLayer.cs`, `game/Dev/WebpShot.cs`, `game/modules/base.ui/shaders/`.
- Разборы с замерами: `bugs/17_debug_shot_dark_under_hdr.md`; EXPERIENCE: EXP-0051, EXP-0069, EXP-0071, EXP-0072, EXP-0073.
- Компоненты и схемы тем — соседние сферы `manuals/ui_components/`, `manuals/design_schemes/`, `manuals/gui_ui_ux/`.
