# Bug 359 · The whites of the eyes of people are darker than their skin

**Status:** 🔴 OPEN, seen on one picture of ours, the cause is not known · **Severity:** S2, every talk shows it · **Found:** 2 January 2027, 18:35 Minsk, by KRINIK on the page of 0.6.0
**Build:** Full 0.6.0, the picture waterfront_ru.webp, Agni in the inn «Разбитая бочка» · **Fixing:** phase 1 of 0.7.0, its place in the list is question 1 of [interview 076](../interviews/interview_076_komp070_roadmap.md)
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

So the white of her eyes is four to nine times too dark beside photographs of people with light skin. One picture of ours and seven good spots on six photographs: enough to call it a fault, too little for a target number. Two more spots fell on an iris and are left out.

Photographs: F:/ai_sandbox/KUMM_TEMP/refs/eyes, ten, with LIST.tsv for page and licence, from Wikimedia Commons by portraits.py. [OWNER] 2 January 2027 18:40 · «Накачай себе фото людей для референса … Вот туда и качай» · 18:41 «В Гугле ищи, там бесплатно и много» [AI] The next ones come from Google, grown-up people with light skin by a candle and by day, for most of the ten are children. Commons answered 429 after ten. [/AI]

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
