# Bug 278 — the buttons of the launcher flicker when its window comes to the front

> ✅ **DONE, launcher 0.5.4.** The section at the end says how it was verified, the status lines below are history.

> 🔴 **Open, state of 24 December 2026, 22:20.** Public since launcher 0.5.4, passes on the stand. Left is a word from Nikolai, who had seen it.

**Status:** the repair is public in launcher 0.5.4 since 23 December 18:41, he has not named it yet · 🔧 repaired in 7cd2968, 23 December 17:47, passes on [the stand](../testcases/reports/2026-12-23_launcher054_snow.md), waits for his eye: the window threw its finished picture away on every trip to the taskbar and drew it anew, and every button paints itself later. Now the picture is kept and the window is cloaked until all its parts are painted. The public 0.5.3 has the same code, whether it flickers was not filmed · **Severity:** S3 in weight, his own finding, so before the publication of 0.5.4
**Version/build:** launcher 0.5.4, a457b63, not published. Whether the public 0.5.3 does it too is the first thing to look at · **When:** 23 December 2026 17:39 Minsk
**Fixing:** helper5, with [bug 277](277_DONE_komp_launcher_snow_wakes_late.md), before 0.5.4 is published

[OWNER] 23 December 2026 17:39 Minsk · «баг второй 0 некоторые кнопки мерцают при делании лаунчера то неактивным то активным»

## Symptom
The launcher is made inactive and active again. «Играть», «Настройки сборки», «О сборке», «Руководство» and «Отзыв» flicker. Expected: the whole window is there in one frame.

## Repro
Click the launcher in the taskbar again and again while a light window lies behind it. Record at 60 frames a second.

## Forensics
`.work/launcher_bugs/rec1.mp4`, 5.87 s, picture `flick.webp`, second frame of ten: the wallpaper of the window is painted, in the rectangles of the buttons stands what lies BEHIND the window, the browser. One frame later the buttons are there. So the buttons are not wrong, they are painted a frame late, and until then their places are holes.

## Hypotheses, to be proven before a change
1. The window clips its children out of its own painting (WS_CLIPCHILDREN, `KrinikOblivionSnow.cs` speaks of it). Each button is a window of its own and paints itself with its own message, after the wallpaper. If the style came with the snow, 0.5.3 shows the wallpaper in these places and not holes.
2. The surface of the window is empty after the taskbar, so every restore shows the order of painting.

## Fix plan
- [ ] Record 0.5.3 and 0.5.4 the same way, 60 frames a second, count frames with holes.
- [ ] On the way back nothing is shown before everything is painted: hide the window from the desktop with DWMWA_CLOAK before the restore, `RedrawWindow` with RDW_UPDATENOW and RDW_ALLCHILDREN, one `DwmFlush`, then uncover. Or paint the pictures of the children with the wallpaper on the first WM_PAINT after an activation.
- [ ] Case on the stand: twenty times to the taskbar and back, no frame in which a pixel of the window behind stands in the rectangle of a button. The build before has to fail.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 18:57 +03:00)

- What was done: The finished picture of the window is kept and the window is cloaked until all its parts are painted.
- Where: launcher 0.5.4.
- How verified: by KRINIK in launcher 0.6.0, [his answer of 2 January 2027, 18:53](../PROJECT_HISTORY.md#answers-076), and on the stand [report](../testcases/reports/2026-12-23_launcher054_snow.md)
