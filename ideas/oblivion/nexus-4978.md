# Container and Inventory Menu Fix

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md) · **Page for him:** [verdicts](../../researches/oblivion/nexus_verdicts_ru.html)
> **Status:** **Decided:** taken by him as it is. The advice was: take it as it is

[OWNER] 23 December 2026 21:36 Minsk · «Хочу взять моды: 5886, 4978, 2195, 4433, 5891, 5759, 4994, 998, 5577 5532, 5672, 5732, 5689, 5728, 5720, 5262, 5505, 5213, 5229, 4676, 2369, 3786, 5767 5763, 5873, 2954, 234, 4957, 5349, 5880, 5884» · 21:37 «Как и другие - их изучить, дать вердикт, стоит брать, не стоит, сами напишем, или так берем».

[OWNER] 23 December 2026 23:15 Minsk, to the seat main045 · «Отметки на карте - пока не делаем» · «Подсказки в алхимии - пишет аналогичный мод сами. Можно придумать, как выделять пункты, чтобы более нативно стилистически к UI ванильной игры было, а не просто зеленым.» · «Старые свитки - наверное, пока можно отложить. Или поробовать MVP  через imagegen + upscayl» · «все остальное по плану модов нравится».

**Source:** [Nexus 4978](https://www.nexusmods.com/oblivionremastered/mods/4978), Wolfmark, version 1.0.0, file 19766. The one we had first was the source.

**Read on 23 December 2026 by the seat mods31, session e287fda0, never started in our game.** Page, files and changes read whole through the browser with his account, comments: 19 of 19, no bugs tab.

**What a player gets.** Things no longer vanish from the list of a chest or the inventory when several repaired stacks or filled soul gems lie in it.

- **Conflicts.** Two functions of the game, 663CC80 and 663E080, no library of Full and none of our modules names them.
- **Adaptation and text.** No text. OBSE64 and the address library, both in Full. Full only.
- **Quality.** The source was read. It replaces the counting of rows by a correct one of the old mod EngineBugFixes. It takes the console command TCS for its own switch.

**Open.** Try it with our gems of any charge: three stacks of different charge in one chest. One comment of August 2026 blames it for a dead mouse, others report the same without it.
