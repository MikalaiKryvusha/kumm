# TC · The manager and the character saver without a second thread

> **Created:** 2026-12-24 03:42 +03:00 Minsk · seat lua046
> **Parent:** [bug 281](../bugs/281_DONE_komp_lua_second_thread.md) · queue 2 of [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · pack 0.4.6
> **Status:** M1 to M5, S1, S2 and S4 to S7 have passed on 24 December 2026, [report](reports/2026-12-24_komp046_lua281.md), S3, S5 while the library writes, S8 and S9 at 09:07 with the repaired module
> **Outbound:** runner `testcases/tools/komp_lua281.py`, the report goes to `testcases/reports/`

**Goal:** Maintain. The main menu, the button «Отзыв» and the portrait of the hero work as before, and no Lua of either mod runs outside the game thread.
**Basis:** [the cases of the character saver](TC_komp_character_saver.md), the sections about the blink and the main camera · [the logo and the button](reports/2026-12-19_komp_logo050.md) · bug 281, section Fix.
**Dimensions covered:** both languages of the menu; the window of the feedback closed, open, closed again, open while the game quits; the eye open, closed for less and for longer than the shutter waits; the export finished, cancelled in the same frame, cancelled while the camera moves, failed before the picture.
**Left out on purpose:** the crash itself, a race leaves no reproduction, the guard of the composer watches the pattern instead · Fixed Vanilla, its manager is the file of Full byte for byte, a test of the composer compares them · the editor in English, its main.lua differs in one word · the return from the world to the main menu, the repair does not touch that way · heroes of other races, the framing is untouched.

**One command,** from KUMM, the folder is the build he plays at that time:

```
python -B -X utf8 testcases/tools/komp_lua281.py turn <folder of the installed pack>
```

It takes the lock, installs the trial pack, runs Full RU and Full EN on a hidden desktop, brings his build back, compares the recipe and gives the lock. Nothing appears on his screen. **Smoke first:** M1, M2, S1 and S2 pass before the rest counts.

| Case | Steps | Expected | Status |
|---|---|---|---|
| M1 the main menu, ru and en | the title, a key, the menu | logo, version and button at full opacity, «Отзыв» or «Feedback», build 2 in the log, no error | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| M2 the button | one press | one KrinikOblivionFeedback.exe with a window | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| M3 the button again | a second press while the window is open | the same window, no second program, no cmd.exe left under the game, the game answers | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| M4 the button anew | the window is closed, a third press | it opens again, the log refuses nothing | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| M5 quit beside an open window, en | the game quits, the window is still open | the game ends within 60 s | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| S1 the editor | a new game, the movie is skipped, «Облики» | «Character editor ready», the page is open | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| S2 a portrait, the eyes open | export, a name, «Сохранить» | the file with a picture of 512 × 512, no waiting, camera, control, opacity and pose as before. This is the control of S3 | **pass** but for the movement of the hero, held since the portrait until the editor is left, S9 shows that he walks then, [report](reports/2026-12-24_komp046_lua281.md) |
| S3 a blink | the lids are held closed for 0.45 s from the press on, the shutter waits 0.68 s at most | the shutter waits at least once, the file is there, open eyes in the picture | **pass**, 24 December 09:07, [report](reports/2026-12-24_komp046_lua281.md) |
| S4 eyes that stay closed | the lids are held for 4 s | no file, «Глаза закрыты. Повторите снимок», the window stays, the view is back | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| S5 cancelled | «Отмена» in the same frame, and 150 ms later | no file, the window is gone, the view is back | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| S6 the picture fails | `komp_viewport_failure107.lua` | camera, opacity and control are back | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| S7 neighbours | another page and back, the file in the list, its card, the import | the card with the portrait, «import completed» | **pass**, 24 December 08:41, [report](reports/2026-12-24_komp046_lua281.md) |
| S5 while the library writes | «Отмена» 380 ms behind «Сохранить», the picture is asked for after 230 ms and there after 520 | no file of the hero, no `capture-…` in the folder of the presets three seconds later | **pass**, 24 December 09:07, [report](reports/2026-12-24_komp046_lua281.md) |
| S8 who holds the hero | the window for the name is opened and closed, no portrait | the look and the movement of the hero are as free as before | **pass**, 24 December 09:07, [report](reports/2026-12-24_komp046_lua281.md) |
| S9 after the editor | a name, «Готово», the question is answered, a step forward in the cell | nothing is held, the hero moves | **pass**, 24 December 09:07, [report](reports/2026-12-24_komp046_lua281.md) |

**By eye after the run:** the stills `menu_ru`, `menu_en`, `L281_closed`, `card` and the two portraits in `.work/lua281/runs/<run>/`.

**Without the game, hygiene:** the replay `lua .work/tmp/shutter_run.lua <folder of the saver>/`, open eye, waiting, too long, cancelled · 21 tests of the composer.
