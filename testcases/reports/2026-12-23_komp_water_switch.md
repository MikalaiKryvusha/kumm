# Test run report — the switch «Ray-traced water», first time in the game

**Created:** 2026-12-23 13:22 +03:00 +03:00 · **Run by:** Claude Opus 5.6, main agent, seat release043, session eb1c91 · **Version/build:** Steam 1.512.105.0, published 0.4.2 Full RU (7c3aec8f4fc7) with the files of `feature/water-rays` over it, then the composed pack 778cfc4772d8, KrinikOblivionGraphics 1.1.0 build 12

## 1. Work

Cases W1 to W5 and W3b of [TC_komp_water_rays](../TC_komp_water_rays.md). Basis: [OWNER] 23 December 2026 10:24 Minsk · «Да, добавляем настройки.», the water by rays as a setting, off by default. 12:53 «воду лучами мне локально сделай, я поиграю посмотрю». <!-- attribution-ok: verbatim in STATUS.md, handover of session cf1bf3, and in interview 060 -->

## 2. Contour

The owner's machine, RTX 5070 Ti, 3840 x 2160, his settings, his view at the lake Rumare (save 276). The page is opened by the game's own action, the row is clicked with the mouse, the change is kept or refused in the game's own question.

REAL WORLD: accumulated — his save, his settings and all mods of Full RU; data and machine — his; path — Play in the launcher 0.5.2, settings page, mouse.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 12:59 +03:00 | `menu.py start w1`, `slot.py w1 open` | stopped, the reader of the rows blocked the remote. The game was closed by its window, exit 0, 64 saves verified |
| 2 | 2026-12-23 13:04 +03:00 | `slot.py w2 begin`, `menu.py page`, `vars`, `diff`, `click on`, then `hot.py w2` and the same again | exit 0. The old module changed nothing, the repaired one 21 variables |
| 3 | 2026-12-23 13:11 +03:00 | `menu.py start w3 again`, `click off`, `w5.py w3`, `leave w3 discard` | exit 0 |
| 4 | 2026-12-23 13:16 +03:00 | `build.py … .work/pack050/water1 --only water`, `komp_switch.ps1 … -Expect 7c3aec8f4fc7 -Launcher …0.5.2.exe -Backup .work/water_menu/backup042 -Apply` | exit 0, 5 files replaced, 1 added, 682 verified |
| 5 | 2026-12-23 13:18 +03:00 | the installed pack through Play, run w4: `vars`, `click on`, `leave keep`, four views, `measure` 8 s | exit 0, 64 saves verified |
| 6 | 2026-12-23 13:23 +03:00 | `komp_owner_play.ps1`, his own settings with the rays kept on, Nikolai plays | the game started, the log says «on» at 13:24:18, before the world |

## 4. Checks

Hygiene: `test_water_page.lua` 8 of 8, the old module 4 of 8, a module without the new log line 7 of 8 · `test_water_rays.lua` 14 of 14 · the composer compares two compositions
Functional run: the installed game · read: 60 variables before and after, the log of the module, the saved setting, stills in 4K

| Case | Status | Observation |
|---|---|---|
| W1 the page | pass | «Трассировка лучей в воде», «Выкл.», below «Качество отражений», name and description fit. 0 variables differ from the published pack |
| W2 one click on | pass, after a repair | «on» after 1.4 s, 21 variables of variant `land` and the true trees. The lake shows the shore, rocks and trees with leaves. Before the repair 0 variables changed |
| W3 keep, leave, start again | pass | «on» 1.5 s after the scripts are loaded, before the world, 0 variables differ from the evening before the exit |
| W3b refuse to keep | pass | «off» at once, 0 variables differ from W4 |
| W4 off | pass | all variables as in W1 but the four of the true trees, as designed. The water looks as before |
| W5 seven clicks, the last four within 1.1 s | pass | the last one counts, five switches in the log, no hang of the driver |
| the composed pack in his game | pass | off: 0 variables differ from the published pack. On: 0 differ from W2 |

Frame time with rays at the lake: 17.5 ms, 57 FPS, 8 s, worst frame 24.9 ms. No pair was measured in this run, the comparison stands in the [report of the morning](2026-12-23_komp_water_leaves.md), 71 → 58. The counter of the game showed 66 and 55 at the same view.

## 5. Found

- **The row switched and nothing happened.** `isWater` read an element of an array without `:get()`, the error was swallowed by its own `pcall`. The false row of the test without the game had the same wrong shape. Repaired in both, the module now writes the first row it cannot read into the log. EXP-0768, [game map](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md).
- In the tools: the place of a widget comes as 0, the row is put into the middle of the list instead · `SetCursorPos` counts in points scaled by 300 %, also in `komp_options.py` · Escape after a change asks a question.

Not looked at: W6 to W13, water underground, polished floors, the English page, a gamepad, the snow mountains (known to be missing).

## 6. Traces

`.work/water_menu/runs/w1` to `w4`: `lake_stock.webp`, `lake_on.webp`, `lake_fresh.webp`, `lake_off.webp`, `page_off.webp`, `look.webp`, the variables as json, `logs/UE4SS.log`.

## 7. Verdict

pass for W1 to W5. The switch works, is kept and goes back. It stands in Nikolai's game since 23 December 13:18, off by default, for his eye. The way back: the row itself, or `komp_restore.py` with `.work/water_menu/backup042`.
