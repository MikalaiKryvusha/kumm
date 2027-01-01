# A Christmas tree stands near Bruma: KrinikOblivionChristmasTree

**Created:** 2027-01-01 12:13 +03:00 · **Parent:** [the order of 1 January](../../PROJECT_HISTORY.md#tree-scene) · **Status:** ordered and in work with coordinator 61
**Outbound:** [the breath, the nearest sister in code](nexus-5868.md) · [trees near Bruma by the files](../../.work/coord61/trees.py)

His words of 12:05 to 12:12 stand in the history, [the tree](../../PROJECT_HISTORY.md#christmas-tree), [the scene](../../PROJECT_HISTORY.md#tree-scene), [the mod](../../PROJECT_HISTORY.md#tree-mod).

**Goal vector.** Achieve: near Bruma a traveller meets a beautiful snowy spruce of the game, dressed with soul gems, Varla stones, black soul gems, sigil stones and glyph stones, with burning candles on its branches and the shining Star of Azura on its top. The same tree stands on the card at the top of the notes of 0.6.0. Maintain: the world stays as it is, the tree is one of the trees the game has there. Avoid: a thing that can be taken, sold or stolen, an entry in the save, a lost frame.

## Decided by KRINIK

- A mod of our own, its name is KrinikOblivionChristmasTree.
- On the tree are models alone, no thing of the game: nothing can be picked up.
- What hangs on it: soul gems, Varla stones, black soul gems, sigil stones, glyph stones, candles, the Star of Azura on the top.

- It goes into 0.6.0 when it can be done, [12:14](../../PROJECT_HISTORY.md#tree-place-and-days). That means a new composition and new files of the release, and the [sign of the lighthouse](../../bugs/339_komp_lighthouse_sign.md) goes along.
- It stands from 24 December to 7 January by the clock of the player, both days included, every year.

- On the tree: the spirals of light, the Star of Azura and the candles are beautiful and stay, his words of 13:03. Coloured balls alone, the Orb of Vaermina, Savilla's Stone and the sigil stone, no clear crystal ball. More blue and dark soul gems than now.
- Presents under the tree out of models of the game, his word of 13:08.

- Inside Bruma, on the main square, his word of 13:40. Six places stand on the page mesto.html, far views of each from four sides and from the streets, 13:39.
- The dress goes evenly from the lowest branches to the star, no two things of one colour side by side, 13:46 and 13:50.
- The Star of Azura shines in warm gold and is not drowned in light, 13:51.

- His own six samples, 13:54, .work/coord62/krinik. What they share: balls lead and hang a ball apart from the floor to the star, three sizes mixed at every height, gold ties two or three colours together, long pendants are accents, small warm lights, a golden star of moderate size, branches down to the floor, a heap of presents at their edge.

## Open, his

- The place. He chooses it out of several near Bruma, each in 4K by day and at dusk, seen from the road.

## How it is built

1. The mod waits for the same event of a loaded world as [KrinikOblivionBreath](nexus-5868.md), it asks nothing by a clock.
2. In Tamriel it makes one actor of its own at the tree. Each kind of ornament is one component with many copies, so the whole dress is about ten draws. No collision, no record, no save.
3. The places are a table in the mod, found once at the real tree and looked at by eye. So two starts show the same tree.
4. Flames and the few lights have an end of sight. Far away the dress is not drawn.
5. A world that ends takes the actor with it. A second load makes it once again and never twice.

## Proven in the game on 1 January, run d40rubreath61a

- A tree of our own stands: StaticMeshActor with SM_TreeEastHemlockSnow, 12.6 m high at scale 1, the shape of a Christmas tree. Tried at the city gate, UE 43650 -209750 36521, the ground by a ray. KRINIK allows a tree of our own and a place inside Bruma, 12:17.
- Its needles answer no ray, the trunk alone does. So the ends of the branches come out of the mesh: retoc to-legacy, .work/coord61/verts.py finds the 966 places of its plain copy, tips.py picks 65 ends.
- AddComponentByClass with InstancedStaticMeshComponent and AddInstance work from Lua. 65 ornaments and 21 flames of NS_Static_Candle_01: 181 ms the first time with the loading of the models, 4 ms the second time.
- Velkynd, Varla and soul gems shine by themselves. The Star of Azura is a dark metal, with the material MIC_arvarlastone01a it shines white and is the finest thing at night.
- Places looked at: the road by the city gate, the hill beside the stable, the square under the castle with a large boulder, the castle yard with the statue, two braziers and a spruce of the game.
- Run d40rutree61b: 76 ornaments, 66 candles with flames, a garland of 250 glowing pearls, 8 lights and the star take 14 ms, 234 ms with the loading of new models. The signs of the standing stones glow in four colours by four materials, their names stand in dress.lua.
- He wants more sigil stones, coloured glyphs, something that shines and glitters, and more candles, [12:40 and 12:41](../../PROJECT_HISTORY.md#tree-place-and-days).
- The page of the places was sent after that, mesto.html of port 50991: А the city gate, Б the hill by the stable, В the castle yard, Г the square under the castle. The advice was А. His letter is awaited.

## Next, for the coordinator who goes on

- [ ] His letter of the place. The page is mesto.html with buttons for the views, А to Д. Advice: Д, the square behind the city gate. Trial place UE 37350 -209150 36871 stands on the pavement, move it onto the snow and leave the way free, look at the path of the citizens.
- [ ] More views of Д, by day too, from the chapel, from the castle stairs and from the hall. Dressed trees for В and Г, they show the bare place now.
- [ ] More soul gems, blue SM_soulgemlesser01 and dark SM_soulgemblack, in SHARE of dress_make.py.
- [ ] Presents: seen in the files SM_middlechest01 and 02, SM_upperchest01, SM_lowerclasschest01 and 02, baskets SM_lowerthatchbasket01 and 02, sacks SM_sack01 and 02, folded cloth SM_foldedcloth01 to 05 in five colours. No ribbon found. show.lua puts them in a row. Models alone, nothing opens.
- [ ] How beautiful trees are dressed, a short search at 13:04: large things first and deeper, small ones at the ends, lights inside for depth, few colours, the topper decides from afar. [HGTV](https://www.hgtv.com/lifestyle/entertaining/create-a-designer-christmas-tree), [Ace](https://www.acehardware.com/tips/holiday/lights/how-to-decorate-a-christmas-tree/), [Home Depot](https://www.homedepot.com/c/How_To_Decorate_Christmas_Tree). City trees are still to be looked up.
- [ ] The mod itself, KrinikOblivionChristmasTree, by the events of KrinikOblivionBreath, with the world of Bruma or Tamriel by the place, the days, one dress for a world, an end of sight for flames and lights. 66 flames of Niagara are to be measured. Tools and table: [komp-tree](../../testcases/tools/komp-tree/README.md).
- [ ] The issue on GitHub as an approved idea, `enhancement`, `mod pack`.

## How a tree is dressed, what the guides and the photographs say

Read on 1 January 2027 at 13:53, after KRINIK had seen that the upper half was empty and had asked for the sources. Before that only the summaries of a search had been read, and no photograph at all.

- [Christmas Central](https://www.christmascentral.com/how-to-decorate-your-christmas-tree/) and [its six steps](https://www.christmascentral.com/resources/tree-resource-center/how-to-decorate-your-christmas-tree-in-6-simple-steps/): lights first, from the trunk out to every branch tip, about 100 for a foot of height. The garland from the top down in gentle swags, 9 feet of it for a foot of height. Ornaments evenly by colour, shape and style, large ones first, small ones fill the gaps, some deep in the branches. The tree is parted into four sides with equal shares. Presents under it, the skirt ends before the lowest branches.
- Balsam Hill, HGTV, Ace Hardware and Guided Review refused to open.
- Photographs of Tallinn, Charlotte Square, Prague, Rockefeller Center and Zurich by Openverse: many small lights even from the ground to the star, branches that begin near the ground, no bare trunk.
- What follows for ours: 8 rounds of garland are 110 m, the guide asks 115. 200 large things with no like one among the six nearest, `dress_make.py` counts it. 420 small lights. The trunk goes 1.3 m into the ground, so the branches begin at 1.5 m.

## Acceptance
## Acceptance

- [ ] The smoke. Full RU through Play, the way from the stable of Bruma: the tree is seen from the road, dressed, lit at dusk.
- [ ] The hero looks at every kind of ornament from close by. No prompt appears, the action key gives nothing, the count of his things stays.
- [ ] A load, a journey by the map away and back, an interior and back: one dress each time, never two and never none.
- [ ] The save before and after differs by nothing of ours, and without the mod the spruce stands bare.
- [ ] The days, by a date given to the mod and not by the clock of the machine: 23 December bare, 24 dressed, 31 December and 1 January dressed, 7 January dressed, 8 January bare.
- [ ] The cost: making it in milliseconds, and frames beside the tree with it and without it.
- [ ] Nothing floats: every ornament touches a branch, seen from four sides in 4K.
- [ ] Notes, guide and README in both languages, the row of mod_builds.json, the picture.
