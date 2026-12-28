# The switch «Ray-traced water» of the Graphics page, Full 0.5.0

> **Created:** 2026-12-23 11:46 +03:00 +03:00
> **Parent:** [plan 143](../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) · [bug 256](../bugs/256_DONE_komp_graphics_reapply.md)
> **Status:** W1 to W5 pass, 23 December 2026 13:04 to 13:21, [run](reports/2026-12-23_komp_water_switch.md). W14 and W15 pass, [run](reports/2026-12-23_komp_trial2_bridge.md). W5 to W8 and W16 pass in the menu «Графика», 24 December, [run](reports/2026-12-24_komp_menu_with_water.md). W10 passed the presence check on 28 December in Full RU 0.6.0. W17 passed both paths in build 42. W11 to W13 are open. The switch is ON in Nikolai's own settings since 13:22, so a run with his settings starts with rays
> **Outbound:** module `github/mods/KrinikOblivionGraphics/Scripts/WaterRays.lua`, step `tools/pack050/water.py`, both in `feature/water-rays` · runner `testcases/tools/komp-water/menu.py`

**Basis.** [OWNER] 23 December 2026 10:24 Minsk · «Да, добавляем настройки.» to the question whether the water by rays becomes a setting, off by default. 10:47 he asked whether the screen trace is off then, it is. The values are variant `land` of `rays.py` with the coarse true trees, seen and measured in the runs of the night.

**Dimensions.** State of the switch (off, on, on at the start) · moment of a click (at rest, while the switch works) · level of reflection quality (0 to 3) · the player's own «Lumen Hardware RT» (off, on) · video card (with rays, without) · place (lake, bridge, underground, polished floor) · language. Not covered: cards with 8 to 12 GB, cards of AMD and Intel, the first start of a new player.

## Hygiene, without the game

`lua tools/pack050/test_water_rays.lua <Scripts>`: 14 cases against a small engine, twelve broken modules are refused. It watches every write: while the rays run, nothing of the ray world may change. `test_build.py`: the composer with the new row.

## In the game

| # | Kind | Case | Expected | Status |
|---|---|---|---|---|
| W1 | smoke | The page «Графика», the row below «Качество отражений» | «Трассировка лучей в воде», «Выкл.», its text fits. All variables of `rays.py read` equal those of the published pack | pass |
| W2 | smoke | One click to «Вкл.», back to the lake of his save | The log says «on». The variables of variant `land`, true trees. The water shows the shore without the trail of the bow, the trees with leaves. The game lives | pass, after a repair |
| W3 | smoke | «Применить изменения» (F), leave the page, leave the game, start it again | The row says «Вкл.», the water is by rays from the first look at the world | pass |
| W3b | boundary | «Вкл.», then leave the page without F and refuse to keep the changes | The row and the water are back at «Выкл.» | pass |
| W4 | | Back to «Выкл.» | Every variable has its value of W1, but for the four of the true trees. The picture as in W1 | pass |
| W5 | boundary | On and off six times, the last clicks while the switch is still at work | The last click counts, no hang of the video driver | pass |
| W6 | | All four levels of reflection quality while the switch is on, then the same while it is off again | On: the water stays. Off: `Allow`, `DownsampleFactor` and `MaxRoughnessToTraceForFoliage` are those of the level | pass in the menu, w2, 24 December |
| W7 | neighbour | The player's own «Lumen Hardware RT» on and off, with the switch on | His light goes over to rays and comes back, the water stays | pass in the menu, w2, 24 December |
| W8 | neighbour | «Сброс» of the page with the switch on. A slider and a quality level beside it | The switch goes to «Выкл.», the water too. The sliders work as before | pass in the menu, w2, 24 December |
| W9 | | The snow mountains in the lake, his view | They stand in the water as on the screen trace, frames `rays23_3/lake4_*.webp` | pass for the values, [run](reports/2026-12-23_komp_water_far.md). The module sets the same values, seen at the bridge, not at the lake |
| W14 | | A far shore over open water: the Niben bridge, his save of 23 December 13:32, `.work/water_menu/bridge` | Forest, shore and rocks stand in the water up to the far bank, no brown strip with a straight edge, no sky between the trunks | pass with the installed module, 23 December 14:26, [run](reports/2026-12-23_komp_trial2_bridge.md) |
| W15 | neighbour | A door into a house and back, a journey to another town, a load, with the switch on | The log names new far land only when a new world came, the far water stays whole | pass by `coc` and a load after death, 225 new pieces in 12 ms, [run](reports/2026-12-23_komp_trial2_bridge.md) |
| W16 | neighbour | The window of the settings is opened with the switch on, and left without a change | All numbers of the water stay, [bug 298](../bugs/298_DONE_komp_settings_window_brings_ssr_back.md) | pass, w2, red in w1 |
| W17 | smoke | [Bug 315](../bugs/315_DONE_komp_water_rays_one_failed_question.md), build 40: a start with the saved choice «Вкл.», once as it is, once with the first question made to fail inside its protected call before the remote is available | As it is: rays from the first look on. With the failed question: one line «did not say» in the log, the saved choice stays 1, rays behind the next door | [passed both starts on build 42](reports/2026-12-28_coord35.md#single-failed-query), normal activation of the Vilverin exit |
| W10 | | Water underground, a polished floor, metal, on and off | No black or empty reflection | [pass in the palace and Vilverin02](reports/2026-12-28_coord35.md#vilverin-and-the-palace). Weaker highlights on the left remain a separate visual difference. |
| W11 | cost | The lake and the Market District, off of this build against the published pack, then on | Off: no difference beyond the scatter. On: about 71 → 58 and 55 → 49 FPS as measured at night | open |
| W12 | failure | A card without rays, simulated | The row goes back to «Выкл.», the screen trace stays | open |
| W13 | | The English edition | «Ray-traced water», «Off» and «On» | open |
