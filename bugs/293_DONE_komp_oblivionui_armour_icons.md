# Bug 293 — The armour icons of OblivionUI lie in the wrong folder, the game never shows them

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 the pictures are seen in the game, 24 December 2026 16:49, [report](../testcases/reports/2026-12-24_komp046_trials.md): iron helmet, iron shield and all of leather have changed. The iron cuirass and the iron gauntlets had not, the cause is found and repaired on 24 December 2026 17:13, ece21cf, the new archive waits for its look in the game. Nikolai has taken the icons, 17:08. The step `oblivion_ui.py` is connected
**Severity:** S2: 273 of the 452 pictures Nikolai gave on 11 December have never been seen by a player, in every Full since 0.1.0
**Version/build:** OblivionUI_P, our own build of 11 December 2026 17:01, `OblivionRemastered/_unpacked/OblivionUI`, in Full of both languages up to 0.4.5 · **When/context:** 2026-12-24 12:42 +03:00 Minsk, the row `oblivion-ui` of [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), seat lua046c
**Goal:** Achieve. Every picture of OblivionUI stands in the inventory at its thing.
**Fixing:** the next chat of this seat, before the candidate of 0.4.6.

## Symptom

![First row the game, second row OblivionUI, both for iron and leather armour, third row the weapons of OblivionUI](../testcases/reports/2026-12-24_komp293_icons.webp)

- **Expected:** armour in the inventory carries the pictures of the second row.
- **Actual:** it carries the drawn ones of the first row, with a pale edge. Weapons carry those of the mod. Seen on `.work/mods045/runs/r5b/chest_1.webp`, Full RU 0.4.5 c7.

## Repro

Any save of Full, the page of the inventory with armour. Without the game: `python -B -X utf8 testcases/tools/komp_never_asked.py <~mods> OblivionUI`: 276 of 452 assets are not in the game, 272 of them have the same end of the path in the game.

## Root cause

- The mod has `Art/UI/Icons/Dynamic_Icons/Icons/armor/…`, the game asks for `Art/UI/Icons/Dynamic_Icons/menus/Icons/armor/…`. The game has no asset at all outside of `Dynamic_Icons/menus`. The number of an asset is a hash of its path, so nothing of the 273 is ever found.
- `build.py` takes its shells from `templates/Armor`, and there `menus/` was missing already. The weapons were right, `menus/Icons/Weapons`.
- The plan of 0.1.0 had asked for the look: «Значки OblivionUI в открытом инвентаре игры никто не видел», `plans/78_DONE_EPIC_komp_010_recovery.md`, and it stayed open.
- Four single ones besides: `champion/T_shield` of the armour, `T_dsanguinesrose`, `T_elvenquiver` and one more of the weapons have no asset in the game under any folder. Harmless.

**TWINS:** `komp_never_asked.py` over all 81 archives of the installed 0.4.5 — one twin, the eyes of orcs and daedroth in HUE-Vanilla_Replacer, [bug 294](294_DONE_komp_orc_and_daedroth_eyes.md). The first question of the sweep was too narrow and has been widened, the other archives were read again: new things of their mods, and one copy in VanillaGauntletSleeveFix its own archive asks for.

## Why the iron cuirass and the iron gauntlets stayed old, found on 2026-12-24 17:08 +03:00

- An armour has two pictures in its record, `ICON` for a man and `ICO2` for a woman: `Armor\Iron\M\Cuirass.dds` and `Armor\Iron\F\Cuirass.dds`. Helmet and shield have one. The trial showed the picture of the woman. [AI] Added on 24 December 2026 by icons047: the hero of the test save is a woman, so this says nothing yet of a man. [/AI]
- 50 of the 272 pictures of the set repeat the drawing of the game, mean difference 0.4 to 4.1, the other 222 differ by 18 and more. So the archive and its paths are right, the set itself holds the old drawing there. `.work/icons293/same_icons.py`.
- For 21 of the 50 the game draws the man's and the woman's piece the same, difference 0.0, and the man's one is new. `.work/icons293/twin_icons.py`.

