# Bug 293 — The armour icons of OblivionUI lie in the wrong folder, the game never shows them

**Status:** 🔧 the pictures are seen in the game, 24 December 2026 16:49, [report](../testcases/reports/2026-12-24_komp046_trials.md): iron helmet, iron shield and all of leather have changed, the iron cuirass and the iron gauntlets have NOT. Open: why these two, and the word of Nikolai about the look, picture `.work/НА ОТСМОТР НИКОЛАЕМ/046 значки доспехов/znachki_bylo_stalo.webp`. The step `oblivion_ui.py` is connected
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
- The plan of 0.1.0 had asked for the look: «Значки OblivionUI в открытом инвентаре игры никто не видел», `plans/78_EPIC_komp_010_recovery.md`, and it stayed open.
- Four single ones besides: `champion/T_shield` of the armour, `T_dsanguinesrose`, `T_elvenquiver` and one more of the weapons have no asset in the game under any folder. Harmless.

**TWINS:** `komp_never_asked.py` over all 81 archives of the installed 0.4.5 — one twin, the eyes of orcs and daedroth in HUE-Vanilla_Replacer, [bug 294](294_komp_orc_and_daedroth_eyes.md). The first question of the sweep was too narrow and has been widened, the other archives were read again: new things of their mods, and one copy in VanillaGauntletSleeveFix its own archive asks for.

## Fix plan

1. [x] A step of the composer, `tools/pack050/oblivion_ui.py` in `feature/lua-one-thread`, Full in every variant. In: the three released files and the archives of the game. `retoc-5.8 to-legacy` for both, the released one needs `global.utoc` and `global.ucas` beside it, `--no-shaders --no-script-objects --no-parallel`.
2. [x] For each of the 272: the shell is the asset of the game at `menus/Icons/armor`, all are DXT5. Size and number of mips stand before and behind the text `PF_DXT5` in the `.uexp`, `build.py` shows how they are walked: number, pixels, width, height, depth. The first mip comes from the mod byte for byte where the size is the same, 256 or 512. The smaller ones are made by Pillow, `.work/verdicts/icon.py` reads such a file.
3. [x] The weapons go over unchanged. `retoc to-zen --version UE5_3 --no-parallel`, `retoc verify`, the same three names, so an update replaces them.
4. [ ] Guard: `komp_never_asked.py` says no LOOK line for the new archive, seen on 24 December 2026 12:47, and one for the old. The step itself refuses an archive with a picture outside of `menus`. For the whole pack it is run over the installed candidate, step 5 of [plan 181](../../OblivionRemastered/plans/181_komp046.md).
5. [ ] By eye, case T15 of [the trials](../testcases/TC_komp_trials180.md): iron, leather, ebony and five other sets in the inventory, robes have no picture in OblivionUI, both languages have the same file. The new archive weighs 16.4 MB, the old one 37.2 MB, so an update loads 16.4 MB more, to be said to the coordinator.
6. [ ] Nikolai sees the armour change its look, so he gets one picture before and after.

**Hygiene:** two builds are equal, the new archive was taken apart again: 272 of armour and 176 others, eight of them looked at. **Functional run:** NONE of the repair.

## Decisions made without the owner

None. The pictures and the wish to have them are his, [the claims of 11 December](<../../OblivionRemastered/Претензии владельца к состоянию проекта 0.1.0 на 18-00 11.12.2026.md>), section 5.
