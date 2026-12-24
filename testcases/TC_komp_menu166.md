# Cases · the separate transparent menu «Графика», pack 0.4.6

> **Created:** 2026-12-24 10:20 +03:00 Minsk · by the coordinator, seat main045f
> **Parent:** [plan 166](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · [plan 181](../../OblivionRemastered/plans/181_DONE_komp046.md)
> **Basis:** his order of 21 December 19:43 to 19:47, 22 December 17:42, 24 December 09:54 to 09:59, 10:05 and 10:11, all verbatim in plan 166 · the mockup he has chosen from, `tools/pack050/design/menu.html`
> **Status:** every case is seen in the game on 24 December 2026, [first start](reports/2026-12-24_komp046_menu.md), [the hand and the rest](reports/2026-12-24_komp046_menu_hand.md), build 27. Open: his own eye. The [cases of the withdrawn page](TC_komp_transparent166.md) keep what is known about the world behind the menu
> **Outbound:** `testcases/tools/komp_menu166.py`, the reports of the runs

**Dimensions:** how it is opened (mouse, Enter, gamepad) · input in the menu (mouse, keys, gamepad, typed number) · kind of row (slider, steps, preset) · state (whole, held, after a step, on the way in and out) · what interrupts (Escape, tab keys, danger, load, death, the window closes) · place (world, inside, title menu) · language · size of the screen · edition

## His order, sentence by sentence

| Case | His words | Situation and action | Expected | Status |
|---|---|---|---|---|
| smoke M1 | «Родную страницу не нужно трогать» | the page of graphics is opened, nothing pressed | the page of 0.4.5 with one row more at its top, «Настроить в игре», [OWNER] 24 December 13:03, its world stands and is blurred, its rows and sizes are the same | pass, m166a |
| smoke M2 | «отдельное меню с настройками, которое модно по кнопке специальной вызвать» · «игра снимается с паузы» · «почти такой же список настроек, но компактнее, левее, прозрачный воздушный» | the button is pressed | the list stands at the left edge, narrower, without plates, the world behind it is sharp and moves, the camera is the one of the hero | pass twice, m166a |
| smoke M3 | «когда хватаешь мышкой и держишь ползунок - все остальное кроме этого ползунка фейдом скрывается» | the slider of the grass is taken and held for more than 3 s | its row alone stays, the grass follows | pass, m166a |
| M4 | «Когд отпускаешь - меню вновь фейдом появляется» | let go | the menu is whole after 0.6 s | pass, m166a |
| M5 | «если кнопками кликаешь вправо влево, то меню исчезает фейдом, его нет 3 секунды и оно появляется. Если новое изменение приходит в этом окне до 3 секунд, то таймер сбрасывается» | a step, a second one 2 s later | back 3 s after the second one | pass, m166a |
| M7 | «Да,переход обратно в Графика» | Escape, twice in a row the whole way | the page of graphics, its world stands | pass twice, m166a |
| M8 | «Родную страницу не нужно трогать» | every place, size, opacity and visibility of the page before the press and after the return, read as one text | equal, both times | pass twice, 177 widgets, m166a |
| look | «Просто Графика» · «без плашек медленно» | a still beside the mockup at the same size | the title, no plates, the row in use on a light one, the dark left edge | the agent has seen it beside the mockup, his eye is open |

## Its own cases

| Case | Situation and action | Expected | Status |
|---|---|---|---|
| M6 | R in the menu, on every slider, after a rest and in the same frame as a step | the row in use has the number R gives on the page, in the row, the text and the engine | pass, g2, g3, 17 sliders |
| M9 | After the return with a changed number | the page knows of it: «Применить изменения» keeps it, leaving without it asks | pass, m166a |
| M10 | The window closes out of the open menu | the world runs, no layer of the freeze is left, the stack of menus is empty, the next window opens | pass, stack 0, m166a |
| M11 | The next window | the page as in M1 | pass, m166a |
| M12 | «кнопка должна открывать меню в любой момент», 24 December 12:19 · an enemy stands beside the hero while the menu is open | the menu stays, the sliders work. Creatures and people stand still behind the menu, his «Да, так даже лучше», 13:21, so nobody can hurt the hero there | pass, g3: a troll beside the hero, a creature that did not move for 9 s |
| M13 | the same words · the button while an enemy fights the hero | the menu opens as in M2 | partly: the menu opens beside a troll, a fight under way was not met. The module asks nothing about enemies |
| M13b | the hero dies behind the menu | as after any death: nothing of the menu is left, a save loads, the next window opens and its page is whole | pass, g4. The order to die waits until the menu is closed |
| M12b | The menu closes, people and creatures go on | the creature walks on, the world runs | pass, g3 |
| M14 | Q, E, A, D, F, T in the menu, given as the actions of the game | the menu stays, no page changes. T held resets nothing: on the page it resets every setting, in the menu that would be the window and the resolution too, which it does not show | pass, g3 |
| M15 | Every way out of the window after the menu, `komp_menu166.py ways` | the menus open again, bug 289 | pass, g3, seven ways, 21 of 21 |
| M16 | The title menu | no such button, the page of 0.4.5 | pass, g9 |
| M17 | A step, then Escape within the 3 s | the menu comes back first, a second Escape leads to the page | pass, g3, 12 of 12 |
| M18 | Mouse, keys and a gamepad of a hand, the game in front | as M2 to M7 | pass, g1, g2, mouse, wheel, keys, typed numbers, a lost focus, a gamepad |
| M19 | 720p, 1080p, 1440p, 4K, ultrawide | every word is read, nothing is cut | pass, g3, 1280x720 and 3440x1440, 3840x2160 all others |
| M20 | English | the same, no Russian word | pass, g4 |
| M21 | «внизу вот тут нужно показывать описание опции», 24 December 14:04 | the name and the words of the row with the light stand at the bottom beside the list, they go away with the rest | pass, g12, Russian. English with its longer words is open |
| M22 | «с 3 с до 5 с» | a step, a second one, the menu comes back 5 s after the last | pass, g12 |
| M23 | «Кнопка "Открыть" пляшет при ховере курсора», bug 297 | the button has the same width with the light and without it | pass by numbers, g12, 40 and 40 |
| M24 | «мы за настраивали мне графику лучами!», 24 December 13:58 · his own build with the water by rays, `komp_menu166.py water` | the switch works in the menu as on the page, the world behind it has the rays | pass, w2, 32 of 32, [run](reports/2026-12-24_komp_menu_with_water.md). His eye is open. Not for 0.4.6 |
| M25 | Finding 7 of the [review of 0.4.6](reports/2026-12-24_komp046_review.md): the handle is held and the game never reports its end. Escape, a second pull, Escape | Escape brings the menu back while the handle is held too, the next pull hides the rest again, the second Escape leads to the page. Until 0.4.6 Escape did nothing while the handle was held | model: pass, red on the menu of 0.4.6 · game: open, `komp_menu166.py lost <run folder>`, and once with a hand: hold the handle, press Escape |
| M26 | Finding 6: a call of the engine refuses while the menu goes, one layer of the freeze, both, the common layer, by Escape and by another page | the settings are free, the page is whole, the camera is in its box again, the log names the refusal, the next opening is as ever | model: pass, red on the menu of 0.4.6 · game: nobody has seen such a refusal |
| cost | The menu closed, open and still, a slider held | closed: no work of ours. Open: ten looks a second. Frames beside those of the game without a menu | read, g4: closed nothing, open 0.03 ms a look. The window of the game itself costs 10 ms a frame, on its own page too |

**Neighbours, house rule 39:** the other pages of the settings · the map and the inventory afterwards, their blur and pause · the sliders on the page itself, with «Применить», «Сбросить», «Сбросить всё» as in 0.4.5 · a preset on the page · the footer of the page after the return.

**Left out on purpose:** a player who has unplugged the mouse in the middle of a pull.
