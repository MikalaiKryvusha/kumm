# Bug 359 · The whites of the eyes of people are darker than their skin

**Status:** 🔴 OPEN, seen on one picture of ours, the cause is not known · **Severity:** S2, every talk shows it · **Found:** 2 January 2027, 18:35 Minsk, by KRINIK on the page of 0.6.0
**Build:** Full 0.6.0, the picture waterfront_ru.webp, Agni in the inn «Разбитая бочка» · **Fixing:** 0.7.0 by [his word of 18:48](../PROJECT_HISTORY.md#eyes-into-070), coordinator 81 · **Ticket:** [67](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/67)
**Parent:** [plan 191](../../OblivionRemastered/plans/191_epic190_phase1_bugs.md) · [his words](../PROJECT_HISTORY.md#eyes-of-people)

## Symptom

Agni looks into the camera, the light falls on her face from the left below. The whites of both eyes are dark grey and darker than the skin beside them. A bright point stands in each pupil, so light reaches the eye.

## Goal and acceptance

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

## Hypotheses, none tested

1. **The textures of H.U.E., Nexus 108,** in the pack since its first versions, [its card](../ideas/oblivion/nexus-108.md). [AI] Less likely now: the pack carries the file «Bright – Whiter Sclera», so the picture should be lighter than the one of the game. Still the cheapest to ask, by the files. [/AI]
2. The material of the eye multiplies the white by a shadow of the lids, a number of the material.
3. Occlusion of Lumen or the contact shadows darken the slit between the lids.
4. The light of the remaster is so, without any mod.

## Plan

- [x] First measure, above.
- [ ] More frames of ours, six people in three kinds of light, and grown-up people on photographs, one page with the pairs for him. Photographs of people stay out of every repository, links alone.
- [ ] By the files: the texture of the white in H.U.E. and in the game, their mean brightness.
- [ ] Read the parameters of the EyeOcclusion materials and of their parent.
- [ ] In the game, Agni in the same light, one change at a time by the remote: the component or slot with EyeOcclusion hidden · H.U.E. taken out · contact shadows and occlusion of Lumen off. Measured by eyes.py.
- [ ] The repair at the layer that is to blame, house rule 59.
