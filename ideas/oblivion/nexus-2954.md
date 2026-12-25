# Alchemy Menu Enhanced

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу» · «пишем сами. чтобы работал с геймпадами. И может более красиво эффект придумаем, чем просто текст зеленым выделять.». [AI] Proposed for 0.4.8. Our own, works with a gamepad, the mark is to be more beautiful than green text. Ways of it go before him first. [/AI] [Issue 17](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/17), closed when a pack holds it.

✅ [OWNER] 25 December 2026 14:16 Minsk, sent by the coordinator · «2. Цветки». The second way of the page `.work/team047/alchemy_marks.html`: a flower of the game on each side of the name of an effect that two different herbs in the bag share. [AI] It moves to 0.4.7. The code is `tools/pack050/alchemy_marks.py` in `.work/ft_mods_own`. [/AI]

✅ [OWNER] 25 December 2026 14:20 Minsk, [interview 064](../../interviews/interview_064_komp_flowers_arrows.md), Q1 = A. The flowers mean «this potion can be brewed now» for every hero, so a master sees them for a single herb as well.

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md) · **Page for him:** [verdicts](../../researches/oblivion/nexus_verdicts_ru.html)
> **Status:** **Decided:** our own after 0.4.5, first ways to mark a line in the style of the game, not plain green. The advice was: write our own

[OWNER] 23 December 2026 21:36 Minsk · «Хочу взять моды: 5886, 4978, 2195, 4433, 5891, 5759, 4994, 998, 5577 5532, 5672, 5732, 5689, 5728, 5720, 5262, 5505, 5213, 5229, 4676, 2369, 3786, 5767 5763, 5873, 2954, 234, 4957, 5349, 5880, 5884» · 21:37 «Как и другие - их изучить, дать вердикт, стоит брать, не стоит, сами напишем, или так берем».

[OWNER] 23 December 2026 23:15 Minsk, to the seat main045 · «Отметки на карте - пока не делаем» · «Подсказки в алхимии - пишет аналогичный мод сами. Можно придумать, как выделять пункты, чтобы более нативно стилистически к UI ванильной игры было, а не просто зеленым.» · «Старые свитки - наверное, пока можно отложить. Или поробовать MVP  через imagegen + upscayl» · «все остальное по плану модов нравится».

**Source:** [Nexus 2954](https://www.nexusmods.com/oblivionremastered/mods/2954), nathdev, version 1.0 of May 2025.

**Read on 23 December 2026 by the seat mods31, session e287fda0, never started in our game.** Page, files and changes read whole through the browser with his account, comments: 32 of 32, no bugs.

**What a player gets.** In the alchemy menu the filters that have a matching ingredient turn green.

- **Conflicts.** Three new blueprints, nothing of the game is replaced.
- **Adaptation and text.** No text.
- **Quality.** Needs a Blueprint Mod Loader of its own (2610), opened by J and a name typed in by hand. With a gamepad it does not work, the author never repaired it. Not opened from the inside.

**How ours works,** 25 December 2026, read in 1.512.105.0, not seen in the game yet. [AI] When the filters open the menu walks the herbs of the bag once and puts each known effect into a list. A second herb with the same effect now marks the entry, and for a master the first effect of a herb does. The mark travels in `bIsUnknow`, a field that is always off in this list. The line `WBP_ModernMenu_FilterEffectEntry` shows its two flowers by it whenever it gets a text, so scrolling is safe. The master begins at 99, `iSkillMasterMin` of Simple Uncapped Skills, and his living Alchemy is asked once per opening, rings counted. Nothing runs per frame. Offline the code of the packed menu runs over 300 bags. Cases M1 to M9 in `.work/team047/QUEUE.md`. [/AI]
