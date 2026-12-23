# Shield Spell Durability Bug Fix

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md) · **Page for him:** [verdicts](../../researches/oblivion/nexus_verdicts_ru.html)
> **Status:** **Decided:** taken by him as it is. The advice was: take it as it is

[OWNER] 23 December 2026 21:36 Minsk · «Хочу взять моды: 5886, 4978, 2195, 4433, 5891, 5759, 4994, 998, 5577 5532, 5672, 5732, 5689, 5728, 5720, 5262, 5505, 5213, 5229, 4676, 2369, 3786, 5767 5763, 5873, 2954, 234, 4957, 5349, 5880, 5884» · 21:37 «Как и другие - их изучить, дать вердикт, стоит брать, не стоит, сами напишем, или так берем».

[OWNER] 23 December 2026 23:15 Minsk, to the seat main045 · «Отметки на карте - пока не делаем» · «Подсказки в алхимии - пишет аналогичный мод сами. Можно придумать, как выделять пункты, чтобы более нативно стилистически к UI ванильной игры было, а не просто зеленым.» · «Старые свитки - наверное, пока можно отложить. Или поробовать MVP  через imagegen + upscayl» · «все остальное по плану модов нравится».

**Source:** [Nexus 5759](https://www.nexusmods.com/oblivionremastered/mods/5759), ArcaneUniversityDropout, version 2, library of 18 KB with its source.

**Read on 23 December 2026 by the seat mods31, session e287fda0, never started in our game.** Page, files and changes read whole through the browser with his account, comments: 4 of 4, no bugs.

**What a player gets.** The Shield effect no longer wears armour out faster.

- **Conflicts.** One call in the game. No library of Full names it. Shades Repair Armorer Tweaks changes the size of all wear, both work together.
- **Adaptation and text.** No text. Needs OBSE64, so Full only.
- **Quality.** The source was read. It looks for one place by its bytes and stands aside when they differ: in our game file they stand once, at 65A5F37. No timer.

**Open.** The log has to end with «OK - armor wear now ignores Shield».

🔴 **It did not work in candidate c3 of 0.4.5,** its log of 24 December 2026, 00:19: «NOT PATCHED: armor rating call not found». The place stands in the game file, so no look at the files could show it. In the open game the loader MSPR has redirected two calls just before it, the armour rating at 65A5EE9 and the actor value at 65A5E7F, read by `testcases/tools/komp_exe_live.py`. The library only looks at these two to be sure of its place, it changes a third call, 65A5F41, which nobody else touches.

**Repaired in the branch 0.4.5,** `CHANGES` in `tools/pack050/nexus_mods.py`: twelve bytes, the two jumps to the refusal are out, its other checks stay. Test `test_the_shield_library_stands_beside_mspr`. Not in the game yet.
