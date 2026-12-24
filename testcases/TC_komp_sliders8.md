# Cases · eight further sliders of graphics, pack 0.4.6

> **Created:** 2026-12-24 17:15 +03:00 Minsk · by the seat game046i
> **Parent:** [plan 166](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), last chapter · [plan 181](../../OblivionRemastered/plans/181_komp046.md)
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

**Neighbours, house rule 39:** the eleven older sliders, their numbers after the update · the switch of the water in his own build, its row stands further below · the frame limit · the storm of a gate in the fog script.

**Left out on purpose:** the Cine level of the engine, no row of the game leads there.
