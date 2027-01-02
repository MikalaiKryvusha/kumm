# Run report · the hour above the compass, 0.5.0

> **Parent:** [cases](../TC_komp_hud_clock.md) · [bug 181](../../bugs/181_DONE_komp_clock_widget.md)

- **Work.** The clock of KrinikOblivionHUD, build 1, against the cases C1 to C5, N1 and P1. In the same game: `KrinikAmulet.lua` of KrinikOblivionTweaks and StoneUseSound.dll, Nexus 5874.
- **Contour.** Full RU 0.4.4 of Nikolai, Steam 1.512.105.0, 4K, hidden desktop. The archive and the module of `feature/hud-clock`, 3cf3425, laid over his three compass files, which came back byte for byte. Save: the bridge of `water_menu`.
- **Runs.** k1, 23 December 2026 21:26 to 21:32, and k2, 21:39 to 21:45. `python -B -X utf8 testcases/tools/komp_hidden.py .work/compass/clock/k2.txt python -B -X utf8 .work/compass/run_clock.py go k2`.
- **Checks.**
  - Hygiene: `test_hud_clock.py` 6 tests, one breaks the rules and goes red. `test_hud.py` 8, `test_build.py` 15.
  - Functional run: a loaded save, the line on the screen read against `ATMSubsystem:GetTime` at the same moment, two 4K frames by day and night looked at.
  - C1 pass, 12:04 · C2 pass, 00:00, 07:06, 13:30, 23:59 · C3 pass over midnight at ten minutes a second · C4 pass, 00:25 to 00:27 in 13 s · C5 pass in a cave, 00:34 to 01:10 · N1 pass, the line touches nothing.
  - P1: k1, 5007 frames in a minute, 9263 µs in all, 1.8 µs a frame, the worst 187 µs. A new minute costs 11 to 14 µs. The first search after a start took 1.0 ms once.
  - Not run: C6 another save, C7 waiting and sleeping by the window, N2 menus and Delete, N3 beside Resource HUD, N4, K1.
- **Found.**
  - The stand looked for the line by a wrong path in k1 and called it missing while the module had it. Corrected, k2 reads it through the tree of the widget.
  - After `coc` the remote wants 45 s without a command. k1 asked earlier, was blocked and could not even quit, the game was closed by its number, 64 saves verified.
  - The amulet cases A1 and A2 prove nothing: the hero stood in first person and his shirt hides the amulet. Needed: third person and a shirt that shows it.
- **Traces.** `.work/compass/clock/k1.txt`, `k2.txt`, `runs/k1`, `runs/k2`, the page `OblivionRemastered/releases/0.5.0/comparison/clock/index.html`.
- **Verdict.** pass for the clock in the cases named. partial for the set, the rest stands above. The amulet: blocked by the stand.
