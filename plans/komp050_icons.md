# KrinikOblivionIcons for Full 0.5.0

Created 25 December 2026 Minsk. Parent [release 186](../../OblivionRemastered/plans/186_EPIC_komp050_release.md). [Earlier work](../researches/oblivion/KOMP_CLOTHES_ICONS.md), [comparison](../reports/komp050_icons_ru.html), [cases](../testcases/TC_komp050_inventory.md).

Achieve original inventory pictures made from the models of all item families in Full, with no OblivionUI archive or art dependency. Preserve approved art, item data, language choice, Fixed and frame time. The pack carries cooked textures. No capture code, polling or game thread callbacks in the product.

[OWNER] 17:20 Minsk · «ООчень нравятся твои варианты иконок. Снимаем для всех предметов. Выкидываем мод OblivionUI» · «Делаем наш мод KrinikOblivionIcons»

[OWNER] 17:22 Minsk · «и старайся делать красиво, включай дизайнерское и художественное чувство прекрасного» · «щиты я не понял, зачем ты наклонял правда»

## Plan and gates

[Trial result](../testcases/reports/2026-12-25_komp050_icons.md). The screen sample is Full RU. English asset parity was checked by digest. Foreground frame time remains part of release acceptance.

[OWNER] 18:05 Minsk · «остальное что показал - суппер получается!» · 18:09 Minsk «предметы, которые сомневаешься как красиво - показывай мне в браузере вариантами с радиокнопками выбора и полем комментария». Use the owner review page with independent choices and comments for uncertain items. [Interview 066](../interviews/interview_066_komp_icons.md) recorded at 18:12. Coin A (yaw 9, pitch -19, turn +8, lens 25), flawless ruby A (yaw 50, pitch 53) and shield D «лицом к игроку, шип вниз» (front view, yaw 90, pitch 0, turn 86 degrees to align the spike). The art sources and item_icons.json in .work/ft_047/tools/pack050 are updated.

[OWNER] 18:01 Minsk · «тоже нужно рядом размещать» and «и обувь рядом нужно размещать». The paired pass reprocessed 94 current inputs including all 35 shoe pictures. Two inherited Imperial Watch pictures without a requesting record retain their existing framing. 18:05 «остальное что показал - суппер получается!» after the [20 examples](../reports/komp050_selection_ru.html). 18:06 «монетку сможешь чуть-чуть повернуть против часовой, и верх откинуть назад?» Keep the dragon facing the camera. Use a negative camera elevation to put its upper edge farther away and turn the finished view slightly counterclockwise.

[OWNER] 17:56 «Это бы как-то рядом поместить» on the cuffs. 17:57 «вот такие фигурки нужно лицом, да» on the spectral doll, «такие вещи под углом красиво смотрятся, да» on the spiked helmet. 17:58 «такие комплекты лучше крупно делать, как платья». 18:00 «вот так вот красиво» on the dog at yaw 288. 18:01 «тоже нужно рядом размещать» on the two pairs of gauntlets and «и обувь рядом нужно размещать». 18:04 «Золотая монета - символом поворачивай, и чуть-чуть под углом». The coin now uses the dragon side at yaw 9 and pitch 6. Keep the two hands or shoes level and close together. Prefer the face of a figure and a three-quarter view where it shows the surface better. Use the upper part of full outfits.

[OWNER] 17:49 Minsk · «вот это бы повернуть к камере» with the gold coin. 17:50 «это тоже» with the dog statue of Clavicus Vile. 17:50 «это вверх ногами нужно» with the shovel, pickaxe and pitchfork. 17:51 «это наверное нужно тоже лицом повернуть» with the elven bust. Inspect faces, markings and the working ends of all tools. The painting in the same frame should show the canvas.

[OWNER] 17:43 Minsk · «тут вообще по свету А лучше» with the Dark Seducer bow, «так как видно как свет отражает материал». 17:44 «Лук Мерунеса тоже А по свету хорошо». Use the original exposure, view and reflections for these two. A quarter turn in the frame keeps the highlights on the same facets.

[OWNER] 17:42 Minsk · «с луками неоднозначно. Например Лук Акатоша, Стеклянный лук Лучше Б Лук безумия - лучше В» · «где лучше игра света и фактура получается». Lock the Akatosh and Glass bows to the frontal view with original lights, Madness to the frontal view with the new lighting. Compare the remaining bows individually, preferring visible texture, changes of light across the surface and a clear string. Decisions refer to the [actual pictures](../reports/komp050_angles_ru.html).

[OWNER] 17:32 Minsk · «луки может есть смысл в плоскость камеры помещать?» · 17:34 «холодное оружие суппер, но давай попробуем поменять наклон, чтобы верх был больше, а не низ» · 17:35 «видишь как часто делают?» with the reference of bows running from lower left to upper right · 17:36 «и свет понимаешь, как нужно поместить, чтобы предмет наиболее удачно получился освещен?» · 17:37 «покажешь мне варинаты на примере нескольких вещей» · «в браузере откроешь, пожалуйста».

[OWNER] 17:40 Minsk · «для холодного А лучше всего». [25 comparisons in the browser](../reports/komp050_angles_ru.html). Keep the first view for melee weapons, yaw 55, pitch 60, default 20 degree lens and original lights. The two other views are controls for perspective and lighting. Keep bow selection independent. The frontal views have yaw 225 and pitch 90, with the arc at the top left.

- [x] Prove the method on 12 of the current icons. See the comparison. The camera faced both shields. The mesh axes leave the ornament off vertical. Check the actual center line of each shield.
- [x] Enumerate final records and item pictures in both Full languages. Read the matching Unreal form and the model it or its blueprint names. Separate weapons from the sheath, worn armour from the ground mesh and alternate materials from duplicate models. List every shared path and missing match. Preserve the existing new ring paths.
- [x] Shoot distinct models with the developer remote. Use the approved framing for robes and dresses. Inspect at small and large sizes. Reject dark, edge-on, washed out or detached pieces. Check retries on an interrupted capture. Never accept a missing mask.
- [x] Build KrinikOblivionIcons from the stock texture shells and owned WebP files. Remove the three old archive entries from Full and the old owner entry. Test all variants, pack names, paths, coverage, mip data, clean load and upgrade. Old releases and their backups stay intact.
- [x] Inspect each family in the running inventory with ray reflections enabled. Check adjacent equipment and skill book behavior. Record the remaining exceptions, run the independent review for the batch, and update the texts in both languages.

The offline inventory walks each input once and resolves a blueprint once per path. The unit of capture is a model with its materials and chosen view. Record the number of records, unique icons, captures, failures and elapsed capture time. Nothing in that work runs on a player's frame. Check real frame cost under rule 7 before release.
