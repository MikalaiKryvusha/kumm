# Idea 53 · The bonfire of Maslenitsa

**Created:** 2027-01-02 16:55 +03:00, coordinator 78, from a question of KRINIK · **Status:** ❓ place and version are talked over with him, no code · **Parent:** [plan 189](../../../OblivionRemastered/plans/189_EPIC_next_versions.md) · **Pattern:** [the Christmas tree](47_christmas_tree.md)

[OWNER] 2 January 2027 16:55 Minsk · «Какой из городов, или локация хорошо подходит под разведение весеннего костра Масленицы? Это ведь славянская языческая традиция - сжигать чучело Зимы, верно?»

## Goal and acceptance

Achieve: in the week of Maslenitsa a player finds a feast outside a town, an effigy of Winter on a pole, a fire, people round it, and a gift once a year, as at the tree.

- Situation. The clock of the computer stands in the week of Maslenitsa, evening in the game.
- Action. The player comes to the place.
- Result. The effigy stands, on the last day it burns, townsfolk stand round it.
- Check. To be written with the plan, the cases of the tree are the pattern.

## What is known

- The week before the Great Lent, seven days that end 49 days before Orthodox Easter. Easter 2027 is 2 May, so Maslenitsa is 8 to 14 March 2027. The date is computed by a few lines from the rule of Easter, house rule 41, never kept as a list.
- Tamriel has a feast of its own in those days, First Planting on the 7th of First Seed, [UESP](https://en.uesp.net/wiki/Lore:First_Planting), found on 2 January 2027. So the feast has a name the world knows.
- The tree has already solved the season by the clock of the computer, the yearly gift with its letter, the walk of the townsfolk in the evening, the wall that leads them round a thing and the window that tells of it once.

## The place

[OWNER] 2 January 2027 · 16:57 «Нужно какое-то место, где есть NPC на улице. Чтобы можно было им прописать в распорядок дня - сходить вечером на костёр Масленицы.» · 17:11 «Ты костер Масленицы в городе хочешь жечь? Он же большой будет. Может за городом на полях и фермах?»

So: open ground outside of a town, and people who live beside it. Counted by `.work/coord78/farms.py` from the schedules of Oblivion.esm, guards apart, distance from the marker to the middle of the town:

| Place | People of the place | To the town |
|---|---|---|
| **Fields and vineyards west of Skingrad,** Grateful Pass Stables | 11: Gaston Surilie, Tamika, Reman Broder, Uuras the Shepherd and more | about 100 m |
| Border Watch | 8 | 130 m by the marker, to be checked, Leyawiin lies further |
| Water's Edge | 6, two families of farmers | 255 m |
| Weynon Priory and Odiil Farm by Chorrol | 5, a shepherd and farmers among them, the main quest attacks the priory | 150 m |
| Pell's Gate with the farm of 0.6.0 | 3 of the game and those of the mod | 590 m |

[AI] Proposed to him: the fields of Skingrad. Seen from above on 2 January, run d70rufarms78b, UE -108356 -10927 8837: two fenced vineyards, sheds, the road, grass, the wall of the town close by. Odiil Farm is smaller and stands in a wood, Water's Edge and Pell's Gate lie under trees. His choice is open. Bruma has the tree. The squares of four towns were filmed first, run d70rutowns78a, a fire as big as he means does not belong there.

## Decided, 2 January 2027

✅ **The fields of Skingrad.** [OWNER] 17:34 Minsk · «По масленице - найдешь лобное место возле виноградников Скинграда. Там построим масленичный костер, поставим столы, прилавки со сдобой, скамейки, лавки, несколько уличных фонарей простых»

- [ ] Find the open ground by the vineyards where people gather, seen from the road and from the gate. Free of the path grid, of trees and of the roofs of straw. [AI] The edge of the lower field by the road was my guess from above, .work/plays/d70rufarms78b/skin_3.webp, not walked. [/AI]
- [ ] The bonfire with the effigy, tables, stalls with buns and pancakes, benches, a few plain street lanterns.
- [ ] The people of the vineyards and of the town come in the evening, by their schedule.
