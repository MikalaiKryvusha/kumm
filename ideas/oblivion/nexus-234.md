# NPC Socialization Tweaks

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «не хочу». [AI] Not taken, this word is the newest one. [/AI]

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md) · **Page for him:** [verdicts](../../researches/oblivion/nexus_verdicts_ru.html)
> **Status:** **Decided:** our own, after 0.4.5. The advice was: write our own

[OWNER] 23 December 2026 21:36 Minsk · «Хочу взять моды: 5886, 4978, 2195, 4433, 5891, 5759, 4994, 998, 5577 5532, 5672, 5732, 5689, 5728, 5720, 5262, 5505, 5213, 5229, 4676, 2369, 3786, 5767 5763, 5873, 2954, 234, 4957, 5349, 5880, 5884» · 21:37 «Как и другие - их изучить, дать вердикт, стоит брать, не стоит, сами напишем, или так берем».

[OWNER] 23 December 2026 23:15 Minsk, to the seat main045 · «Отметки на карте - пока не делаем» · «Подсказки в алхимии - пишет аналогичный мод сами. Можно придумать, как выделять пункты, чтобы более нативно стилистически к UI ванильной игры было, а не просто зеленым.» · «Старые свитки - наверное, пока можно отложить. Или поробовать MVP  через imagegen + upscayl» · «все остальное по плану модов нравится».

**Source:** [Nexus 234](https://www.nexusmods.com/oblivionremastered/mods/234), Michiko, version 1.00, as an ini for a loader we do not have and as a plugin, file 343.

**Read on 23 December 2026 by the seat mods31, session e287fda0, never started in our game.** Page, files and changes read whole through the browser with his account, comments: 53 of 53, no bugs.

**What a player gets.** Passers-by greet the hero only when he stands close, and talk more with each other.

- **Conflicts.** Eight game settings, no plugin of Full changes them. Actor limit and corpse fix sets another one.
- **Adaptation and text.** No text. The Game Settings Loader is not in Full.
- **Quality.** Two of its numbers do harm: a greeting may repeat every 2 seconds, a player counted twenty in a row from one man in his way, and talks begin from 140 metres, so subtitles come from people nobody sees.

**Open.** Our own: only the distance of the greeting, `fAIMinGreetingDistance`, the rest as in the game.

**Read on 24 December 2026 23:04 by the seat alchemy047b, not seen in the game.** The number of today is 150 units of the game, 2.1 m, it stands in the executable, 1.512.105.0, and none of the 81 plugins in force changes it. `fAIGreetingTimer` is 20, `fAISocialRadiusToTriggerConversation` 1800 by Oblivion.esm. So people already greet from two metres, and the change can only be from there down. Two things are missing before a number is chosen: the number of the author, file 343, not loaded, and who reads the setting, whether the Unreal side has a distance of its own. Then he hears it: the case is a walk past one man at 1, 1.5, 2 and 3 m.
