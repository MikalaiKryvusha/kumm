# TC · Launcher 0.6.0 stays open while the game starts

> **Created:** 2026-12-26 Minsk · **Parent:** [epic 84](../plans/84_EPIC_launcher060.md), «The window stays until the game is there» · **Status:** all pass on the released file except S8, last run on the build before, [report](reports/2026-12-27_launcher060_release.md)

**Basis.** [OWNER] 26 December 2026 22:14, 22:15, 22:18, 22:29 Minsk, verbatim in epic 84: the launcher stays open while the game starts, a spinner with «Отмена», one line about Cyrodiil for one start, variant A of the mockup. The real start: [three measured starts](reports/2026-12-26_launcher060_start_watch.md).

**Dimensions covered:** how the start goes on (window, no window, box of the loader, end without a window, a second program takes over) · what the player does (waits, cancels, closes the launcher, changes the language, starts again, sends feedback) · language, both · scale 100 and 300 percent · all 300 lines on the plate. **Left out:** a start on the visible desktop, there the front goes from the launcher to the game, and a second monitor.

| Case | Kind | Steps | Expected |
|---|---|---|---|
| S1 | smoke | «Играть», wait | the plate as on the mockup, a line of the list, nothing else to press but «Отмена». The two small windows of the game change nothing, its real window closes the launcher, the game runs on |
| S2 | smoke | «Играть», «Отмена», «Играть» | no process of the start is left, the first screen is back, the second start goes through |
| S3 | failure | the loader shows its box | the box is gone, «Игра не запустилась», «Запустить снова» starts the game |
| S4 | failure | the game ends without a window | after ten seconds «Игра не запустилась», «Закрыть» leads back |
| S5 | neighbour | the same, «Отзыв» | the program of the feedback opens |
| S6 | boundary | the launcher is closed during the start | the game goes on |
| S7 | boundary | the first program ends, another one comes five seconds later | no word of a failure |
| S8 | boundary | no window for two minutes | the line says that it takes longer, nothing is ended, the cost of the launcher is printed |
| S9 | localisation | the language is changed during the start | the same line in the other language |
| S10 | boundary | a double click on «Играть» | the start goes on, «Отмена» works a second later |
| S11 | failure | no process for more than ten seconds, then the game comes | the sheet goes by itself, the launcher closes with the window |
| S12 | boundary | the window of the game is minimised | the launcher closes |
| S13 | failure | the loader says that the game was updated | its words stand on the sheet and in the log |
| P | localisation | all lines of `Cyrodiil.txt` at 100, 150 and 300 percent | one or two rows |
| H1 to H5, F5, G1, G2 | neighbours | `komp060_window.py`: a start that hangs or has failed before, every button of the launcher | as before this change |
| R | smoke, real | the real game through the built launcher | the launcher waits, closes with the window of the game, the world loads |

Commands: `KOMP_LAUNCHER_TREE=<tree> python -B -X utf8 testcases/tools/komp060_start.py <folder> [cases] [dpi]`, `komp060_plate.py <sources> <folder>`.
