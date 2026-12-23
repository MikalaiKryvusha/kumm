# Map Icon Completion Markers

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md) · **Page for him:** [verdicts](../../researches/oblivion/nexus_verdicts_ru.html)
> **Status:** **Decided:** not made for now. The advice was: write our own

[OWNER] 23 December 2026 21:36 Minsk · «Хочу взять моды: 5886, 4978, 2195, 4433, 5891, 5759, 4994, 998, 5577 5532, 5672, 5732, 5689, 5728, 5720, 5262, 5505, 5213, 5229, 4676, 2369, 3786, 5767 5763, 5873, 2954, 234, 4957, 5349, 5880, 5884» · 21:37 «Как и другие - их изучить, дать вердикт, стоит брать, не стоит, сами напишем, или так берем».

[OWNER] 23 December 2026 23:15 Minsk, to the seat main045 · «Отметки на карте - пока не делаем» · «Подсказки в алхимии - пишет аналогичный мод сами. Можно придумать, как выделять пункты, чтобы более нативно стилистически к UI ванильной игры было, а не просто зеленым.» · «Старые свитки - наверное, пока можно отложить. Или поробовать MVP  через imagegen + upscayl» · «все остальное по плану модов нравится».

**Source:** [Nexus 3786](https://www.nexusmods.com/oblivionremastered/mods/3786), rebeccathedragonborn, version 1.0.7 with Lua, file 15305, and the icons, file 16609.

**Read on 23 December 2026 by the seat mods31, session e287fda0, never started in our game.** Page, files and changes read whole through the browser with his account, comments: 213 read, bugs 10 of 11.

**What a player gets.** A place on the map gets a tick as cleared, by Shift and the mouse over it.

- **Conflicts.** The picture of all map icons, also in 4676. By the comments it crashes with M To Close Map and Auto Local Map, both are in Full.
- **Adaptation and text.** No text.
- **Quality.** 🔴 A timer every 200 ms for the whole game with up to three searches through all objects, off the game thread, against house rule 7. The marks lie in a file per name of the hero. Comments: ticks are lost, crashes on fast travel.

**Open.** Our own on the event of the opened map, beside 5886. The materials of the grey icons are in the game already (MIC_UI_MapIcon_…Off).
