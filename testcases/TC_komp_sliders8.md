# Cases · eight further sliders of graphics, pack 0.4.6

> **Created:** 2026-12-24 17:15 +03:00 Minsk · by the seat game046i
> **Parent:** [plan 166](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), last chapter · [plan 181](../../OblivionRemastered/plans/181_DONE_komp046.md)
> **Basis:** [OWNER] 24 December 2026 13:30 Minsk · «все 8 добавляем», verbatim in plan 166 · his words of 21 December 20:37 about heavy sliders, there too
> **Status:** 🔧 step 2 has run on 24 December 2026, [report](reports/2026-12-24_komp_sliders8.md), four of eight work. The page with their rows has not been in the game
> **Outbound:** `testcases/tools/komp_sliders8.py` (step 2), `komp_menu166.py` (step 5), `komp_first272.lua`, `komp_level257.lua`, `komp_numeric258.lua`, `tools/pack050/test_fog_distance.py` of the pack

**Dimensions:** the number (eight) · its value (own, both ends, between) · how it comes (mouse, arrow, typed, level of the group, saved from the last game, reset, taken back) · who the player is (new, from 0.4.2 to 0.4.5, from a pack before the sliders) · place of the slider (page, menu «Графика») · language · size of the screen.

## Step 2, one number by itself, `komp_sliders8.py step`

For every row: own, low, high, own, low, high from one camera while the clock stands. The two stills of `own` differ by the wind alone, that is the measure.

| Case | Expected | Status |
|---|---|---|
| S1 taken | the engine answers with the number at once, without a load | pass, all |
| S2 seen | low and high differ by more than the two stills of `own`, and the eye sees what the name of the row promises | pass: fog distance, blur, lamps, clouds · fail: shrubs, particles · open: textures after a restart, detail of the fog in another place |
| S3 cost | the frame of the video card at both ends, written into the description when it is heavy | open, waits for the owner: the game has to stand on his screen, the coordinator main045j asks him for the time, 24 December 2026 18:17. For the four sliders that work |
| S4 back | the number of the game stands again at the end | pass, all |

A number that fails S2 goes to Nikolai with its stills, he decides about it again.

## Step 5, the eight on the page and in the menu

| Case | Situation and action | Expected | Status |
|---|---|---|---|
| smoke N1 | the page of graphics is opened | eight rows more, each below its group, name, number and words in the language of the pack, nothing is cut | open |
| smoke N2 | the menu «Графика», every new slider to both ends | the world changes as in step 2, the number in the row and in the engine are equal | open |
| N3 | an arrow, a pull, a typed number, R | as with the eleven. With the game's own blur switched on, the strength at 0, 0.3, 0.6 and 1 in one turn grows each time, and the module never writes r.MotionBlurQuality | open |
| N4 | «Применить изменения», leave, a new start | the eight numbers stand in the rows, in the engine and in the fog | open |
| N5 | a change, then out without «Применить изменения» | the number from before, in the fog too | open |
| N6 | a level of the group after an own number | the slider takes the number of the level. The distance of the fog and the blur have no group and stay | open |
| N7 | a player with the mark 1 of 0.4.5 and shadows on Ultra comes to 0.4.6 | the new sliders of the shadows take the numbers of Ultra, his eleven old ones stay | model: pass, `komp_first272.lua` · game: open |
| N8 | the fog outdoors, in a house, in rain, over the hours | the distance is multiplied outdoors. A house keeps its fog. In rain and at dawn it begins at the feet up to 1, above 1 the script adds 200 m for each whole number | model: pass, 13 walks · game: open |
| N9 | 1280x720, 1920x1080, 2560x1440, 3840x2160 | every word is read | open |
| N10 | English | the same, no Russian word | open |

| N11 | the row of the game «Размытие в движении» on and off, our «Сила размытия» at 0, 0.3 and 1, the levels of the last group, «Применить изменения», a restart | neither moves the other, the blur is that of the switch and as strong as the slider says | pass, 24 December 2026, build 30 |

**Run on 24 December 2026 18:56 to 19:26,** [report](reports/2026-12-24_komp_further166.md): N1 to N6 and N11 pass in Russian. Open in the game: N7, N8, N9, N10.

## Step 6, the four of pack 0.4.7: does the new lever change the picture

Basis: [plan 166](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), point 6 of the last chapter, [plan 182](../../OblivionRemastered/plans/182_komp047.md) · written on 24 December 2026 22:02 +03:00 by the seat game046l, before the first run. The levers and who reads them: [the engine notebook](../../OblivionRemastered/researches/132_instances.md).

