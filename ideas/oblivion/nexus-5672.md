# Dead Skeleton Fix

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу» · «пишем сами». [AI] Proposed for 0.4.9. Our own. [/AI] [Issue 25](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/25), closed when a pack holds it.

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md) · **Page for him:** [verdicts](../../researches/oblivion/nexus_verdicts_ru.html)
> **Status:** **Decided:** our own, after 0.4.5. The advice was: write our own

[OWNER] 23 December 2026 21:36 Minsk · «Хочу взять моды: 5886, 4978, 2195, 4433, 5891, 5759, 4994, 998, 5577 5532, 5672, 5732, 5689, 5728, 5720, 5262, 5505, 5213, 5229, 4676, 2369, 3786, 5767 5763, 5873, 2954, 234, 4957, 5349, 5880, 5884» · 21:37 «Как и другие - их изучить, дать вердикт, стоит брать, не стоит, сами напишем, или так берем».

[OWNER] 23 December 2026 23:15 Minsk, to the seat main045 · «Отметки на карте - пока не делаем» · «Подсказки в алхимии - пишет аналогичный мод сами. Можно придумать, как выделять пункты, чтобы более нативно стилистически к UI ванильной игры было, а не просто зеленым.» · «Старые свитки - наверное, пока можно отложить. Или поробовать MVP  через imagegen + upscayl» · «все остальное по плану модов нравится».

**Source:** [Nexus 5672](https://www.nexusmods.com/oblivionremastered/mods/5672), electionis, version 1.1.

**Read on 23 December 2026 by the seat mods31, session e287fda0, never started in our game.** Page, files and changes read whole through the browser with his account, comments: 22 of 22, no bugs.

**What a player gets.** Dead skeletons no longer stretch like rubber, first of all on Lake Rumare.

- **Conflicts.** Two forms of the game and one new blueprint, nobody else has them.
- **Adaptation and text.** No text.
- **Quality.** The repair itself is good: the form `DeadSkeleton` (277 in the world) gets a blueprint with other physics. 🔴 The second form, `DeadSkeleton2`, gets a scale of 0.01 instead of 1. It stands 124 times in the world and carries loot, among it a ring (LL0LootRing25). The page does not say so.

**29 December 2026, 12:07 Minsk.** [OWNER] 12:06:08 Minsk · «А мод на нексусе, который это исправляет - не поможет нам понять root cause?» The local 1.1 archive in the private library is available. SHA-256 b77cac2bcbc9b00c68ec210127feaf933e22fbd3e3c8dc1210d67eed63f1b563. Inspection found three assets, DeadSkeleton, DeadSkeleton2 and BP_Skeleton_Dark1. The two forms name the new blueprint. BaseScale is 1 and 0.01 respectively. The blueprint has a PhysicsAssetOverride. No replacement for DT_CorpseDefaultPhysicPose. Do not infer the final in-game scale from the stored field alone. [The offending stock data and our repair](../../bugs/319_komp_rumare_skeleton.md#root-cause--hypotheses) supersede the earlier shared blueprint proposal. Keep normal size and searchability. No Nexus assets used.

## Read on 25 December 2026, 14:00 to 14:07, by mods-own: the cause is not in the files, 0.4.9

[AI] Steam 1.512.105.0, nothing seen in the game. Two guesses are disproved, do not walk them again:

1. **The physics asset whose head and arms hang on nothing,** `ArtOriginal/meshes/Creatures/Skeleton/PA_skeleton`, is named by no package of the game (the import lists in the header of the archive, 433666 packages). The five forms of the dead name `Art/Creatures/Skeleton/PA_Skeleton`.
2. **Links that break.** 33 links of `PA_Skeleton` may break in the profile Paralyzed (hips, knees, ankles, elbows, wrists, shoulders, jaw, head, the first of the spine). Not one of the 60598 triangles of `SK_skeleton` lies over such a link, each of those bones is a rigid piece. So a broken skeleton falls to pieces, it does not stretch.

What can stretch at all is the spine: 9232 triangles lie over two bodies, all between Spine1, Spine2, Chest and Neck. Their links are locked, projected and unbreakable, the same in `PA_Skeleton_Dark`, which differs in six links of legs and shoulders and one double. So neither asset explains the rubber, and the Dark one is no cure by itself.

**Next, in the game:** the cases D1 and D2 of the common run of 0.4.7, `.work/team047/QUEUE.md`: which physics asset the live 000A631A has and how far its spine is pulled apart, at rest 14.7, 13.9, 14.2 and 13.4 cm, the same for 000C49BA at the water of the lake Rumare. Then the repair of the author, the archive of 5672 is not on this disk. [/AI]

27 December, 14:50 Minsk. The coordinator has a read-only probe in KUMM/.work/ft_delspell_probe/spines.lua, instructions beside it in spines.md. It adds reference identity, all three scale axes, socket presence checks and per-bone simulation to the earlier BONES reader in testcases/tools/komp_common047.py. Offline Lua fixtures covered no target, known distances, a missing joint and long output. No live result yet. A missing joint or the wrong reference cannot establish a clean measurement. Do not change loot or scale.

[OWNER] 27 December 2026 19:11 Minsk · «По мертвым скелетам: вы вообще баг воспроизвели в игре, подтверждаете, что он есть и чинить нужно?» **Yes, reproduced at 21:36 Minsk.** The shore of Lake Rumare shows the stretched skeleton 000C49BA before any push. [Bug 319](../../bugs/319_komp_rumare_skeleton.md) records the stills, two readings and two neighbours. Issue 25 remains open.
