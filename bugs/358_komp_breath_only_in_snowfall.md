# Bug 358 · Breath in the cold is seen in a snowfall and in Bruma alone, and not wherever snow lies

**Status:** 🟡 in the build d72, seen on snow and on grass, [the run](../testcases/reports/2027-01-02_coord81.md#snow) · **Severity:** S2, a wish of KRINIK that came out half · **Found:** 2 January 2027, 17:59 Minsk, by KRINIK on the page of 0.6.0
**Build:** KrinikOblivionBreath build 5, pack 0.6.0, Full, both languages · **Fixing:** 0.7.0, near the top of the bugs, coordinator 79 or his successor
**Parent:** [the card of the wish](../ideas/oblivion/nexus-5868.md) · [bug 336](336_DONE_komp_breath_black_squares.md)

[OWNER] 2 January 2027 17:59 Minsk · «Нужно было сделать не только в снегопад и в Бруме, а везде в игре, где есть снег.» · «Нужно было прям сделать, чтобы пар был во всех местах мира, где есть снег»

## Symptom

The hero stands on snow in the Jerall Mountains under a clear sky. Nobody breathes steam. In Bruma and while snow falls they do.

## Cause, read in the code

github/mods/KrinikOblivionBreath/Scripts/main.lua:241 lets a puff out only for `s.snow`, the snow that falls, or in the worlds L_BrumaWorld and L_PalePassWorld. Snow that lies on the ground is asked nowhere.

## Goal and acceptance

Achieve: wherever snow lies under the open sky the hero, people and horses near him breathe steam, at any weather. Avoid: steam indoors, on green ground and in the worlds of Oblivion.

- Situation. The hero stands on lying snow by Wither's Lodge west of Bruma, clear weather, noon.
- Action. He waits ten seconds.
- Result. Steam is seen before the hero and before a horse beside him. The same walk down to green grass ends it within a few seconds.
- Check. The log of the module counts breath above 0 on snow and 0 on grass, a still of each, the cost of the handler as before.

## As little work as possible

[OWNER] 2 January 2027 18:37 Minsk · «Для снега пара из-зо рта можно проверять сильно реже, например, каждый десятый шаг, или ещё как-то. В общем, главная идея - как можно слабее грузить дополнительной работой игру. Чем экономнее получится алгоритм, тем лучше.»

[AI] What follows, cheapest first, house rules 7 and 41:

1. No question at all where snow cannot lie: indoors, in the worlds of Oblivion, in every town but Bruma, and while snow falls, when the answer is known already.
2. Elsewhere one look at the ground about every ten seconds, and none while the hero stands still. The steps are not counted, a hook at every step would itself be the work we want to spare.
3. The answer is kept between two looks. Two equal answers in a row change it, so a stone in the snow does not switch the breath off and on.
4. Accepted with a number: the clock of the module, looks in a minute and microseconds for one, on snow and on grass. [/AI]

## Fix plan

- [ ] How does the game itself know snow? [AI] First guess, not read yet: the steps of the hero already sound of snow, so the surface under a foot is known to the game at every step, without a look of our own in a frame. Second way: the snow regions of Oblivion.esm, the mod 5868 keeps such a table. [/AI] Read it in the game map and the engine notebook before a line of code, house rule 56.
- [x] Names found in the files, 2 January 2027, 18:32: the game sends a ray for the ground at every step and has PM_Landscape_Snow, PM_Snow and the effect BPCI_Footstep_Snow, [the map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md). [AI] So the first way holds on paper. Two roads: hear the birth of that effect at a step, which costs nothing of our own, or read the physical material of the ground once at the pulse of the module. A hero who stands still makes no step, so the last answer has to be kept until the next one. [/AI]
- [x] The second road is closed, seen in the game on 2 January 2027, 19:12 to 19:17: the physical material of the land does not follow the snow, [the map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), «The surface under a foot».
- [x] The way taken: a small map of the snow inside the mod, 120 x 120 squares of 63.5 m, 3600 letters, made by tools/pack070/snow_map.py out of the weights of LL_Mask_SnowNoWeight in the land of L_Tamriel. A look is one sum, 0.33 microseconds against 35 to 50 of a ray, every ten seconds, in Cyrodiil alone and never in a snowfall. The layer exists for 395 of 892 pieces of land, the height alone would be wrong in 14 of 100 places.
- [x] Code, build 7, 17 offline cases of help81, `tools/pack070/test_breath.lua`. Cloud Ruler Temple: hero and horse, night and day, clear. Waterfront: none.
- [ ] Still to see: the lodge of Wither, a guard, a rider, the walk from snow to grass, Applewatch.
- [ ] The sentence of README, guide and notes of 0.7.0.