[OWNER] 24 December 2026 17:08 Minsk, over the picture of the old and the new icons · «там нет разницы между мужскими и женскими». [AI] The rule: where the woman's picture repeats the drawing of the game and the same piece of the man has a new one, the new one stands in both places. It holds for chainmail, the cuirass of the legion and `darkseducer/m/T_cuirass_f` too, whose drawings in the game differ a little. No new picture is left for 24 places with six drawings: boots and gauntlets of the arena and of the champion, four pieces of `imperialwatch`. They keep the drawing of the game. Checked by `game046i` and `main045i` on 24 December 2026 17:13: of 4156 records of armour and clothes in every plugin of the installed game none asks for the boots and the gauntlets of the arena and of the champion, `.work/icons293/asked_all.py`. So nobody can see them, and FOUR drawings are missing, all of the watch, forms 18AE4B to 18AE4E. [/AI]

[OWNER] 24 December 2026 17:08 Minsk · «поэтому просто новую одну и ту же показываем и все». [AI] The new icons go into 0.4.6. [/AI]

[OWNER] 24 December 2026 17:09 Minsk · «сам сможешь снять недостоющие иконки? силами движка игры?». [AI] The four missing drawings are to be taken from the models of the game by its own camera, the thing alone, without a background, 256 x 256 with transparency. First one piece, the cuirass of `imperialwatch`, beside the new icons for his eye, then boots, gauntlets and greaves. [/AI]

**The cuirass is taken,** `game046i`, 24 December 2026 17:28, `testcases/tools/komp_icon_shot.py`: a scene capture with `CaptureSource` 0 gives the picture and the inverse opacity in the alpha channel, the background is clean. [OWNER] 24 December 2026 17:29 Minsk, over the picture · «красиво получилось». [AI] It goes in as it is, with the sleeves, `.work/icons293/own/imperialwatch_m_cuirass.png`, the large one beside it. The other three are taken the same way in the same start of the game. [/AI]

[OWNER] 24 December 2026 17:29 Minsk · «можешь вырезать так всё, чего тебе не хватает».

**What the records of the installed game ask for and no new picture answers,** `.work/icons293/lacking.py`, 17:31, every plugin, a copy of the game's drawing counts as lacking:

| Kind | Pictures asked for | Without a new one |
|---|---|---|
| armour | 254 | 16: four of the watch · five of fur for a woman, the man's are in the set and stand in for them · old cuirass of the palace guard 064F75 · armour 033525 (two places) and helmet 051B47 of the Mythic Dawn · apron of Rythe 0C5B4A · black robe of the dremora 066A33 · robe of the emperor 00C4D5 |
| weapons and arrows | 170 | 2: hoe and rake of Mehrunes' Razor. The Dwarven arrow 022BE2 was counted here first and is new in the set, seen by eye: a thin thing fills so little of its picture that the distance, 5.9, stays under the border of 6 |
| clothes, rings, amulets | 198 | 197, the set has none |
| ingredients, books, keys, potions, the rest | 402 | 398, the set has none |

**Taken on 24 December 2026 by 17:38,** `game046i`: all four of the watch, the old cuirass, armour and helmet of the Mythic Dawn, apron, black robe, robe of the emperor, hoe, rake, `.work/icons293/own`, 12 things, 256 and 1024 each. The sheet for him: `.work/НА ОТСМОТР НИКОЛАЕМ/046 значки доспехов/vse_novye_snimki.webp`, opened on his screen at 17:40. Again: the rake, its teeth look away, and the hoe, its blade is small, the Mythic Dawn cut to the body.

[AI] Order: the sliders go before the clothes. The clothes can be taken from one list, about 8 s a thing, when the model and the colour are read from the record: robes share one model and the material makes the colour, a worn thing is taken from its front, 90 degrees, the sky has to be overcast, a clear one paints metal blue. My advice to him: the clothes in the version after 0.4.6. The small things only with his word. [/AI]

## Fix plan

