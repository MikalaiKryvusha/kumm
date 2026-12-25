# Clutter Glare Fix

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md) · **Page for him:** [verdicts](../../researches/oblivion/nexus_verdicts_ru.html)
> **Status:** **Decided:** taken by him as it is. The advice was: take it as it is

[OWNER] 23 December 2026 21:36 Minsk · «Хочу взять моды: 5886, 4978, 2195, 4433, 5891, 5759, 4994, 998, 5577 5532, 5672, 5732, 5689, 5728, 5720, 5262, 5505, 5213, 5229, 4676, 2369, 3786, 5767 5763, 5873, 2954, 234, 4957, 5349, 5880, 5884» · 21:37 «Как и другие - их изучить, дать вердикт, стоит брать, не стоит, сами напишем, или так берем».

[OWNER] 23 December 2026 23:15 Minsk, to the seat main045 · «Отметки на карте - пока не делаем» · «Подсказки в алхимии - пишет аналогичный мод сами. Можно придумать, как выделять пункты, чтобы более нативно стилистически к UI ванильной игры было, а не просто зеленым.» · «Старые свитки - наверное, пока можно отложить. Или поробовать MVP  через imagegen + upscayl» · «все остальное по плану модов нравится».

**Source:** [Nexus 5577](https://www.nexusmods.com/oblivionremastered/mods/5577), electionis, version 1.1, file of 3 August 2026.

**Read on 23 December 2026 by the seat mods31, session e287fda0, never started in our game.** Page, files and changes read whole through the browser with his account, comments: 18 of 18, one bug.

**What a player gets.** Pewter and silver plates, wine bottles, crystal balls, hourglasses and alembics no longer shine white in dark rooms.

- **Conflicts.** Six materials of the game, no archive of Full has them, compared by chunk id.
- **Adaptation and text.** No text. Works on every version of the game.
- **Quality.** Read number by number against the game: four materials get a lower tint, metal or roughness. The glass of the alchemy apparatus is moved to the material of windows (`M_Window_Layered`), much more than a number.

🔴 **Seen in our game on 26 December 2026 02:37 Minsk, trial pack t10:** the bug of the page is true, alembic and retort are gone, the hourglass is nearly so. The glass of the apparatus has no metal and a density of 0 0 0 here, the hourglass 0.1, the ball 0.08. [OWNER] 26 December 2026 02:44 Minsk · «ClutterGlareFix можно отказаться, если он тебе мешает». [AI] Our `0000_KrinikOblivionTweaks_Glass_P` takes these three materials, the mod keeps dishes, silver and bottles. When it is in the way there too it leaves. [/AI] [Idea 41](41_glass_like_on_the_pictures.md)

**Open, as it stood before.** 🔴 The one bug on the page, 4 November 2026, unanswered: the glass of the alembic is not seen at all. Look at an alembic first. If it is gone, our archive leaves `MIC_apparatusnovice_glass` out.
