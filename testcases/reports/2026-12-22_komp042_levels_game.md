# Test run report — sliders under quality levels and the sign of no frame limit, candidate 0.4.2 in the game

**Created:** 2026-12-22 19:44 +03:00 · **Run by:** Claude Opus 5.6, coordinator · **Version/build:** candidate `cd5a8feb0185` (`.work/komp042/_work/full12`), KrinikOblivionGraphics 1.0.0 build 9, Tweaks build 10, Chameleon 1.0.0 build 2

## 1. Work

G5, G7, G8 in English and G10 to G14 of [TC_komp042_options](../TC_komp042_options.md), after the [first run](2026-12-22_komp042_options_game.md) failed on G5 and G7. Basis: [bug 257](../../bugs/257_DONE_komp_slider_after_preset.md) and the owner's words on the sign, 22 December: 18:47 «Символ бесконечности у шкалы кадром нужно больше в раза 2», 19:23 «Меньше символ бесконечности» and «С равными петлями слева справа», 19:24 «Во, хорошо» and «Вот сейчас хорошо стоит».

## 2. Contour

The owner's installed game, Steam 1.512.105.0, 4K, his hero and settings, started through Play. KompScene and the idle KrinikOblivionDevTools beside the pack. The AI was switched off for the menu cases.

REAL WORLD: accumulated — his quicksave and settings; data and machine — his PC; path — Play, Continue, Graphics by keyboard, the number box and «Сбросить» by mouse. Not covered: a gamepad, another resolution, a clean profile.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| r1 | 2026-12-22 19:16 +03:00 | `komp_run.ps1 -Name r1 -Who kumm-release`, candidate c44c54544bd6, build 7 | 0 · 64 files equal |
| r2 | 2026-12-22 19:26 +03:00 | the same with `-Name r2`, build 8 put in place of the installed script | 0 · 64 files equal |
| r3 | 2026-12-22 19:33 +03:00 | `-Name r3 -Overlay <Save_Settings.sav written by r2>`, build 9 put in place of the installed script | 0 · 64 files equal |
| r4 | 2026-12-22 19:38 +03:00 | cd5a8feb0185 installed with `komp_switch.ps1 -Lang en`, Russian voices, `-Name r4 -Overlay .work/komp042/_work/overlay_en_240` | 0 · 64 files equal |

The script of r3 is byte for byte the one of cd5a8feb0185 (sha256 b23dec0700f893c9…). Afterwards the development build d88877e75c2e came back, 678 files equal.

Cases: `python -X utf8 testcases/tools/komp-options/gcases.py <run> group|own|undo|saved|groups|sign|cap|fov`.

## 4. Checks

Hygiene: komp_level257.lua and 14 broken versions, komp_numeric258.lua, test_build.py 16 of 16, test_fonts.py 12 of 12, test_options.py 14 of 14, test_mod_versions.py 9 of 9.

Functional run: four launches through Play. Read: engine variables, labels of the sliders, frames.

| Case | RU | EN | Observation |
|---|---|---|---|
| G5 | pass, 200 and ∞ | pass | t.MaxFPS 30, 200, 0. The sign is drawn in both languages, the digits come back in their own font and size |
| G7 | pass | pass, one level | grass and shrubs 0.4 / 0.8 / 1.0 / 0.8 with the levels on the first visit, 0.4 / 0.8 on the third, label equals engine |
| G8 | — | pass | 60 and 140 in both views, 84 and 85 back after Reset |
| G10 | pass | — | one level down, Apply, left, opened again, restart: 0.4 and 0.4 everywhere |
| G11 | pass | — | own grass 1.15 and Nanite 1.3 after two visits. The case names 0.8, 1.3 was used |
| G12 | pass | — | after «Сбросить» level 2, grass 1.15, shrubs 0.8 |
| G13 | pass | — | Low: shrubs 0.1, Nanite 1.5. Ultra: 1 and 1. Lights 3 in every step and after «Сбросить» |
| G14 | pass | — | a click into ∞ and away leaves the limit off, typing 60 gives 60 |

G7 in full, G11 and G12 ran on build 7, the third visit and the first half of G10 on build 8, the restart, G5, G13 and G14 on build 9. On build 9 the levels were seen through G13 in Russian and one level in English. G11 was not repeated on build 9.

## 5. Found

- Build 7: on a later visit a level ended at the lower end of the track, 0.2 and 0.1. Rows of closed pages answer to a changed variable with zero. Fixed in build 8.
- Build 8: the overall preset left Nanite at 2 on Low and the light distance at 0.9, «Сбросить» left it at 1. The game skips a number the row already holds. Fixed in build 9.
- Build 7: the digit 8 on its side has unequal loops, the owner refused it. The sign comes from Roboto of the engine now, bold, 1.2 of the size.
- Open, S3: a limit of 240 saved by 0.4.1 shows 240 and stays as long as the slider is not touched. After it was moved and «Reset» was pressed, the option read 200, the end of the track. Read once, in r4.

## 6. Traces

`.work/komp042/_work/runs/r1` to `r4`, frame trace of the levels `.work/slider257/trace.py`.

## 7. Verdict

pass for the sliders and the sign of cd5a8feb0185. Poison, light, load and frame rate were proven on 711e5202f989. Between the two only the script and record of KrinikOblivionGraphics, one English description and the version of the Chameleon were changed.
