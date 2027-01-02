# Idea 55 · A feast for every season of Cyrodiil

**Created:** 2027-01-02 17:11 +03:00, coordinator 78 · **Status:** ✅ the feasts below are taken by KRINIK, versions are talked over, no code · **Parent:** [plan 189](../../../OblivionRemastered/plans/189_EPIC_next_versions.md) · **Sources:** [feasts of the year](../../researches/oblivion/festivals_of_the_year.md) · **Done already:** [the tree](47_christmas_tree.md) · **Own documents:** [Maslenitsa](53_maslenitsa_bonfire.md), [Kupala](54_kupala_night.md)

[OWNER] 2 January 2027 Minsk, in one talk ·
16:57 «Нужно какое-то место, где есть NPC на улице. Чтобы можно было им прописать в распорядок дня - сходить вечером на костёр Масленицы.» ·
16:58 «Не если успеем, а хочу быть готовым к весте и или в 0.7.0 или в 0.8.0 сделать костёр масленицы.» ·
17:04 «Осень, конец жатвы. Праздник урожая. Берем в идеи. Дажинки называется в Беларуси такой праздник» ·
17:05 «Обязательно делаем 31 октября Хэллоуин, древний Самайн. Бери в идеи» · «"Ноябрь Праздник огней на воде, Таиланд" Бери в идеи.» ·
17:06 «3D модели тыкв страшных сможешь для Хеллоуина найти, или сам сделать? Чтобы мы внутрь их свечи поставили.» ·
17:07 «3D модели снопов сена можешь сделать или скачать?» · «День всех влюбленных сделаем? Сердечки 3Д модели сможешь сделать? Валентинки» ·
17:10, on Diwali «Я слышал о нём. Вроде бы очень популярный праздник, да?»

| Feast | Days | The things | His word |
|---|---|---|---|
| Valentine's Day | 14 February, Heart's Day of Tamriel is 16 Sun's Dawn | hearts, letters | asked for, told yes |
| Maslenitsa | 8 to 14 March 2027 | effigy and fire | 🔴 has to be public before 8 March 2027, in 0.7.0 or 0.8.0 |
| Kupala | night of 6 to 7 July | fire, wreaths on water, flower of the fern | taken |
| Dazhynki | end of the harvest, Harvest's End in Tamriel, day to be read | figures of straw along the road, the last sheaf | taken |
| Halloween | 31 October, Witches' Festival is 13 Frostfall | carved pumpkins with candles inside | 🔴 done without fail |
| Lights on the water | November, the day moves | baskets with candles on a river | taken |
| Diwali | 29 October 2027 | small oil lamps on steps, a pattern on the ground | taken, 17:23 |

## What was read on 2 January 2027

- Oblivion.esm has HayBail01, DUNHay, TargetHay01, CropWheat01, Pumpkin01, CropPumpkin01, FlowerBouquet01, RowBoat01, twenty ferns, CRTdragonLamp01, 37 banners and 67 candles, `.work/coord78/props.py`. No lantern of paper, no scarecrow, no heart, no sheaf. Names of models of the old file, their look in the remaster was not seen.
- People in the streets by their schedules, `testcases/tools/komp_who_is_outside.py`: in the evening six in Chorrol and in Bravil, four to six in Skingrad, three to five in Cheydinhal, nine in Bruma.
- Twenty-five views of four towns from above, run d70rutowns78a, .work/plays/d70rutowns78a. The square at the gate of Chorrol with the statue is the largest paved one of them.

## The pumpkins of Halloween

[OWNER] 17:23 · «Тыквы нужны будут хелоуинские, с вырезами страшных морд. … И внутри полость нужна будет, чтобы свечи внутрь поставили, и чтобы эти вырезы страшных морд светились.»

So a model of our own: a shell with a wall one sees in the cut, a hollow for a candle of the game, a lid, several different faces. The light comes out of the cuts by the candle inside. 29 free photos with authors and licences lie in F:/ai_sandbox/KUMM_TEMP/refs/halloween, LIST.md, eleven photos of straw figures in refs/dazhynki, those are foreign and for the eye alone, never for a repository.

[OWNER] 17:26 · «3D модели умеешь для Unreal Engine рисовать? Сможешь взять тыкву из игры, и на её основе сделать 3D модель хелоуинской тыквы?» · 17:28 «Можешь скачать и установить на C себе последний блендер с мощными MCP»

[AI] First draft of 17:28, a shape of our own and not yet the pumpkin of the game: `blender -b -P .work/coord78/pumpkin.py -- OUT.png`, 24 s, hollow, rind, lid, two faces, candle, 38,500 triangles each. To repair: the light is pink, the rind too smooth. Blender 5.3.0 Beta stood in Program Files, 5.3.1 by winget. The bridge MCP of the Blender laboratory 1.0.3 lies in F:/_devtools/blender_mcp, not connected to the chats. Next: take Pumpkin01 out of the game, carve it, and cook one model for the game. The game is Unreal 5.3, the editor on this machine is the kit of Conan, 5.8.2, F:/CEUE5Devkit, so the right editor is the open question. [/AI]

### Where the pumpkins stand

[OWNER] 2 January 2027 17:31 Minsk · «Тыквы Хеллоуина расставим по всем городам, и по всем более-менее людным деревушкам и фермам по всему Сиродилу. На столбах, на крыльце домов, лесенках. Больше у жилых домов, так как это жильцы делают, меньше или почти без - у административных зданий и районов.»

- [ ] All towns, and every village and farm with people, `.work/coord78/farms.py` names them.
- [ ] On posts, porches and steps. Many at the houses people live in, few or none at castles, guilds, chapels and offices: the people of a house have made them.
- [ ] A part of them wears the hat of a witch. [OWNER] 2 January 2027 17:32 Minsk · «Можно будет попробовать тывкы с ведьминой шляпой сделать» [AI] It fits the Witches' Festival of Tamriel, 13 Frostfall. A draft in Blender first, then his look. [/AI]
- [ ] [AI] Places by a rule from the doors of the game, whose house a door leads into, and not by a list written by hand. The count of lights and its cost are measured with the game in front, house rule 7. [/AI]

## First question to the game

🔴 Does a model of our own, cooked by us, show itself in the world of the remaster? Hearts, a carved pumpkin, a sheaf depend on it. One small model answers it, before anything is promised. Until then only what the things of the game can build is certain: figures of bales, an effigy, candles and lights.

## [AI] One mod for all of them

Days by the clock of the computer, a thing in the world, guests by their schedule, a gift once a year, a window that tells of it once: the tree has all five. They become the common part of one mod of feasts, the tree moves into it, a new feast is a row with its days, its place and its things. His saves with the present of 2027 must go on.
