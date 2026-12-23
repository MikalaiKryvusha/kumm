# A quieter compass and names without a plate

**Created:** 2026-12-23 15:24 +03:00 · **Parent:** [KOMP mod intake](README.md) · **Status:** pictures for Nikolai are being taken, he picks
**Outbound:** [Better Dialogue Menu 3289](nexus-3289.md) · runner `.work/hud_mods/hud_run.py`

[OWNER] 23 December 2026 Minsk · 15:01 «Было бы хорошо отыскать мод на менее заметный компас, может более светлых оттенков, или прозрачный» · 15:04 «И для имен людей в диалоге я прошу убрать темную подложку» · 15:07 «Компас покажешь мне варианты на выбор».

Read on 23 December 2026, 15:08 to 15:24, on the pages of Nexus through the browser with his account.

| Mod | What it does | Against our pack |
|---|---|---|
| [Better Dialogue Menu, 3289](https://www.nexusmods.com/oblivionremastered/mods/3289), Caites, file 11265 of 15 May 2025 | The black backgrounds of the options, the name and the tooltips become text outlines, the footer half transparent | 11 widgets, none of them in an archive of ours |
| [Classic HUD, 201](https://www.nexusmods.com/oblivionremastered/mods/201), WinterElfeas, 1.0.3 | Paper colours in place of black: compass, bars, spell icons, boxes. 119 textures | no asset shared, two textures are the compass |
| [Add-ons of Better HUD, 13](https://www.nexusmods.com/oblivionremastered/mods/13), Caites | Compass at 65 %, and at 65 % with 70 % opacity | they replace exactly the eight compass assets of Better HUD |

Compared by `.work/hud_mods/compare.py`, names of the assets only.

**Mods of other authors go into the pack.** [OWNER] 23 December 2026 Minsk, to the session 6533ebc5 · 15:59 «чужие моды выкладывать можно!!!!» · 16:00 «мы брали множество чужих модов!».

- [ ] Five variants, day and night, one view: now, light, small, small with 70 %, the present one with a see-through plate. The name plate with and without 3289. One page for him.
- [ ] His choice into his own game.
- [x] Compass in the pack: our own module KrinikOblivionCompass. [OWNER] 23 December 2026 15:41 Minsk · «свой мод компаса напишем». After 0.4.3. He picks the look from the pictures: colour, size, opacity. First step: the variant `glass` of the runner, it changes the opacity of the plate in the running game.
  - **The look he ordered.** [OWNER] 23 December 2026 15:54 Minsk, to the seat helper3 · «компас старайтесь нарисовать формы оригинальной» · «только меньше размером, и фон полупрозрачный». So: the shape of the game's own compass, smaller, a half transparent background. [AI] «Original» is read as the compass of the game, not the one of Better HUD that the pack shows now. How much smaller and how transparent is open, his eye decides on the pictures. [/AI]
- [ ] 🎯 The names without the plate go into 0.4.3 as our own change of the game's asset. [OWNER] 23 December 2026 15:56 Minsk · «имя в разговоре нравится, делаем в 0.4.3.».

**His order for the look,** [OWNER] 23 December 2026 15:55 Minsk · «меньше и прозрачнее в цвет бумаги хочу увидеть вариант» · «формы как оригинальный». Two drawings A and B, plate 55 % and 30 % opaque, 65 % size, stand first on the page `../OblivionRemastered/releases/0.5.0/comparison/hud/index.html`, made by `.work/hud_mods/paper.py` over his own pictures. They are drawings, not the game. He has not picked yet.

**His order after the page,** [OWNER] 23 December 2026 18:53 Minsk · «компас хочется чтобы ты через имейдж ген нраисовал по образцу оригинального.» · «Бумага более прозрачная, не такая яркая. А то, что в нем появляется - икогки врагов, перещер - без изменений». So: the plate and its frame are painted by an image generator after the picture of the game, the paper is dimmer and more see-through than A and B, and everything that appears in the compass, letters, marks and icons, stays as the game draws it. Neither A nor B is built. The route: `codex exec -i <reference> - < ask.txt`, `image_generation` is on there, the pictures land in `~/.codex/generated_images`, work in `.work/compass/gen`.

**His choice.** [OWNER] 23 December 2026 18:59 Minsk · «вариант 5 хороший. Но все сохрани три, пригодятся на выбор в будущем». Variant 5 is the tobacco paper at 35 % opacity. 19:01 «компас идет в KrinikOblivionHUD»: that is the name of the module for what we change on the screen, `tools/pack050/hud.py` of `feature/compass`, the three papers in `hud/compass` beside it. The name KrinikOblivionCompass above is given up.

**Variant 5 in the game,** 23 December 2026, 20:10 to 20:24, four runs on a hidden desktop, `.work/hud_mods/hud_run.py go paper5`, `5b`, `5c`, `5d`. [OWNER] 20:10 Minsk · «cybvfq rjvgfc», that is «снимай компас». The first three were wrong and he did not get them as finished: Better HUD drew its own widget over ours, the widget had lost its material, the frame was too light. The last one is his drawing: paper 137 97 55 for 140 99 62, opacity 0.34, scale 0.82, the frame as painted. The facts stand on the [game map](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md). His page: `../OblivionRemastered/releases/0.5.0/comparison/compass_game/index.html`. **His word:** [OWNER] 23 December 2026 20:50 Minsk · «компас нравится, для первой версии пойдет». In `0.5.0` since 20:59, bbaf8aa, `tools/pack050/hud.py`, the same bytes in every build. Open: an enemy's icon on the plate, English letters.

**How the compass of the game is made,** read on 23 December 2026, 18:50, out of the game's own archives, `retoc to-legacy --filter Compass`.
- `M_UI_Compass` draws the plate out of three pictures in `Art/UI/Modern/HUD/Compass`: `T_UI_Compass_Fill`, `T_UI_Compass_Frame`, `T_UI_Compass_Mask`, each 1024 by 128, DXT5, the pixels end 28 bytes before the end of the `.uexp`. The plate has its opacity in the alpha of Fill, 0.65 in the middle. So a see-through plate is a picture with less alpha, and the letters stay whole. `SetRenderOpacity` took them away because it works on the whole widget.
- The letters keep their colour as four floats (1.0, 0.939, 0.847, 1.0) inside `WBP_ModernHud_CompassCardinalPoint` and `WBP_ModernHud_Compass`, the marks are drawn from `T_UI_Compass_Point`.
- Better HUD replaces eight assets of the widget and none of the pictures. Its smaller version differs in one property, `RenderTransform` of `Root` with a scale of 0.82, and in one font size.
- `.work/compass/build.py out A=0.55 B=0.30` makes both variants of his order out of that: the outline, the notch and the grain of the game, colour of paper, bronze frame, brown letters, scale 0.82. Read back equal byte by byte. Not in the game yet: `python -B -X utf8 .work/hud_mods/hud_run.py go paperA paperB`, about ten minutes, lock kumm-hud, then the page.
