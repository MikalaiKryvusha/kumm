# Cases · the hour of the game above the compass

> **Created:** 2026-12-23 · **Parent:** [bug 181](../bugs/181_DONE_komp_clock_widget.md)
> **Status:** C1 to C5, N1 and P1 pass, [run](reports/2026-12-23_komp050_hud_clock.md). C6, C7, N2, N3, N4 and K1 are open
> **Outbound:** module `github/mods/KrinikOblivionHUD`, step `tools/pack050/hud.py`, both in `feature/hud-clock` · runner `.work/compass/run_clock.py`

Basis: [OWNER] 23 December 2026 20:16 Minsk · «навай попробуем над компасом. свой мод» · 21 December 18:22 «не хватает мода с отображением времени дня».

Covered: the start, set hours with both ends of the day, midnight in motion, the pace of the pack, a cave, a second world after a load, the cost. The truth is `ATMSubsystem:GetTime`, read at the same moment. Not covered: a gamepad, HDR, resolutions other than 4K.

## Smoke

| Case | Steps | Expected | Status |
|---|---|---|---|
| C1 | Continue the save | One line «HH:MM» above the plate, the minute of `GetTime` | pass, 12:04 |

## Boundaries

| Case | Steps | Expected | Status |
|---|---|---|---|
| C2 | `set gamehour to` 0 · 7.1 · 13.5 · 23.99 at timescale 0 | 00:00 · 07:06 · 13:30 · 23:59 | pass, all four |
| C3 | 23.95, timescale 600 | goes over midnight and stays equal to `GetTime` | pass, 00:21 |
| C4 | timescale 10, 13 seconds | two minutes more | pass, 00:25 to 00:27 |
| C5 | `coc` into a cave, timescale 600, then 18.25 | the hour goes on inside, 18:15 | pass, 00:34 to 01:10, then 18:15 |
| C6 | Load another save | the line is right again within a second | |
| C7 | Wait an hour with T, sleep | the new hour at once after the window | |

## Neighbours

| Case | Steps | Expected | Status |
|---|---|---|---|
| N1 | Look at the compass by day and by night, 4K | plate, letters and marks as accepted, the line touches nothing | pass |
| N2 | Menu, map, Delete, photo mode | the line goes with the compass | |
| N3 | Resource HUD with its clock on | one clock on the screen, see bug 181 | |
| N4 | The archive without the module | an empty place, no text | |

## Control

| Case | Steps | Expected | Status |
|---|---|---|---|
| K1 | The module without our archive | one log line, no line on the screen, no search in every frame | |

## Cost

| Case | Steps | Expected | Status |
|---|---|---|---|
| P1 | One minute in the world, the lines «clock, frames» and «clock, new minutes» of `MSPR.log` | under 1 µs in a frame on average, the worst call is named | 1.8 µs a frame, the worst 187 µs. Over the 1 µs of the plan, far below the budget of 1 ms |
