# The glass of the game looks as on our pictures

**Created:** 2026-12-26 00:32 +03:00 · **Parent:** [KOMP mod intake](README.md) · **Status:** 🔧 the first trial shows the glass, the numbers of the material are to be found
**Outbound:** [the pictures and their glass](../../plans/komp050_icons.md) · [notes on product photography](../../researches/oblivion/KOMP_PRODUCT_PHOTOGRAPHY_ru.md) · [game map](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), «Glass of the small things»

[OWNER] 26 December 2026 00:29 Minsk · «то, как у тебя получилось стекло алхимических приборов, хрустального шара, часов - так нужно чтобы их модели выглядели и в игре»

**Goal vector.** Achieve: the player sees the bulb of an alembic, of a retort, of an hourglass and a crystal ball in the world and in his hands as on the pictures: a dark edge along the outline, white gleams, a clear middle. Maintain: the metal parts, the fill of the hourglass and the frame time stay as they are. Avoid: glass that glows at night or turns into a mirror under his water by rays.

## Accepted when

1. Situation. A mages guild at noon and at 22:00, his graphics settings. Action. The hero stands two steps from the apparatus. Result. The outline of the bulb is darker than what lies behind it, a gleam is seen, the thing behind is seen through the middle. Check. Stills in pairs without and with the change, the same place, his eye decides.
2. Situation. The same place, the game in front. Action. 30 s still, A-B-A. Result. The median frame is no worse. Check. PresentMon, rule 7.
3. The change is data of the game in the archive of our own, no Lua and no work per frame.

## What is known, read on 26 December 2026 from OblivionRemastered-Windows.utoc, 1.512.105.0

- Three materials carry all of it: `MIC_apparatusnovice_glass` on the bulbs of alembic and retort, `MIC_hourglass01_glass`, `MIC_crystalball_ball01`, all in `/Game/Art/Environment/clutter/magesguild/`.
- All three are children of `/Game/Materials/Template/BaseMaterial/MIC_T_BaseMaterial_Translucent_UseRefraction`. What they set: `Opacity ` with a blank at the end, `Metallic`, `MetalicMax`, `RoughnessMin`, `Refraction_Index`, `RefractionDepthBias`, `Emissive Adjustment`, the pictures `BaseColor Map` and `NNRM Map`, the switch `UseRefraction`.
- On our pictures the dark edge and the gleams are laid on afterwards, `glass3.py`, way В. The game shows none of it: a shot of the bulb as it is was nearly empty, that is why he asked for more glass on 25 December 22:01.
- **The root of today cannot do it.** `/Game/Materials/M_BaseMaterial` is the root of all three. Its table of names, 338, has no setting with fresnel, silhouette or rim for see-through things. So `Opacity `, roughness and refraction alone can make the bulb denser and glossier, a dark edge only as far as refraction gives one. Read on 26 December 2026 00:59, `.work/glass188/params.py`.
- **Other roots of the game can.** `M_GarridanFrozenIce`: `Silhouette_Color`, `Silhouette_FresnelExponent`, `Silhouette_FresnelContrast`, the switches `Use Silhouette Mask for Opacity` and `UseRefraction`, `Min Opacity`, `Max Opacity`, `Global opacity`, `Roughness`, `Specular`, 16 KB, the smallest and nearest. `M_Prop_Crystal` and `M_Prop_PotionLiquid` (`GlassDepth_*`, `Silhouette_*`, `Glass_Specular`) have silhouettes too, larger and busier.
- [AI] Switches are compiled into the shaders of each cooked instance. So the change hangs on an instance of the game that has the right switches already: its children may change numbers and colours, not switches. First question of the trial: which instances of `M_GarridanFrozenIce` exist, and how one of them looks on the bulb of the alembic. [/AI]

## Ways, in the order they are tried

- [x] **0 is done, 26 December 2026 01:27, and it works:** `/Game/Art/Environment/Architecture/statue/MIC_GarridanFrozenIce` on the bulbs of alembic, hourglass and ball gives form, edge and gleams, today's glass is nearly invisible beside it, [report](../../testcases/reports/2026-12-26_komp050_icons_and_glass.md). Open: a navy patch in a part of the bulb, in daylight and in the milk room alike. [AI] Suspects, none proven: the picture of the ice (`Opacity Mask`, `BC_ColorTint`), `Use Depth in Opacity`, refraction that looks at the black below the stage. [/AI] Next: the same material on a thing in a room of a mages guild, then a dynamic child with `Min Opacity`, `Max Opacity`, `Depth_Bias`, `Refraction_Index` and the tint one by one.
- [ ] 0c. **The cause of the navy patch is read.** **The ice is drawn as water.** `MIC_GarridanFrozenIce` and its root have the shading model `MSM_SingleLayerWater`, read on 26 December 2026 02:20 with `.work/glass188/mics.py`. Water swallows light on the way to what lies behind it: `Absorption`, `Absorbtion Darken` and `Bump Offset Absorption` are 4.0 2.646 1.292, the red goes first, so whatever is far behind the bulb turns navy. All three are plain numbers, a child of the instance may set them to nothing. The suspects above are out. What follows from water and has to be looked at: the bulb writes depth, a bulb behind a bulb is not seen through it, and it mirrors by the way of the water, by rays with his settings and by SSR without them. Trial in a room, no file: `.work/glass188/room.py`, variants clear, smooth and edge, the last with a dark `Base Color` for the rim
- [ ] 0a. The way into the pack, when the numbers are found: three copies of that instance under the names of the three glasses, `under_her_name()` of `oblivion_ui.py` does the same for pictures, with the numbers changed. No new shader, no Lua.
- [x] 0b. The quickest look, no code: `parts` of a row for `komp_items_shoot.py` takes a material for each slot, so an instance of the ice, of the crystal and of the potion on `SM_apparatusalembicnovice_glass`, one shot each beside today's glass.
- [ ] 1. In the running game, by the remote, no file: a dynamic child of each material, `Opacity `, `RoughnessMin`, `Metallic` and the refraction turned one by one, a sheet of stills. All settings of the root are listed, any with fresnel, rim or edge in its name is tried. Refraction alone may give the dark edge, as real glass does.
- [ ] 2. When settings are enough: the three materials changed in our own archive, the same tool chain as the pictures, a row of its own in the composer.
- [ ] 3. When they are not: another translucent root of the game with a rim is looked for in `/Game/Materials`, water, ice, ghosts.
- [ ] 4. His eye on a pair of stills, then the frame time, then the neighbours: bottles, lamps, display cases and windows have materials of their own and may follow by the same way.

**Which release:** when way 2 is enough it can ride with 0.5.0, a new root material would be work for the version behind it. He is told what the trial has shown.
