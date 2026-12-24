# New pictures of clothes, rings and amulets, pack 0.4.7

> **Created:** 2026-12-24 22:12 +03:00 Minsk · seat icons047, session 212e5d56
> **Parent:** [plan 182](../../../OblivionRemastered/plans/182_komp047.md), row «Icons of clothes, rings and amulets» · the armour before it: [bug 293](../../bugs/293_komp_oblivionui_armour_icons.md)
> **Status:** 🔧 the list, the tools and the step of the build are made, the shooting waits for its first game. Nothing is shown to Nikolai yet. Seat icons047b goes on, commands in `.work/team045c/helper_icons047.txt`
> **Outbound:** [the whole list](KOMP_CLOTHES_ICONS_LIST.md), written by `testcases/tools/komp_icon_list.py` · shooting `testcases/tools/komp_icon_shot.py` · the step of the build `tools/pack050/oblivion_ui.py`, branch `feature/clothes-icons`

[OWNER] 24 December 2026 20:21 Minsk · «берем», to the list of plan 182, 197 icons of clothes, rings and amulets among it. His words on the way of the armour hold here too, bug 293: 17:29 «красиво получилось» and «можешь вырезать так всё, чего тебе не хватает».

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
- **225 rings share two pictures,** `t_ring` and `t_ringnovice`, though the game has 23 models for them, 22 under each: gold with a diamond, copper with a topaz. The amulets share five in the same way. A picture for each would need the records changed too. ❓ His question, not begun.

## How a thing finds its model

The part a successor needs, the maps carry the short form of it.

1. The record names two pictures, `ICON` and `ICO2`. Its models of 2006 are not used.
2. The Unreal form `/Game/Forms/items/clothing/<EditorID>` carries number and name of the record near the end of its `.uexp`: number, 0, length, name. A plugin of a mod has no form, `SyncMap/<plugin>.ini` lends it one, a line with `;` before it is switched off.
3. The form is a child of `BP_BDP_<thing>`. That blueprint names `SK_…_m` and `SK_…_f`, or a coat and a dress, trousers and a skirt, and the cloth of it, `CCA_…`. The robes share one model, `SK_StandardRobe_Robe_m`, and `OverrideMaterials` makes the colour: a count and that many numbers of imports in the `.uexp`. A hood names its cloth alone, its model stands in `BP_Generic_BDP_SKH_Hood`.
4. What lies on the ground is another model, `SM_…_gnd`, folded. The black robe of 0.4.6 was taken from it and looks like a waistcoat, so robes are taken worn.
5. The biped flags of a ring name no place. The name of the model says that it is a ring.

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
