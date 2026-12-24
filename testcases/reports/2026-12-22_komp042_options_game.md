# Test run report — poison and graphics sliders of the 0.4.2 candidate in the game, Full RU and Full EN

**Created:** 2026-12-22 19:14 +03:00 · **Run by:** Claude Opus 5.6, seat `combat` · **Version/build:** candidate `711e5202f989`, KrinikOblivionGraphics 1.0.0 build 5, Tweaks 1.0.0 build 10, Chameleon 0.9.0 build 2

## 1. Work

[TC_komp042_options](../TC_komp042_options.md), basis there. Request of the coordinator of 22 December 18:39. The offline half is in [2026-12-22_komp042_options](2026-12-22_komp042_options.md).

## 2. Contour

The owner's installed game, Steam 1.512.105.0, 4K, his graphics settings, his hero Криник. Installed with `komp_switch.ps1`, started through Play, saves and settings returned after each run. KompScene and the idle KrinikOblivionDevTools stayed beside the pack.

REAL WORLD: accumulated — the owner's quicksave and settings of December; data and machine — his saves, his PC; path — launcher, Play, Continue, menus by keyboard, inventory clicks through the game's own click event, not through the mouse. Not covered: a clean profile, another PC, a gamepad.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| o1 | 2026-12-22 18:43 +03:00 | `komp_run.ps1 -Name o1 -Who kumm-combat -Overlay <settings of 21 December without slider keys>` | 0 · 64 files equal |
| o2 | 2026-12-22 18:59 +03:00 | the same with `-Name o2 -Overlay <settings and quicksave written by o1>` | 0 · 64 files equal |
| o3 | 2026-12-22 19:06 +03:00 | Full EN, voices original, `-Name o3 -Overlay <settings from mark_settings.py>` | 0 · 64 files equal |

Afterwards the development build `d88877e75c2e` came back, 678 files equal by hash.

## 4. Checks

Hygiene: none in this report.
Functional run: three launches through Play. Read: engine variables, labels of the sliders, inventory rows, messages, UE4SS.log, frames, PresentMon.

| Case | RU | EN | Observation |
|---|---|---|---|
| S1 | pass | pass | 0.5 · 0.5 · 0.77 · 3 before Graphics was opened |
| S2 | pass | pass | Proven in o3: the file held no slider key, a marker in it (first person view 84.50) showed in the engine. In o1 the game wrote the defaults into the file at the start, which made the first proof ambiguous. Values compared, the picture was not laid beside 0.4.1 |
| S3 | pass | pass | one start line of Graphics build 5, no line of the removed mods, no Lua error in three logs |
| S4 | pass | — | 68.79 / 68.36 / 68.69 before, 68.75 / 68.02 / 69.23 after, same place and view. Of 72 variables only r.SSR.Quality moved, 3 to 1, as in earlier runs |
| G1 | pass | pass | eleven sliders, names, values, all eleven descriptions read in both languages |
| G2 | — | pass | keys 0.8, 0.85, 0.9, 0.85, mouse 0.85, 0.95, 1.15, engine equals label. The grass itself was not compared by eye |
| G3 | pass | — | 0.7 · 0.48 · 0.8 after Apply and after a restart |
| G4 | pass | — | button «Сбросить» in the question: 0.5 in the menu and in the engine |
| G5 | — | **fail** | 30, 200 and the last step give t.MaxFPS 30, 200, 0. **The sign ∞ is not drawn in English**, neither beside the slider nor in the description. Russian draws it |
| G6 | — | pass, partly | the saved 240 stays in the option and on the label after a visit. t.MaxFPS was 0 from the start, because the stand changed only Save_Settings.sav and GameUserSettings.ini kept 0. So this run does not show whether 240 is in force |
| G7 | **fail** | — | [bug 257](../../bugs/257_DONE_komp_slider_after_preset.md) |
| G8 | pass | not run | both sliders 60 to 140, saved 85.50 and 85.00 kept after a discard |
| G9 | pass | — | Market District, hour 23: lamps, braziers and signs lit |
| P1 | pass | pass | no question, flag 0 to 4, 7 doses to 6 |
| P2 | — | pass | poison on key 8, bow in hand: flag 0 to 4, 6 doses to 5, arrows 176 as before |
| P3 | pass | — | «Текущее оружие уже отравлено.», 6 doses stay |
| P4 | pass | — | «Сперва нужно экипировать оружие, чтобы его отравить.» and «Посохи нельзя отравить.», 6 doses stay |
| P5 | pass | — | «Слабый яд недомогания» on the short sword, 2 doses to 1 |
| P6 | pass | — | poisoned after save, restart and load. After two strikes that landed the flag is 0. The harm of the poison to the target was not read |
| P7 | pass | pass | «Are you sure you want to delete this spell?» waits. English text in Russian is bug 251 |

## 5. Found

- G5 in English and G7, see above. The coordinator took both for the next candidate `70ca259fe206`.
- Text of «Детализация Nanite»: «Вправо — больше деталей», a dash instead of a verb, against house rule 33.
- Three false signs came from the stand: an enemy killed the hero behind the open menu, a click hit the selected spell because English sorts the list differently, SetCursorPos alone does not move the game's slider.
- `komp_restore.py` refuses to go from Full EN with original voices to the development build. Switch to `-Lang ru -Voice SynthVoiceRu` first.

## 6. Traces

`.work/komp042/_work/runs/o1`, `o2`, `o3`: frames, logs, hashes. Keep o1 and o3 for G5 and G7. Case scripts: `testcases/tools/komp_options.py`, `testcases/tools/komp-options/`:

- `gcases.py <run> texts|cancel|apply_light|group|fov|cap|grass`: the Graphics page by keyboard, counted in enabled rows
- `pcases.py <run> open|list|click|answer|close`: poison through the inventory, `click "#28"` takes a row by its index
- `mark_settings.py <old settings> <folder> <old limit>`: English, limit 240, marker 84.50
- The marked English settings file lies ready in `.work/komp042/_work/overlay_en_240`.
- `drag.py`, `p7.py`, `esc.py`, `console.py`: mouse, spell question, discard, console lines. `drag.py` and `esc.py` name the run and the button place inside

The 26 frames of the Chameleon were taken in o1, the owner accepted look 1 at 19:01.

## 7. Verdict

partial — every «must» of the candidate has a result except G8 in English. Two fail: G5 in English and G7. Both need the next candidate.