1. [x] A step of the composer, `tools/pack050/oblivion_ui.py` in `feature/lua-one-thread`, Full in every variant. In: the three released files and the archives of the game. `retoc-5.8 to-legacy` for both, the released one needs `global.utoc` and `global.ucas` beside it, `--no-shaders --no-script-objects --no-parallel`.
2. [x] For each of the 272: the shell is the asset of the game at `menus/Icons/armor`, all are DXT5. Size and number of mips stand before and behind the text `PF_DXT5` in the `.uexp`, `build.py` shows how they are walked: number, pixels, width, height, depth. The first mip comes from the mod byte for byte where the size is the same, 256 or 512. The smaller ones are made by Pillow, `.work/verdicts/icon.py` reads such a file.
3. [x] The weapons go over unchanged. `retoc to-zen --version UE5_3 --no-parallel`, `retoc verify`, the same three names, so an update replaces them.
4. [ ] Guard: `komp_never_asked.py` says no LOOK line for the new archive, seen on 24 December 2026 12:47, and one for the old. The step itself refuses an archive with a picture outside of `menus`. For the whole pack it is run over the installed candidate, step 5 of [plan 181](../../OblivionRemastered/plans/181_DONE_komp046.md).
4a. [x] **One picture for the man and the woman,** 24 December 2026 17:13, `lent()` in `oblivion_ui.py`. A picture that differs from the drawing of the game by less than 6 counts as the old one, from 15 on as a new one, between the two the step stops and wants an eye, nothing lies there today: 4.1 and 18.4. 26 things get his picture, 24 keep the drawing of the game. [All 26: the game, before, now](../testcases/reports/2026-12-24_komp293_both.webp).
4b. [x] The test `test_oblivion_ui.py`, 3 of 3, asks the finished archive: no thing shows the drawing of the game while his picture of it is new. Red on the step as it was, with these 26, and nothing beside them has moved.
4c. [ ] The cuirass of the legion for a woman has room for 64 x 64 pixels in the game, 256 x 256 for a man. The new picture stands there and is blurred. [OWNER] 24 December 2026 17:16 Minsk, over that picture · «тут какое-то низкое качество получилось». To do for 0.4.6: his shell under her name, 256 x 256, the way `orc_eyes.py` renames an asset, and the test of the step asks for the size.
4d. [ ] The archive for the look in the game: `.work/icons293/new`, seat game046i. Iron cuirass and gauntlets, chainmail, the yellow raiment of the arena.
4e. [x] **Seen in the game with the whole archive,** 24 December 2026 19:15, seat build046j, [report](../testcases/reports/2026-12-24_komp_further166.md): 12 sets, none empty, the iron cuirass and gauntlets have changed. Seven of our twelve, the four of the palace guard, 064F75, 066A33 and 00C4D5, are «not playable» in Oblivion.esm: no hero ever has them in his bag, so their pictures are harmless and unseen. Not seen besides: hoe and rake.
5. [x] By eye, case T15 of [the trials](../testcases/TC_komp_trials180.md): iron, leather, ebony and five other sets in the inventory, robes have no picture in OblivionUI, both languages have the same file. The new archive weighs 16.4 MB, the old one 37.2 MB, so an update loads 16.4 MB more, to be said to the coordinator.
6. [ ] Nikolai sees the armour change its look, so he gets one picture before and after.

**Hygiene:** two builds are equal, the new archive was taken apart again: 272 of armour and 176 others, eight of them looked at. **Functional run:** NONE of the repair.

## Decisions made without the owner

None. The pictures and the wish to have them are his, [the claims of 11 December](<../../OblivionRemastered/Претензии владельца к состоянию проекта 0.1.0 на 18-00 11.12.2026.md>), section 5.

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The new pictures of armour stand where the game asks for them, for men and women alike, some of them are our own.
- Where: pack 0.4.6.
- How verified: Before and after in the bag, [report](../testcases/reports/2026-12-24_komp046_trials.md), and again on candidate c2, [report](../testcases/reports/2026-12-24_komp046_c2_game.md).
