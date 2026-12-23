# Snow in the window of the launcher

**Created:** 2026-12-23 17:05 +03:00 · **Parent:** [KOMP mod intake](README.md) · **Status:** public in launcher 0.5.4 since 23 December 2026 18:41. Open: the four states of the weather, no answer yet
**Outbound:** launcher sources `KrinikOblivionLauncher/KrinikOblivionWidgets.cs`, branch `release/launcher-0.5.3` · [house rules 41 and 49](../../HOUSE_RULES.md)

[OWNER] 23 December 2026 17:05 Minsk · «Можем сделать внутри лаунчера чтобы падал снег?» · 17:06 «Автоматически с 20-го декабря по 20-е января чтобы в окне лаунчера шел снег»

**Goal vector.** The window of the launcher feels like winter. Achieve: flakes fall over the background picture. Maintain: text and buttons are read and pressed as before.

[AI] Proposed to him at 17:05: sparse soft snow, it stands still while the window is minimized or hidden. For launcher 0.5.4 right after pack 0.4.3, not for 0.5.3, whose file is tested and waits for publication. First a living window with two densities for his eye. [/AI]

What is known about the window: `MetalWindow` paints the background picture itself and keeps it as a cache, the panels and buttons are controls with a transparent back colour that paint the parent's background under themselves. So a flake that moves behind a panel repaints that panel too.

**State on 23 December 17:47:** built, [run](../../testcases/reports/2026-12-23_launcher054_snow.md). Up to 340 flakes, on this picture 90 pale ones looked like dust. [OWNER] 17:33 Minsk · «снег нравится. а какие там периоды и диапазоны густоты и ветра?» · 17:36 «давай больше снега на максимальных снегопадах, и больше скорость ветра на максимальных бурях». Ordinary snow 60 to 170 flakes in waves of about half a minute, a storm up to 332 flakes and a common wind of up to 138 px/s instead of 48.

Acceptance, the first five pass on the stand, his eye is open:
- [ ] It snows by itself from 20 December to 20 January, both days included, by the local date of the computer. Cases: 19 December no, 20 and 31 December yes, 1 and 20 January yes, 21 January no. On the other days the window is the one of 0.5.3.
- [ ] The picture behind a flake is copied from the cache, only the rectangles of the flakes are repainted, never the whole window ([efficient code](../../researches/efficient-code/EFFICIENT_CODE.md)).
- [ ] One step of the snow costs less than 4 ms at 3840×2160 and 300 %, no step runs while the window is minimized. Meter: the `Perf` marks of the launcher.
- [ ] No flake lies over text or a button. A press and a hover stay inside 16 ms with the snow on.
- [ ] Windows without animations («Show animations in Windows» off) show a still picture.
- [ ] He has picked the density on a living window.

**After the first living window.** [OWNER] 23 December 2026 Minsk · 17:33 «снег нравится. а какие там периоды и диапазоны густоты и ветра?» · 17:36 «давай больше снега на максимальных снегопадах, и больше скорость ветра на максимальных бурях». The quiet snow between the peaks stays as it was.

17:36 «сколько разных состояний погоды есть для снега и шансы их выпадения?» Answered: none in a457b63, density and wind are two independent noises. Counted over 400 windows of ten minutes: density 43 to 93 %, thin (under 60 %) a quarter of the time, thick (from 76 %) a quarter, calm (under 5 points a second) 29 %, strong wind (from 15) 26 %, thick and strong together 6 %. [AI] Proposed four states with smooth changes, 1 to 3 minutes each: quiet snow 45 %, ordinary 35 %, thick 15 %, storm 5 %. No answer yet. [/AI]

## How others draw it

[OWNER] 23 December 2026 17:06 Minsk · «Чтобы случайно ветер снежинки колыхал, чтобы случайно вариатировались и потоки ветра, и интенсивность снега» · «Погугли, как такое делают? Чтобы не навязчиво, но красиво»

Web search of 23 December 2026, 17:07, result summaries read, not the pages in full.

| What makes it beautiful | Source |
|---|---|
| Three depths, back, middle, front: a small flake is slow, dim and soft, a large one faster and clearer. That alone gives depth | [React Cinematic Snow](https://gh.r-mj.com/lo-cafe/react-cinematic-snow), [Kirupa, falling snow](https://www.kirupa.com/html5/the_falling_snow_effect.htm) |
| The wind is smooth noise by place and time, centred around zero, so neighbours drift together and the direction turns by itself | [Observable notebook](https://observablehq.com/d/0a9bb05d8db73730), [Bekk, snow with Perlin noise](https://bekk-christmas.vercel.app/post/2020/16/let-it-snow-with-perlin-noise-in-p5.js) |
| What makes it quiet | Source |
| Few flakes, and the number is found on the living window. No source gives a number for opacity | [OpenReplay](https://blog.openreplay.com/add-snowfall-effect-website/) |
| No reaction to the mouse, it stops while nobody sees the window | the same |
| Somebody who has switched animations off sees a still picture | [web.dev](https://web.dev/articles/prefers-reduced-motion) |
| What makes it cheap | Source |
| A flake is drawn once into a small bitmap and copied from there, GDI+ is slow with lines | [CodeProject 20726](https://www.codeproject.com/Articles/20726/list_articles.asp) |
| The step counts real time, not frames, or the speed follows the load of the computer | [CodeProject, WPF snowfall](https://www.codeproject.com/Tips/854117/Snowfall-in-WPF-Application) |

[AI] The recipe for our window: three depths of soft round sprites, not drawn stars. One slow noise for the density, one for the wind of the whole window, one with a place in it for the gusts, a small sway of its own for each flake. The picture stays the main thing: the start values are 40 to 90 flakes, opacity 25 to 70 %, a fall of 8 to 20 s through the window, all three to be judged by his eye. [/AI]
