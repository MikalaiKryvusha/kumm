# Foliage Motion Fix - Reduced Shimmer

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md)
> **Status:** the add-on itself stays out, never started. 🎯 Our own repair is being made for Full 0.5.0, see the next section.
> **Outbound:** [our shrub comparison](../../testcases/reports/2026-12-21_komp_foliage166.md) · [plan of KrinikOblivionGraphics](../../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · [the sister add-on for the clouds](../../../OblivionRemastered/researches/153_cloud_coverage_fix.md)

[OWNER] 23 December 2026 20:50 Minsk · «моды, которые хочется взять в сборку» · «проверить на конфликтность, нужна ли адаптация, нужна ли ликализация, оптимально ли сделаны».

## Our own repair in KrinikOblivionTweaks

[OWNER] 23 December 2026 21:12 Minsk · «Да, делаем свой мод на устранения мерцания листы, идет в KrinikOblivionTweaks».

Way A of point 2 below, branch `feature/foliage-motion` of OblivionRemastered, step `tools/pack050/foliage.py`, archive `KrinikOblivionTweaks_FoliageMotion_P`, Full only. For the list of mods: the fault was found by viktor2097, on Nexus kernel0010, [source](https://github.com/viktor2097/OblivionFoliageMotionFix).

- **The fault sits in 728 shaders, not in 62.** The level Effects in the settings chooses the form of every material (`r.MaterialQualityLevel` 0, 0, 1, 3), and every form has two shaders, with and without the light of the sky. The add-on knows one of them for 62 forms out of 364. On another level of Effects it repairs less or nothing, ours repairs all.
- **The game takes shaders from `~mods`,** seen on 23 December, 21:33 to 21:35, run p1: a probe archive with red and green exchanged turned yellow bushes bright green and spruces brown at the lake Rumare. Nobody here had tried that before.
- **Only instructions change places.** Twelve lines in each shader, the same values, the same size. The validator of Microsoft in the Windows SDK takes all 728 and signs them as our code does.
- **209 MB,** because the game keeps shaders in packed groups and a group is replaced whole. Smaller would mean another list of all shaders of the game, dangerous after an update of Steam. A changed group gets a new id with an update, then ours is not asked for. Settled with the coordinator on 23 December, 21:32.
- **Seen in the game on 23 December,** a wood west of Skingrad, 4K with DLSS: leaves flicker 27 to 39 % less, grass and stones, which it does not touch, not less. [Run](../../testcases/reports/2026-12-23_komp_foliage_wind.md), films on the page `OblivionRemastered/releases/0.5.0/comparison/foliage_wind/index.html`.
- Open: the cost of a frame, with the game in front · the word of Nikolai about the films · it may go into 0.4.5.

**Source:** [Nexus 5889](https://www.nexusmods.com/oblivionremastered/mods/5889), kernel0010, version 1, one file of 97 KB, 17 December 2026 · [source code](https://github.com/viktor2097/OblivionFoliageMotionFix), viktor2097, commit fb14163, the shader code written with AI by the author's own words. 82 downloads on 23 December.

**What a player gets.** Leaves and bushes that move in the wind smear and shimmer less with DLSS, FSR, TSR and TAA. The movement itself stays as it is.

**Decided.** [OWNER] 23 December 2026 Minsk · 21:12 «Да, делаем свой мод на устранения мерцания листы, идет в KrinikOblivionTweaks» · 21:13 «ReShade нам не нужен». Way A below, Full only, branch `feature/foliage-motion`, the author of the repair is named in the mod list.

**Recommendation before it.** [AI] Not in this form. Take the repair, leave the add-on: it needs ReShade, which Nikolai took out of the pack on 13 December. Two ways without ReShade, below. [/AI]

## What is wrong in the game

The game works out where a leaf was one frame ago and hands that to DLSS and the others. Read in the game's own shaders of 1.512.105.0: the place in the wind texture is computed for this frame as `x + 1 − phase − time + offset` and for the previous frame as `x + 1 + offset − phase − time`. On paper this is one number. In single precision the last digits differ, so a leaf gets a small false movement every frame.

- The repair puts the previous frame into the order of this frame, 12 changed lines in each shader ([wind.py](https://github.com/viktor2097/OblivionFoliageMotionFix/blob/fb14163/developer/wind.py)).
- The false part does not grow with the clock of the game, refuted on 23 December: the same flicker at 760 s and at 3700 s of the world. A calculation here had said it would.
- All these operations carry the mark `fast`, so a driver may reorder them itself. The size of the effect can differ between cards.

## 1. Conflicts

Checked with [foliage5889.py](../../testcases/tools/komp-shaders/foliage5889.py) against Full 0.4.4, `cand5`, both languages.

| What | Result |
|---|---|
| Files of the mod | One, `FoliageMotionFix.addon64` in `Binaries/Win64`. No path of the pack is the same |
| Materials it repairs | 62 pixel shaders, 144 materials of trees and bushes. None of the 64 archives of Full replaces one of them, none brings shaders of its own. 62 of the 64 do replace some package of the game, so the search is able to find one |
| Records, Lua, keys | The mod has no plugin and no script. ReShade itself opens on Home |
| `r.Velocity.EnableVertexDeformation` | Must not be 0. Nothing in Full names it, 1095 packages, all Lua, INI, JSON and DLL read. The game leaves it at 2, automatic, and `r.VelocityOutputPass=0` in its `DefaultEngine.ini` makes that «on». So the wrong movement is at work in our pack today |
| Our foliage work | No overlap. KrinikOblivionGraphics sets how far and how dense plants are drawn, the mod changes how their movement is reported. Greener Grass and Enhanced Tree Bark are in the pack and do not touch these materials |
| 🔴 LTSharpe Performance Fix | A real loss. `GpuMenuShot` switches itself off when ReShade stands in as `dxgi.dll`, written in `OblivionPerfFix.ini` of 2.0.2 and in the text of its DLL. Every opening of the inventory, the map or the magic page then waits again for the picture behind the menu, about 45 ms at 4K by the author's number |
| Branches of 0.5.0 | None does the same. `feature/ssr-fix` listens to the same Direct3D 12 calls that ReShade wraps, the two were never tried together |

ReShade was excluded by Nikolai: «Исключаем ReShade, нативная графика», [plan 104](../../../OblivionRemastered/plans/104_after_review.md), review of 13 December 2026.

## 2. Adaptation

- **The game version fits.** All 62 shaders of its table lie in our 1.512.105.0, byte for byte, 127 353 shaders read. Every shader is compared by SHA-256 before it is replaced, a changed game keeps its own.
- **As it is,** the mod needs ReShade with full add-on support, a new program in the pack and in the launcher.
- **Without ReShade, way A.** The same 12 lines corrected in the shader archive of the game and shipped as one more archive in `~mods`: 62 pieces, 19 MB, and the list of the library, 6 MB. No DLL, no work while the game runs, nothing for a menu, and it would suit both editions. This way was taken, without the list of the library.
- **Without ReShade, way B.** LTSharpe takes it into OblivionPerfFix, as he did with the cloud repair of the same author in 2.0.2. He wrote under this mod on 19 December: «This has been bothering me a lot in tree-heavy areas next to Skingrad». The pack takes his newest version in every release anyway. Nothing about foliage motion stands in his repository on 23 December.

## 3. Localisation

One checkbox and four status lines, English only, inside the window of ReShade. Nothing in the menus of the game. A search for «foliage» and «motion» on Nexus on 23 December finds no translation. Without ReShade there is no text at all.

## 4. Quality

- Good: it works once, when the game builds a shader. No timer, no search through the scene, no reading of files while playing. Before and after the repair the bytes are checked by SHA-256. The archive holds the add-on and three text files.
- Its price: a second copy of every foliage pipeline is built at the start, and every change of a pipeline goes through a short look into a table, both only because of the checkbox that switches the fix.
- The real price is ReShade, which stands between the game and Direct3D 12 on every call, and the lost `GpuMenuShot`. Neither was measured here.
- The table inside the shipped add-on is the same as in the public source, byte for byte.

## Comments

All 3 comments on the one page read on 23 December 2026, 20:58, Bugs 0, no change list on the page. The page text is kept in the private pack, `_library/_nexus_notes/5889.md`.

- Madrok9 sees no difference in the screenshots. The author: hard to catch in a still, the 4K video shows it, «This mod does the most if you don't use Ultra+».
- LTSharpe26: «Another impressive mod!»

## Not checked

- Nobody of us has seen the effect. The author's video was not watched. For the game: two films of the same trees in wind, near Skingrad, DLSS as Nikolai plays, at the start and after an hour, with and without the repair.
- The cost of ReShade on our machine.
- The repair was not applied to the shaders here. A run that used the author's own checker was stopped by the permission check, rightly, downloaded code is not to be run. What the repair changes was read in its source.
