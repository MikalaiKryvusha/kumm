# Bug 359 · The whites of the eyes of people are darker than their skin

**Status:** 🟡 the cause is proven, [below](#the-cause), people and orcs are light in the build d72, elves wait for the shade KRINIK chooses, the old for a last look · **Severity:** S2, every talk shows it · **Found:** 2 January 2027, 18:35 Minsk, by KRINIK on the page of 0.6.0
**Build:** Full 0.6.0, the picture waterfront_ru.webp, Agni in the inn «Разбитая бочка» · **Fixing:** 0.7.0 by [his word of 18:48](../PROJECT_HISTORY.md#eyes-into-070), coordinator 81 · **Ticket:** [67](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/67)
**Parent:** [plan 191](../../OblivionRemastered/plans/191_epic190_phase1_bugs.md) · [his words](../PROJECT_HISTORY.md#eyes-of-people)

## Symptom

Agni looks into the camera, the light falls on her face from the left below. The whites of both eyes are dark grey and darker than the skin beside them. A bright point stands in each pupil, so light reaches the eye.

## Goal and acceptance

[OWNER] 2 January 2027 19:17 Minsk · «мы с тобой молодцы) я визуально увидел глаза, а ты в коде))) Вместе сделаем красивых людей в нашей игре, как на фотографиях» · 19:19 «найти в игре красивую комнату, сделаем из неё фотостудию) Поместишь туда NPC и ну[ж]ные источники света будешь ставить, и фоткать их)» · 19:23 «Нужно будет потестить на разных людях, орках, даэдра, мужчинах, женщинах, с разным цветом глаз»

Achieve: the white of an eye is as light beside the skin as on a photograph of a person in the same kind of light. Avoid: eyes that glow in the dark, and a change of the colours of the iris.

- Situation. Six people of different races, daylight, a room with candles and a shade.
- Action. The hero talks to each of them.
- Result. The white of the eye, divided by the skin of the cheek beside it, lies within the range of the photographs.
- Check. A program measures both spots on the frames and on the photographs, the same spots, the same formula.

## Measured, 2 January 2027, 18:39 to 18:43

`python .work/coord80/eyes.py PICTURE x,y,w,h …`, median light of a spot after sRGB is taken back to linear, the white of the eye divided by the cheek below it.

| Picture | White by the cheek |
|---|---|
| Agni, his screenshot of our page, four spots | 0.09 · 0.13 · 0.13 · 0.13 |
| Photo 5 and 10, light skin | 0.49 · 0.83 |
| Photo 1, 3 and 9, brown skin | 1.36 · 0.82 · 2.13 · 2.23 |
| Photo 2, dark skin | 4.43 |
| His photo 1, 2, 3, studio | 0.92 · 1.10 · 1.50 · 1.28 · 1.62 · 0.85 · 1.09 |
| His photo 8 and 12, side light, dark ground | 1.26 · 1.42 · 0.52 · 1.17 · 0.94 |
| His photo 20, low light | 0.43 · 0.22 |
| His photo 21, dark ground | 1.01 · 0.78 |
| 🔴 His photo 7, a man in dim light from above | 0.17 · 0.18 · 0.19 |

✏️ **Corrected at 18:49.** «Four to nine times too dark» stood here. That holds against faces in good light. Photo 7 is taken in light like that of the inn and has 0.17 to 0.19, so beside it Agni is darker by a third to a half and not by nine times. The light of the scene does a part of it. That photo has 378 points in width, its whites are a few points large and may be mixed with the lashes. So the target has to come from photographs in the same light, and Agni has to be looked at by day too.

Photographs: F:/ai_sandbox/KUMM_TEMP/refs/eyes. Ten strips from Wikimedia Commons by portraits.py, their pages and licences were lost when Commons broke off, so they are for the eye alone. 21 of KRINIK, krinik_1 to krinik_21, sent at 18:47 with «Бери в референсы», in LIST.tsv, stock photographs, never into a repository or a release. [OWNER] 2 January 2027 18:40 · «Накачай себе фото людей для референса … Вот туда и качай» · 18:41 «В Гугле ищи, там бесплатно и много» [AI] The next ones come from Google, grown-up people with light skin by a candle and by day, for most of the ten are children. Commons answered 429 after ten. [/AI]

## Found in the names of the files, 18:44, not seen at work yet

- **The game lays a layer of its own over the eye, EyeOcclusion,** one material for a race: /Game/Art/Character/Imperial/MIC_Imperial_EyeOcclusion, Breton/MIC_Breton_EyeOcclusion and more, the heads of MetaHuman have such a shell for the shadow of the lids. It is the first suspect now.
- One picture of the white serves everybody, T_Sclera_D. H.U.E. replaces it, beside T_Iris_A, T_Iris_Orc and T_Iris_Daedroth. Its container lies unpacked from the catalogue in .work/coord80/hue.
- A repair in the numbers of that material costs the processor nothing, his rule of 18:38.

<a id="the-cause"></a>
## The cause, proven in the game, 2 January 2027, 19:06 to 19:25

**The white of the eye is grey as a material.** One number, ScleraBrightness of the eye materials, 0.91 in the parent MI_T_Char_Eye_UseVertexColorMask, lets it give back 12 % of the light of the cheek. Full RU d70, run d70rueyes81a, Agni in the inn, one change at a time, `testcases/tools/komp-scene/trial/eyes.lua`, measured by .work/coord80/eyes.py on the same spots:

| ScleraBrightness | Even light, white by cheek | The light of the inn |
|---|---|---|
| 0.91, the game | 0.12 · 0.13 | 0.22 · 0.20 |
| 2.5 | 0.33 · 0.33 | 0.48 · 0.48 |
| 4 | 0.56 · 0.56 | 0.92 · 0.84 |
| 6 | 0.98 · 1.02 | 1.16 · 1.46 |

