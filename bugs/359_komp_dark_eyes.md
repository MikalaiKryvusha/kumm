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

## Hypotheses, none tested

1. **The textures of H.U.E., Nexus 108,** in the pack since its first versions, [its card](../ideas/oblivion/nexus-108.md): a grey white of the eye in the picture itself. The cheapest to ask: compare its texture with the one of the game.
2. The material of the eye multiplies the white by a shadow of the lids, a number of the material.
3. Occlusion of Lumen or the contact shadows darken the slit between the lids.
4. The light of the remaster is so, without any mod.

## Plan

- [ ] Measure: our frames against free photographs of Wikimedia Commons, white of the eye by cheek, a table and one page with the pairs for him. Photographs of people stay out of every repository, links alone.
- [ ] By the files: the texture of the white in H.U.E. and in the game, their mean brightness.
- [ ] In the game: the same person with and without H.U.E., then the switches of the material and of the light, one at a time.
- [ ] The repair at the layer that is to blame, house rule 59.
