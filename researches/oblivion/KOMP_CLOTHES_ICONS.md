# New pictures of clothes, rings and amulets, pack 0.5.0

> **Created:** 2026-12-24 22:12 +03:00 Minsk · seat icons047, session 212e5d56
> **Parent:** [plan 182](../../../OblivionRemastered/plans/182_komp047.md), row «Icons of clothes, rings and amulets» · the armour before it: [bug 293](../../bugs/293_DONE_komp_oblivionui_armour_icons.md)
> **Status:** Trial t4 reached the inventory. See the [run and remaining checks](../../testcases/reports/2026-12-25_komp050_t4.md).
> **Outbound:** [the whole list](KOMP_CLOTHES_ICONS_LIST.md), written by `testcases/tools/komp_icon_list.py` · shooting `testcases/tools/komp_icon_shot.py` · the step of the build `tools/pack050/oblivion_ui.py`, branch `feature/clothes-icons`

[OWNER] 24 December 2026 20:21 Minsk · «берем», to the list of plan 182, 197 icons of clothes, rings and amulets among it. His words on the way of the armour hold here too, bug 293: 17:29 «красиво получилось» and «можешь вырезать так всё, чего тебе не хватает».

## Dresses, 25 December 2026

[OWNER] 16:55 Minsk · «Платья можно тоже крупно, как и робы»

[OWNER] 17:10 Minsk · «Очень нравятся кольца и платья)» after the [t5 pictures](../../reports/komp050_dresses_ru.html). Keep this framing and the ring pictures in Full 0.5.0. This covers inventory art only.

- [x] Apply the approved robe framing (lower 0.62, measured from the top of the opaque model) to the five long dresses MC 03, 05 and UC 02, 03, 05. Inspect the silhouettes and the actual inventory. Keep both sleeves and the neckline. The UC male suits, shirts, apron and separate skirts stay whole. SK_LC_09_Dress shows overalls with trousers, including ChildOveralls, so keep the legs visible.
- [x] Compare the changed archive against t4 and check the same pictures in all Full variants. Fixed keeps its assets. In the test inventory check plain gold, the Gray ring with a gold and diamond model and three distinct new kinds. Case [I1](../../testcases/TC_komp050_inventory.md).

## OblivionUI comparison, 25 December 2026