Controls: with all shadows off, `r.ShadowQuality 0`, the face is bright and the white stays grey. With 9 it is white. Contact shadows off change nothing. Photographs in good light have 0.49 to 1.6.

✏️ **Withdrawn, my conclusion of 18:59.** I had read in the files that the shadow of the lids, MIC_Imperial_EyeOcclusion with ShadowTint 0.139, 0.087, 0.172, leaves a tenth of the light, and called it a cause because the numbers were alike. In the game the layer touches the rim of the lids alone, a red tint shows it, and without it the white is as grey as before. Two numbers that look alike are no cause.

**H.U.E. makes it a little darker and not lighter.** T_Sclera_D, linear light beside the iris: the game 0.45 and 0.41, H.U.E. «Bright – Whiter Sclera» 0.34 and 0.31. It took the red of the veins away, and light with it. In the game it weighs less than the number.

**The repair is a number in the material,** it costs the processor nothing, his rule of 18:38. Who has which number, read in 297 cooked eyes: people and Argonians 0.91 from the parent, Bretons 0.8, High Elves 1.88 in every colour, Dark Elves 1.37, Wood Elves 0.87, Orcs 0.91, Khajiit 1.66 and 2.62, Golden Saints 3.51. The artists themselves gave the Golden Saints four times as much as people.

## Whose white becomes light and whose does not

[OWNER] 2 January 2027 Minsk · 19:26 «Смотри, чтобы мы не пропустили никаких из белков, хорошо?» · 19:42 «Ты понял, какие белки нужно осветлять, а какие нет, ибо задуманы не светлыми ?» [AI] The rule told to him then: an eye built like the one of a human, a white round a coloured iris, becomes light. An eye the artists filled with colour or black stays. [/AI] 19:44, when I wanted to take light away from the Redguards because their whites stand out: «А разве у чернокожих людей белки не светлые?» [AI] He is right: **the white is the same for all people, the skin round it is not.** On the photographs it has 0.5 to 1.1 of the light of a fair cheek, 1.4 to 2.2 of a brown one and 4.4 of a dark one. So a number is never chosen by the contrast with the skin, all people have 4.5. [/AI]

| | Who | State on 2 January 2027, 19:43 |
|---|---|---|
| Light | Nords, Imperials, Bretons, Redguards, Orcs 4.5 | in the build d72, portraits out of the file |
| Warm and clean | High and Wood Elves. The artists laid amber over the whole white, ScleraCornerDarkRadius 0.1456 against 0.6, and strong veins. Both stay, [his word](../PROJECT_HISTORY.md#elves-old-men-and-light), only ScleraCornerDarkColor becomes lighter. Shades on his page glaza.html: A the game 0.497 0.262 0.150 · B 0.80 0.52 0.30 with 2.6 · **C 0.92 0.74 0.52 with 3.2, advised** · D 1.0 0.90 0.76 with 3.6, for Wood Elves 4.2, 5.2 and 5.8 | 🔴 he chooses on a page with buttons, [his order of 20:15](../PROJECT_HISTORY.md#elves-old-men-and-light), d72 has the numbers of the game |
| The old | Uriel Septim 2.2 with power 1.0, Jauffre 3.0, both ScleraTint 1 0.93 0.80. With age the white turns darker, yellower and redder, [study of 2014](https://pubmed.ncbi.nlm.nih.gov/25244481/), [review of 2022](https://link.springer.com/10.1038/s41598-022-24403-2) | seen in the studio, in no build. d72 has Uriel 3.2 and Jauffre 4.5 |
| Like people | Renault, the game 1.35, d72 3.2, her power is 1.0. Seen in four numbers, 1.35, 2.2, 3.2 and 4.5, her white is clean even in the game | 🔴 a row of his page, C is the 3.2 of d72 |
| With red veins | Umbra 026B1B, MIC_WoodElf_Sick_Eye_F, a wood elf under an ebony mask, amber over the whole white and strong veins. Seen in the four shades of the Wood Elves, the veins stay in all of them | 🔴 a row of his page |
| Stays | Dark Elves, a black eye with a red iris, ScleraPower 134 · Dremora · Golden Saints · Dark Seducers | seen in the studio |
| Stays | Khajiit, Argonians, the iris fills the eye · vampires, pale with a red rim | seen in the studio |
| Stays | Sheogorath, a yellow eye of a cat, the iris fills it, seen in the studio, run d72rueyes82a · the sick Nord 019CE0, a transparent ghost of a test hall, no player meets him |
| After a look | ogre, goblin, minotaur, scamp, troll, dog, horse, .work/help81/creatures.tsv | not looked at |

Every one of 2801 NPC records of Full leads to a material, 2281 of them are to be light and none is left without a decision, the tables of help81 in .work/help81: npc_eyes.tsv, eye_materials.tsv, npc_review.tsv.

## Plan

- [x] First measure, above.
- [ ] More frames of ours, six people in three kinds of light, and grown-up people on photographs, one page with the pairs for him. Photographs of people stay out of every repository, links alone.
- [x] By the files: the texture of the white in H.U.E. and in the game, and the parameters of the EyeOcclusion materials. The layer fell out as a cause in the game, [the cause](#the-cause).
- [x] In the game, Agni in the same light, one change at a time, [the cause](#the-cause).
- [ ] The studio, `trial/studio.lua` in the Elder Council Chambers of the Imperial Palace, three soft lamps: both sexes of every race, different colours of the eye, daedra, each with the old and the new number, then a page for him.
- [ ] The repair at the layer that is to blame, house rule 59.