Every case: one camera, the clock stands, value A, value B, A again, B again. Two stills of the same value give the wind and the grain. The lever is seen when A and B differ by more than that AND the eye finds in a piece of the picture in full size what the name of the row promises. Two places for each, so that a lever that works in one spot alone is found out.

| Case | Lever, values | Place 1 | Place 2 | Expected | Status |
|---|---|---|---|---|---|
| F1 shrubs | `SetCullDistances` of the groups, x 1, 0.4, 2 | the slope of the pictures of shrub density, noon | the wood by the lake | at 0.4 the far slope is bare of ferns and shrubs, at 2 it carries more than today | open |
| F2 the cost of F1 | the function of the module, `plants.lua`: `set`, `enter`, `arrive`, model `komp_plants182.lua` passes. In the game it waits for its wiring, plan 166, last chapter, then `komp_plants182.py <run>` behind `komp_hidden.py --join`. 250 calls a frame for the hand, 20 on a journey | the same | after a journey, new groups | the pass by parts holds no frame longer than 5 ms, new groups get their distance too | open |
| F3 textures | `r.ViewTextureMipBias.Offset` 1, -0.3, -1, -1.6, with `r.ViewTextureMipBias.Min` -3. By DLSS, the picture of the owner, first. -0.3 is the picture of today | cobbles of the Talos plaza | a stone wall and a road outdoors | the far half of the ground is soft at 1 and sharp at -1.5 | open |
| F4 textures by the kind of scaling | the ends of F3. 🔑 FSR3 writes -1 and -2.585 there itself when it is switched on and puts the old numbers back when it is switched off, read in the code: after every change of the kind give the number again, two frames later | the same | with DLSS, FSR, XeSS, TSR and without scaling | the lever is said to work only while the picture is scaled in time. Where it does nothing the row has to say so or be grey | open |
| F5 shimmer | -1.5 in a slow turn, film | cobbles | leaves | no sparkling he would see as a fault, else the end moves nearer | open |
| F6 detail of the fog | `r.VolumetricFog.GridPixelSize` 16 and 4 | the chapel of Chorrol at noon, light through its windows, `coc ChorrolChapelOfStendarr`, four stills around the hero. Its first lines name the lights that shine into the fog | a lamp in haze, only when the chapel shows nothing | the edge of the beam loses its steps and its flicker | open |
| F7 the depth of the grid | `GridSizeZ` 64, 128 at 4 pixels | the same | the same | seen beside F6 or left out | open |
| F8 particles | `fx.Niagara.QualityLevel` 0, 2, 4. Read from the files by graphics047, no `niagara.lua` is needed: rain, spells, waterfalls and dust have 0.25, 0.75 and 2 times the particles, torches and camp fires 1, 1 and 2 | rain at noon, the lake, best seen | a waterfall or a fire spell. Then a torch, 2 against 4 | rain at 4 falls more than twice as dense as at 2, at 0 it is thin. A torch is alike at 0 and 2 and fuller at 4 | open |
| F9 back | the first value again | all | all | the picture and the number of before | open |

**Without the game, 24 December 2026 22:50, seat graphics047b:** the wiring of the shrubs, the numbers of the textures with FSR3 on and off, F9 and the particles by their level pass in `komp_hands182.lua`, `komp_first272.lua` and `komp_level257.lua`, all models by `komp_graphics_models.sh`. The names of the rows are `KrinikOblivionGraphics.ShrubDistance` and `KrinikOblivionGraphics.TextureSharpness`, 1.6 of the slider is about the -1 of the table above.

**One command for F1, F3, F6, F7 and F8,** in the open hidden game, Full: `bash .work/graphics047/look.sh <run>`, by graphics047, not run yet. F2 waits for the function of the module, F4 and F5 for the answer of F3.

A lever that fails goes to Nikolai with its stills, no row is written for it. The price of a frame is NOT measured here: a hidden desktop says nothing about the video card, `komp_hidden.py`.

**Left out on purpose:** the old names that did nothing in run s1 · 1280 to 2560 wide screens, they belong to step 5, when the rows stand on the page.

**Neighbours, house rule 39:** the eleven older sliders, their numbers after the update · the switch of the water in his own build, its row stands further below · the frame limit · the storm of a gate in the fog script.

**Left out on purpose:** the Cine level of the engine as a whole, no row of the game leads there. The effects alone get it in F8, level 4.
