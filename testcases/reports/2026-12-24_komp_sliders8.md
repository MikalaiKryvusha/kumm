# Test run report — eight further sliders of graphics, step 2, and twelve icons from their models

> **Created:** 2026-12-24 · by the seat game046i, session 634a66e4 · **Parent:** [cases](../TC_komp_sliders8.md) · [plan 166](../../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), last chapter

## Work

Step 2 of the eight sliders: does the running game take the number, does one see it. Beside it the question of Nikolai of 17:09, whether missing icons can be taken with the engine of the game, [bug 293](../../bugs/293_DONE_komp_oblivionui_armour_icons.md), and [bug 300](../../bugs/300_DONE_komp_attack_cancelling.md).

## Contour

Full RU 0.4.5, recipe 10c362959677, with the icons of `.work/icons293/new` in ~mods, Steam 1.512.105.0, hidden desktop, 3840x2160 at 66.7 % scale. Quality levels of the stand: shadows, effects, distance 2, textures 3.

## Runs

| # | When | Command | What came |
|---|---|---|---|
| 1 | 2026-12-24 17:22 to 17:25 +03:00 | `bash .work/sliders8/first.sh s1` | turn taken, installed, the game open |
| 2 | 17:26 to 17:46 | `komp_icon_shot.py step` and `list` | twelve icons |
| 3 | 17:28 | `komp_trials.py step kumm-mods045 <run s1> cancel` | 6 of 6, bug 300 |
| 4 | 17:31 to 18:16 | `komp_sliders8.py step kumm-mods045 s1 <row>`, fifteen rows, four places | the table below |

## Checks

Hygiene: the models `komp_first272`, `komp_level257`, `komp_numeric258`, `komp_sow166` with their broken copies, `test_fog_distance.py` 4 of 4.
Functional run: the console variables were set in the running game and stills of both ends were read at full size. The rows on the page of graphics have NOT been in the game, step 5 is open.

| Slider | Number | Ends | Start | Seen | Frame |
|---|---|---|---|---|---|
| Distance of the fog | `KrinikOblivionGraphics.FogDistance`, our script | 0.25 to 3 | 1 | 🟢 at noon at once, `fog_noon_sheet`. At dawn and in rain a multiple alone shows nothing, with 200 m added for each number above 1 the far shore comes out, `fog_dawn_sheet`, `fog_rain_sheet` | not measured |
| Motion blur | `r.MotionBlur.Scale` | 0 to 1 | 1 | 🟢 in a turn of the camera, `blur_quality_sheet`, `blur_levels`, when the blur is on: the player's own switch «Размытие в движении» on the general page writes `r.MotionBlurQuality` 0 or 2, it was off in this run. Corrected at 19:50, this line said the game holds the quality at 0 and the module has to switch it. The slider is the strength below that switch and starts at 1, pack 4e83511 | not measured |
| Shadows of lamps | `r.Shadow.Virtual.SMRT.RayCountLocal` | 0 to 16 | 4 | 🟢 from near: hard edges at 0, soft at 4, 16 hardly differs from 4, `lamp_rays_crop`. The second number of the pair is not needed | not measured |
| Clouds | `r.VolumetricCloud.ViewRaySampleMaxCount` | 16 to 768 | 768 | 🟢 grain all over the sky at 16. 128 cannot be told from 768 by eye, 1024 adds nothing, `two.webp` | not measured |
| Distance of shrubs | `foliage.CullDistanceScale` | 0.1 to 2 | 1 | 🔴 nothing, by the lake and in a wood, and nothing after all 3497 groups were drawn anew at 0.1, `cull.webp`. 1632 groups do carry a distance. Epic: a Nanite mesh is not culled by it [hypothesis for the reason] | - |
| Particles | `r.EmitterSpawnRateScale`, `fx.Niagara.QualityLevel` | 0.125 to 1, 0 to 4 | 0.5, 2 | 🔴 nothing at an open fire, `particles_sheet`, `niagara_crop`. A fire spell and rain are not tried | - |
| Textures at an angle | `r.MaxAnisotropy`, `r.VT.MaxAnisotropy` | 0 to 16, 1 to 16 | 8, 8 | 🟡 nothing while the game runs, cobbles from half a metre, `angle_ground`. Whether a restart brings it is open | - |
| Detail of the fog | `r.VolumetricFog.GridPixelSize` | 16 to 4 | 16 | 🟡 not seen in the city by night in fog and at dawn, `fog_pixels_crop`. The lake at dawn and light in a dungeon are not tried | - |

**Icons.** Cuirass, boots, gauntlets and greaves of the palace guard, its old cuirass, armour and helmet of the Mythic Dawn, Rythe's apron, the black robe, the emperor's robe, hoe and rake, `.work/icons293/own`. Nikolai to the cuirass, 17:29: «красиво получилось».

## Found

- 🔴 No price of a frame can be read on the hidden desktop: `MsGPUBusy` is 0, equal settings differ by up to 4.9 ms, 12.17 and 17.03 ms for the same 16. The ms in the logs of this run say nothing.
- A run of another stand given to `komp_trials.py` as a path laid its output into the root of KUMM, repaired.
- The stand waited 25 s after a journey, the remote takes nothing for 45 s, repaired.
- A clear sky paints metal blue in an icon, clouds are set by the tool now.

## Traces

`.work/sliders8/runs/s1`, stills, sheets and crops · `.work/sliders8/runs/s1/icons` · `.work/icons293/own` · `.work/sliders8/runs/s1_cancel.out`.

## Verdict

partial — four of eight work and are written, two show nothing, two want another place or a restart. Step 5, the price and the page itself are open.
