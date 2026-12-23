# Snow in the window of the launcher

**Created:** 2026-12-23 17:05 +03:00 · **Parent:** [KOMP mod intake](README.md) · **Status:** ordered by Nikolai on 23 December 17:06, given to helper5, launcher 0.5.4
**Outbound:** launcher sources `KrinikOblivionLauncher/KrinikOblivionWidgets.cs`, branch `release/launcher-0.5.3` · [house rules 41 and 49](../../HOUSE_RULES.md)

[OWNER] 23 December 2026 17:05 Minsk · «Можем сделать внутри лаунчера чтобы падал снег?» · 17:06 «Автоматически с 20-го декабря по 20-е января чтобы в окне лаунчера шел снег»

**Goal vector.** The window of the launcher feels like winter. Achieve: flakes fall over the background picture. Maintain: text and buttons are read and pressed as before.

[AI] Proposed to him at 17:05: sparse soft snow, it stands still while the window is minimized or hidden. For launcher 0.5.4 right after pack 0.4.3, not for 0.5.3, whose file is tested and waits for publication. First a living window with two densities for his eye. [/AI]

What is known about the window: `MetalWindow` paints the background picture itself and keeps it as a cache, the panels and buttons are controls with a transparent back colour that paint the parent's background under themselves. So a flake that moves behind a panel repaints that panel too.

Acceptance:
- [ ] It snows by itself from 20 December to 20 January, both days included, by the local date of the computer. Cases: 19 December no, 20 and 31 December yes, 1 and 20 January yes, 21 January no. On the other days the window is the one of 0.5.3.
- [ ] The picture behind a flake is copied from the cache, only the rectangles of the flakes are repainted, never the whole window ([efficient code](../../researches/efficient-code/EFFICIENT_CODE.md)).
- [ ] One step of the snow costs less than 4 ms at 3840×2160 and 300 %, no step runs while the window is minimized. Meter: the `Perf` marks of the launcher.
- [ ] No flake lies over text or a button. A press and a hover stay inside 16 ms with the snow on.
- [ ] Windows without animations («Show animations in Windows» off) show a still picture.
- [ ] He has picked the density on a living window.