The [owner's decision and plan](../../plans/komp050_icons.md) supersede the preview scope below. Verified on 25 December in 1.512.105.0. Records such as Gold001 point directly at a mesh. WeapIronLongsword points at BP_Iron_LongSword with both weapon and sheath. Armour points to BP_BDP with separate worn and ground forms. The [UE4SS LoadAsset instructions](https://docs.ue4ss.com/lua-api/global-functions/loadasset.html) require the game thread. Use the existing developer remote only during the shoot. [SceneCapture2D](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/Components/USceneCaptureComponent2D) supplies the chosen model view in the existing stand. Keep all capture work outside the product.

[OWNER] 17:11 Minsk · «Можем в этом стиле и другие вещи поснимать? Которые в OblivionUI есть? Мне интересно сравнить, может ли у нас получиться красивее, чем в OblivionUI»

Compare the current Full assets, including armour under the corrected paths of bug 293, with fresh captures of the same models. Twelve varied inputs cover metal, glass, helmets, shields, cuirasses and weapons. Check the original path, both images at inventory scale and an enlarged view on equal grounds. The comparison is a preview only. Keep the approved inventory assets until Nikolai decides.

## Goal and acceptance

Achieve: a thing of clothing, a ring and an amulet in the bag carries a picture taken from its own model, in one style with the armour of 0.4.6.

- WHEN a record of the load order of Full names a picture of clothes, THE archive OblivionUI_P SHALL hold a new one at that path. Meter: the test of the step over every plugin of both languages. Target: 0 drawings of the game left of 197.
- THE picture SHALL show the model the game hangs on that sex: a dress for her where he wears a coat.
- THE picture SHALL be 256 x 256 with a clear ground, no cut limb, no coloured edge. Meter: the test, then his eye on a sheet «old and new».
- The inventory of the running game shows them, one still a kind, both languages have the same file.

## No ready set exists, asked on 24 December 2026

The public list of Nexus for Oblivion Remastered by `api.nexusmods.com/v2/graphql`, names with icon, jewel, amulet, ring, clothing, clothes, inventory, portrait, thumbnail. A word goes in without stars, `*icon*` answers 0, `icon` 33.

- [Oblivicon, 4077](https://www.nexusmods.com/oblivionremastered/mods/4077) calls itself a project «to try and retexture every single inventory icon». Its files are weapons 1.04 of 14 June 2025 and armour 1.02 of 18 June 2025, nothing of clothes, nothing since.
- All others change the map, the buttons, the desktop or the names of things. Sets for the game of 2006 have other models and want the leave of their authors.

So the pictures are cut from the models of the game, as the twelve of 0.4.6.

## What the files say

Read from Oblivion.esm and every plugin of candidate c2 of 0.4.6 in the load order of Full, 1.512.105.0.

- 197 pictures, 194 of them drawings of the game, 3 ours since 0.4.6: the apron of Rythe, the black robe, the robe of the emperor. 763 things use them.
- For both sexes 87 pictures, for a man alone 55, for a woman alone 55. **Here his and hers do differ,** a coat and a dress, trousers and a skirt, so his word «там нет разницы между мужскими и женскими», said over the armour, is not carried over.
- 88 bodies, 32 legs, 35 pairs of shoes, 14 hoods, 14 amulets, 13 rings, one pair of shackles. 196 shots serve them.
- **No picture is useless.** 13 things carry «not playable», the robes of the dremora among them, 16 more are named by no chest, person, list, place or script. Every one of them shares its picture with a thing the hero can have.
- **225 rings share two pictures,** `t_ring` and `t_ringnovice`, though the game has 23 models for them, 22 under each: gold with a diamond, copper with a topaz. The amulets share five in the same way. A picture for each would need the records changed too. ❓ His question, what it takes stands [below](#a-picture-for-every-kind-of-ring-what-it-would-take).

## How a thing finds its model

The part a successor needs, the maps carry the short form of it.

1. The record names two pictures, `ICON` and `ICO2`. Its models of 2006 are not used.
2. The Unreal form `/Game/Forms/items/clothing/<EditorID>` carries number and name of the record near the end of its `.uexp`: number, 0, length, name. A plugin of a mod has no form, `SyncMap/<plugin>.ini` lends it one, a line with `;` before it is switched off.
3. The form is a child of `BP_BDP_<thing>`. That blueprint names `SK_…_m` and `SK_…_f`, or a coat and a dress, trousers and a skirt, and the cloth of it, `CCA_…`. The robes share one model, `SK_StandardRobe_Robe_m`, and `OverrideMaterials` makes the colour: a count and that many numbers of imports in the `.uexp`. A hood names its cloth alone, its model stands in `BP_Generic_BDP_SKH_Hood`.
4. What lies on the ground is another model, `SM_…_gnd`, folded. The black robe of 0.4.6 was taken from it and looks like a waistcoat, so robes are taken worn.
5. The biped flags of a ring name no place. The name of the model says that it is a ring.

## How a thing has to be turned, seen on the trial of 25 December 2026 15:16

Run `ico2g`, 21 of 21 taken in 188 s, exposure -5: -6 is too dark for robes and trousers, -4 pales the jewels.

- **A ring from the side, yaw 45 and pitch 35.** From the front, yaw 90, the hole is not seen and in the size of the bag it looks like a plate. `.work/icons047/picked.json` holds the choice, the plan of the 196 shots needs the same view for its 13 rings.
- **An amulet in the view «whole».** The closer one cuts the chain and the lower edge.
- Clothes, hoods and shoes: the first view of the plan is right.

**All 197 were taken, 196 go into the pack:** the shackles keep the drawing of the game, their model shows two rings of iron without a chain. The woman's fur waistcoat has the man's picture. Interview 065, Q1: [OWNER] 25 December 2026 15:40 Minsk · «1 А», to the sheets [clothes](../../interviews/assets/065/clothes.webp) and [rings](../../interviews/assets/065/rings.webp). **Robes larger, the hem cut,** Q2: [OWNER] 25 December 2026 15:41 Minsk · «Робы берем, крупнее», in the cut `lower` 0.62 as on the sheet. **A picture for every kind of ring, in 0.5.0 already,** Q3: [OWNER] 25 December 2026 15:41 Minsk · «3 Б, красивые кольца получаются у тебя». So the plugin of the chapter below is built now, rings alone, the amulets of the five metals were not asked. The trial comes first: does the game show a picture it was not shipped with. All of it in [the same interview](../../interviews/interview_065_komp_050_pictures_version.md). Robes are cut out of the same shots. The plan of the shoot is `.work/icons047/shots050.json`: rings 45/35 first and 90/25 beside it, amulets with zoom 1.

## A shield, a blade and a cold camera, 25 December 2026, 21:00

- **The top of a shield.** All shields hang on one socket of the hero, `Shield_Socket`, without a turn of their own. In the block the axis Z of the model points to the ground, -0.96, X leans 0.23 to the sky, that is the forearm, and +Y looks at the enemy. So a picture from +Y needs half a turn, or the model is laid over by `pitch 180` in the place of the part, then the light still falls from above. Read for 37 models in run sh1, `testcases/tools/komp_shields.py`.
- **Two records name another model than the arm wears:** the shield of Leyawiin 000352CF names `SM_Townguard_Le_Shield`, a model with a strange cloth on it, the arm wears `SM_Leyawiin_Shield`. The shield of the True Horn 010097D3 names `SM_ShieldOfTrueHorn`, the arm wears `SM_KnightsOfTheThorn_Shield`. The model of a picture is taken from the arm.
- **The shield of the grummites** lies on its side on the arm, the spike to the elbow. Nikolai wants the spike down.
- **An arrow of bone** names its quiver, `SM_Bone_Quiver`, as the model. The arrow is `SM_Bone_Arrow` beside it.
- **The other side of a blade:** its axis is Y, `pitch 180` in the place of the part lays it over, the same camera and the same lamps then see the curve the other way round.
- 🔴 **The camera has to be warm.** The first colour of a new view shows the coarse geometry of Nanite. `komp_items_shoot.py` takes each view twice since 21:00. Every picture of a stiff model made before has coarse shapes, EXP-0873.

## A picture for every kind of ring, what it would take

✅ **Built on 25 December 2026 15:50,** `tools/pack050/ring_pictures.py` of the pack, row `rings`, branch 0.4.7. The kind is read out of the record, `MODL` names the model, and it agrees with the blueprint the game shows for all 224, one file of the game is called RiingBrassTopaz. So no table of rings is kept. All 21 new pictures use one shell, `T_RingAzaniBlackheart`, 256 pixels, under names of its length, `T_Ringgolddiamond____`. 200 records change, 187 of the 21 kinds and 13 golden rings that showed the ring of the novice. Not seen in the game yet, the question in red below is still open. If the game refuses, the row `rings` leaves build.py and the 197 stay.

Read by icons047b, 24 December 2026 22:49 Minsk, from candidate c3 of 0.4.6 in both languages and from the exe 1.512.105.0. Nothing of it is built, Q3 of the interview decides. Programs: `.work/icons047b/rings.py`, `shells.py`, `mod_icons.py`.

| | Rings | Amulets of the five metals |
|---|---|---|
| things under the shared pictures | 225 | 77 |
| pictures today | 2 | 5 |
| models | 23 | 12 |
| new pictures | 21 | 7 |
| records whose `ICON` changes | 200 | 49 |
| who holds them last | UnlimitedRingsRedux.esp 199, AltarESPMain.esp 1 | AltarESPMain.esp 44, the unofficial patch 4, LittleLocations 1 |

- One of the 225, `TestErikGauntlets` 0C89CA, has no Unreal form and keeps its picture. `t_ring` stays the plain gold ring and `t_ringnovice` the ring of the novice, the 24 records with these two models are not touched.
- **The change of a record is one field,** `ICON`. The game puts the folder of its settings before it, `UserInterfaceIconsTexturesRootPath=/Game/Art/UI/Icons/Dynamic_Icons/menus/` in `DefaultAltar.ini`, section `VAltarUserInterfaceSettings`.
- **The way of the pack: a plugin of our own at the end of the load order,** made by a step of the composer out of the last version of every record, as `staves.py` makes KrinikOblivionStaves.esp. It holds changed records alone and no new form. A repair inside UnlimitedRingsRedux.esp would reach the rings and no amulet, and Redux is to leave with the native four rings, [plan 82](../../plans/82_EPIC_native_four_rings.md). A plugin made anew at every build follows by itself.
- The numbers inside the records, script and enchantment, count the masters of their own plugin and have to be turned to those of ours. Masters: Oblivion.esm, DLCFrostcrag.esp, DLCMehrunesRazor.esp, LittleLocations.esp, UnlimitedRingsRedux.esp.
- All 200 rings have the same last holder in both languages, one plugin serves both. One amulet, LittleLocations 000906, has another holder in the Russian edition, LittleLocationsRU.esp: it stays out, 48 are left.
- **A new asset is a picture of the game under another name,** so its shell has to have a path and a short name of the same two lengths. There are 1093 shells of 256 x 256. For the 21 rings and one amulet `T_ring_gold_diamond` and its like fit, six amulets need a shorter name than `T_amulet_bronze_jeweled`. `under_her_name()` changes the path alone, his and her cuirass have one short name. Here the short name inside of the file has to be changed too, that is not written.

**What it may do to other mods**

1. A mod of the player that stands before our plugin and changes one of these things loses its change. For 199 rings this is so today already, Redux holds the whole record. New are one ring and 48 amulets.
2. A mod that stands behind ours wins, its ring shows the plain picture. Harmless.
3. Whoever takes Redux or LittleLocations out by hand leaves our plugin without a master. What the game does then has not been tried.
4. A mod that redraws `t_ring` and `t_ringnovice` would reach 24 rings and no longer 224. None is known on Nexus.

**Resolved on 25 December.** Full RU loaded all 21 new paths. See the [run report](../../testcases/reports/2026-12-25_komp050_icons.md). The original uncertainty follows. There is no precedent in the pack. All 463 pictures of OblivionUI and the 2 of the gold map stand in for pictures of the game, and no record of armour, clothes, weapons, books, potions or other things names one the game has not. Three archives, torches, grass and leaves in the wind, could not be listed. The code that reads the setting was not found. The trial: one new picture and a plugin with one ring, one look into the bag. If the game refuses, the way left is to take over pictures of the game no record asks for [guess, not counted].

Twelve more pictures of clothes stand for two to five models, mostly two colours of one cut from the Shivering Isles, and `clothes/monk/t_shirt` for five robes. The same plugin could serve them.

## Choices where one picture has several models

[AI] The model the drawing of the game shows: the plain medallion of each metal, the plain gold ring for `t_ring`. Of two colours the first record of the game, …01. All others by the number of things. The table is `CHOSEN` in the program. Whether the eye agrees is asked on the sheet. [/AI]

## Steps

- [x] 1. The list by a program, 24 December 2026.
- [x] 2. A search for a ready set, none.
- [ ] 3. The trial of thirteen things and six rings for the question below, 21 shots, `.work/icons047/probe.json`, asked of game046l for this night. With it the question whether the bag shows his picture or hers, bug 293 left it open.
- [ ] 4. Two sheets «old and new» for Nikolai through `coord047`, `.work/icons047/finish.py <run>`: clothes, with a robe whole and one cut at the hem, and rings. Two bags side by side in the true size of 4K, every pair large beside them.
  - 🔴 **The three questions go to him as an interview in the browser, with pictures.** [OWNER] 24 December 2026 22:45 Minsk, to icons047 · «интервью в браузере с картинками». So the sheets are no end in themselves: one document in `interviews/` with Q1 the pictures for all clothes, Q2 robes whole or larger with the hem cut, Q3 a picture for each kind of ring, every answer with its own picture beside it, shown by the contour, house rule 36.
- [ ] 5. After his yes the other shots, about half an hour of a hidden game, `shots.json`.
- [ ] 6. The pictures into `own_icons` of `feature/clothes-icons`, grown from 0.4.6. ✅ The step and its test are there since 24 December 2026: red on the 194, green with stand-ins for all, `.work/icons047/with_stubs.py`, 657 pictures and 20.4 MB in the archive, 16.0 in 0.4.6. The public half has no change.
- [ ] 7. The look in the inventory, stills into `docs/releases/media/0.4.7` in the same run.

## Risks

- **Medium: the bag may show the woman's picture to every hero.** It was seen once on 24 December for armour, but the hero of that save is a woman, `.work/sliders8/runs/j1/icons_one.webp`. If a man got it too, a coat would carry the picture of a dress. Step 3 answers it before the sheet is shown.
- **Medium: a model without its cloth.** The skirt of a robe may live in the `CCA_` asset alone. The size of the files says no, 2.0 MB against 3.4, the trial shows it.
- **Low: weight.** 194 pictures of 256 are 17 MB before packing in an archive of 16 MB, the player loads it once.

## The size of a picture in the pack, 26 December 2026

Read from the archives of trial pack t9, [report](../../testcases/reports/2026-12-26_komp050_review4.md). The shell of the game decides the size, not our source. Of 1011 pictures 999 have 256 pixels, 11 have 512: the cuirasses of the arena and the champion. One has 32 and is no thing at all, `t_icon_small_book_scroll_read`, a sign of the old interface that only the test book 0C5252 names. `drawn()` of `oblivion_ui.py` makes levels from 256 down, so the 11 large ones were blown up and lost about a third of their fine detail. Repaired on 26 December 2026 00:17: the levels begin at 512, `test_the_largest_level_is_the_picture_itself`, red on the old code.
