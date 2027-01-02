# A Christmas tree stands near Bruma: KrinikOblivionChristmasTree

**Created:** 2027-01-01 12:13 +03:00 · **Parent:** [the order of 1 January](../../PROJECT_HISTORY.md#tree-scene) · **Status:** in work, the look is approved on 1 January 14:00, three places and the gift decided by 15:14
**Outbound:** [the breath, the nearest sister in code](nexus-5868.md) · [trees near Bruma by the files](../../.work/coord61/trees.py)

His words of 12:05 to 12:12 stand in the history, [the tree](../../PROJECT_HISTORY.md#christmas-tree), [the scene](../../PROJECT_HISTORY.md#tree-scene), [the mod](../../PROJECT_HISTORY.md#tree-mod).

**Goal vector.** Achieve: near Bruma a traveller meets a beautiful snowy spruce of the game, dressed with soul gems, Varla stones, black soul gems, sigil stones and glyph stones, with burning candles on its branches and the shining Star of Azura on its top. The same tree stands on the card at the top of the notes of 0.6.0. Maintain: the world stays as it is, the tree is one of the trees the game has there. Avoid: a thing that can be taken, sold or stolen, an entry in the save, a lost frame.

## Decided by KRINIK

- A mod of our own, its name is KrinikOblivionChristmasTree.
- On the tree are models alone, no thing of the game: nothing can be picked up.
- What hangs on it: soul gems, Varla stones, black soul gems, sigil stones, glyph stones, candles, the Star of Azura on the top.

- It goes into 0.6.0 when it can be done, [12:14](../../PROJECT_HISTORY.md#tree-place-and-days). That means a new composition and new files of the release, and the [sign of the lighthouse](../../bugs/339_DONE_komp_lighthouse_sign.md) goes along.
- It stands from 24 December to 7 January by the clock of the player, both days included, every year.

- On the tree: the spirals of light, the Star of Azura and the candles are beautiful and stay, his words of 13:03. Coloured balls alone, the Orb of Vaermina, Savilla's Stone and the sigil stone, no clear crystal ball. More blue and dark soul gems than now.
- Presents under the tree out of models of the game, his word of 13:08.

- Inside Bruma, on the main square, his word of 13:40. Six places stand on the page mesto.html, far views of each from four sides and from the streets, 13:39.
- The dress goes evenly from the lowest branches to the star, no two things of one colour side by side, 13:46 and 13:50.
- The Star of Azura shines in warm gold and is not drowned in light, 13:51.

- His own six samples, 13:54, .work/coord62/krinik. What they share: balls lead and hang a ball apart from the floor to the star, three sizes mixed at every height, gold ties two or three colours together, long pendants are accents, small warm lights, a golden star of moderate size, branches down to the floor, a heap of presents at their edge.

- The places, 14:36: all three he left, and every player gets one of them by lot for a year. By the attic window nearer to the house, 14:45, but out of it, 14:31. The porch of the large house, offered at 14:55, is taken away again, 16:08, so the three are the window, the chapel and the campfire. His word of 16:04 had been read as the porch in the place of the chapel, that reading is withdrawn. The tree never stands at the same place two years in a row, 16:05: the lot of a year is drawn among the other places alone, counted from 2027 on, `place = (place + lot(year, n - 1)) % n`, so nothing has to be stored.
- The window, the chapel and the campfire are accepted, 16:10. At every place the flat side of the Star of Azura looks at the main gate, so whoever enters Bruma sees it whole, 16:10.
- The candles, 14:57 to 15:26: every foot hidden in the needles, in the middle of a branch and not at its side, each looked at by eye from below and from the side.
- Presents and benches stand in nothing, 14:46, a present lies flat on the ground as it leans, 14:50.
- This tree alone does not move in the wind, 15:37.
- In the evening citizens come to the tree and admire it, 16:16, and that walk is a part of the mod, 16:20. The game knows no point of interest, so six people have it in their schedule while the tree stands, three from 18 and three from 20, tree_guests. 🔴 **The letter is one record and its year is written by code,** [his order of 18:57](../../PROJECT_HISTORY.md#letter-by-code). The twenty prepared letters, their texts and their twenty lines in the stage go. See [the letter by code](#letter). They need not face the tree, standing beside it and talking is enough, his word of 17:41 on 1 January. So the wandering of the game stays and no order to look is added. A talk between them was not caught on a picture.
- The frames of Bruma are measured with the tree and without it on his lap, 15:19, the script stays in the project.

<a id="gift"></a>
## The gift, decided on 1 January, 14:35 to 15:14

[His words](../../PROJECT_HISTORY.md#tree-gift).

- One chest under the tree opens, once a year for every hero. It is full from the moment it appears with the tree, 15:08, not at the opening.
- In it: three repair hammers, one grand, one greater and one common soul gem with their souls, three potions of health, three of magicka, 33 glass arrows, three lockpicks, a sweet cake. Of what was offered three bottles of mead, three potions against diseases and 33 septims, the torches are refused.
- One letter, made by code and no 200 ready ones, its year out of a variable of the save, 15:57 and 15:59. It has the number of the coming year, the same from 24 December to 7 January, in every language of the text the game has. At the lower right the hand «— Криник», in other languages «— Krinik».
- The path grid knows the tree of the year, and when it is gone the grid is the one of the game again, 14:40.

**How.** `tools/pack050/krinik_tree.py` of the private pack writes KrinikOblivionChristmasTree.esp. The module sets KrinikTreeYear and KrinikTreeLetter and calls `SetStage KrinikTree 10` for no tree, 11 and up for a place. The stage enables the chest of the place, fills it when KrinikTreeGiven is another year, and switches the points of the grid 030413 below the tree, tied to the chest by PGRL, as the game does it at gates and drawbridges, 260 grids and 76 scripts. Lines through the controller do not touch the achievements of Steam, [read and measured](../../plans/komp050_achievements.md).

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

## Next

The order stands at the top of [STATUS.md](../../STATUS.md). What is made on 1 January by shift 62:

- [x] The even dress by his samples, `dress_make.py`, 406 things, 84 candles, 700 small lights, the garland. He likes it, 14:00.
- [x] The presents, `gifts_make.py`, 39 boxes in cloths of the game with ribbons and bows, 4 chests.
- [x] Six places on the main square, night and day, twelve views each.
- [x] The module and its test outside the game.
- [x] The places measured against walls, roofs, fires, benches and ways, [shift 63](../../testcases/reports/2027-01-01_coord63.md#places). The module itself stood at all four in the open game.
- [x] Candles in the middles of the branches, [63 looked at one by one](../../testcases/reports/2027-01-01_coord63.md#candles).
- [x] Three places, the lot, the letter and the stage in the module, tree_test.py with 600 players and nine broken versions refused.
- [x] The plugin of the gift is written and builds, [NOT-TESTED] in the game.
- [x] The real chest at the front of every place, tree_update.py, sign_update.py, the guests, d41 and d42, [shift 64](../../testcases/reports/2027-01-01_coord64.md).
- [ ] The presents at the chapel off the steps of the people, d43, then what the report names as not run.

## How a tree is dressed, what the guides and the photographs say

Read on 1 January 2027 at 13:53, after KRINIK had seen that the upper half was empty and had asked for the sources. Before that only the summaries of a search had been read, and no photograph at all.

- [Christmas Central](https://www.christmascentral.com/how-to-decorate-your-christmas-tree/) and [its six steps](https://www.christmascentral.com/resources/tree-resource-center/how-to-decorate-your-christmas-tree-in-6-simple-steps/): lights first, from the trunk out to every branch tip, about 100 for a foot of height. The garland from the top down in gentle swags, 9 feet of it for a foot of height. Ornaments evenly by colour, shape and style, large ones first, small ones fill the gaps, some deep in the branches. The tree is parted into four sides with equal shares. Presents under it, the skirt ends before the lowest branches.
- Balsam Hill, HGTV, Ace Hardware and Guided Review refused to open.
- Photographs of Tallinn, Charlotte Square, Prague, Rockefeller Center and Zurich by Openverse: many small lights even from the ground to the star, branches that begin near the ground, no bare trunk.
- What follows for ours: 8 rounds of garland are 110 m, the guide asks 115. 200 large things with no like one among the six nearest, `dress_make.py` counts it. 420 small lights. The trunk goes 1.3 m into the ground, so the branches begin at 1.5 m.

## Acceptance

- [ ] The smoke. Full RU through Play, the way from the stable of Bruma: the tree is seen from the road, dressed, lit at dusk.
- [ ] The hero looks at every kind of ornament from close by. No prompt appears, the action key gives nothing, the count of his things stays.
- [ ] A load, a journey by the map away and back, an interior and back: one dress each time, never two and never none.
- [ ] The save before and after differs by nothing of ours, and without the mod the spruce stands bare.
- [ ] The days, by a date given to the mod and not by the clock of the machine: 23 December bare, 24 dressed, 31 December and 1 January dressed, 7 January dressed, 8 January bare.
- [x] The first start inside the days, his word of 16:14: the release comes out on 1 January, and a player may start the game for the first time on 29 December. On 1 January by the clock of the machine, nothing set, and on 29 December given to the mod: the first way into Bruma has the tree and the full chest, for a hero of a new game and for an old save that never knew the mod.
- [ ] The cost: making it in milliseconds, and frames beside the tree with it and without it.
- [ ] Nothing floats: every candle sits in the middle of a branch, seen from below and from the side.
- [x] The gift: the chest is full at the first sight, its things are free to take, a load and a second visit bring no second gift, another year does. The letter opens in Russian and in English, the hand stands at the lower right.
- [ ] The ways: with the tree the citizens walk round it, held up by [bug 341](../../bugs/341_DONE_komp_tree_wall_throws.md), the wall throws a hero who stands inside when it is made. Since build 7 the crown and the presents have a wall nobody sees, [the watches](../../testcases/reports/2027-01-02_coord70.md#crown): nobody nearer than 255 cm at all three places, no present stepped on. After 7 January the tree, its walls and the closed points are gone together.
- [ ] Notes, guide and README in both languages, the row of mod_builds.json, the picture.

<a id="letter"></a>
## The letter comes out of the factory of the game

[His order of 18:57](../../PROJECT_HISTORY.md#letter-by-code) and [of 19:23](../../PROJECT_HISTORY.md#factory-of-the-game).

**Goal.** Achieve: every Christmas a new thing with a number, a name and a text of its own. The letter of 2027 stays the letter of 2027. Avoid: a list of years anywhere, in the plugin, the tables of text or the model map.

**How, read in 1.512.105.0 on 1 January 2027.** [The factory in the game map](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md#factory-of-books), [research 203, chapter 4](../../../OblivionRemastered/researches/203_item_instances.md).

1. The plugin holds one book, KrinikTreeLetter 000820, the model. The stage gives it when KrinikTreeYear > KrinikTreeGiven, so a clock that is set back brings nothing twice.
2. github/mods/KrinikOblivionChristmasTree/main.cpp stands in for the one call of the script command AddItem that gives a thing. For the model it makes a new record by the recipe of the altar: make, copy, name, tell Unreal, enter into the table of forms, enter into the list of the save. Its name is «LOC_FN_KrinikTree_Letter 2027».
3. The game itself cuts a text with LOC_ at the spaces and puts the words behind the key into {0}, {1} of the sentence, for every table. So one row serves every year and both editions.
4. The writer of the save left out a made book without an enchantment, two jumps of it lead past the enchantment now.
5. A book reads its text out of the file of its plugin. A made one has no file, so its text is the row LOC_BK_ of its own name.
6. main.lua gives the open letter its look and the words of the chosen language, as before.

**Turned down.** A year in the save for a single letter, built at 19:15 and thrown away at 19:30: an old letter would have changed its year. ExtraTimeLeft and script variables on the thing: both would have wanted a row, a name and a window of their own.

**Acceptance.**

- [ ] The letter of 2027 out of the chest, its name in the chest and in the bag, its window.
- [ ] The gift of the next year brings a second letter. Both lie in the bag in rows of their own and show their own year.
- [ ] A save and a load in the same game, and a load in a game started anew: both letters as before.
- [ ] A clock set back gives nothing, the year 2150 works without a change of any file.
- [ ] English edition, and German there.
- [x] No year stands in the plugin, the texts and the model map, tree_plugin_test.py.

<a id="clock-guard"></a>
## A clock set forward brings no gift

[His word of 20:13](../../PROJECT_HISTORY.md#clock-guard): into 0.6.0, the mod stays 1.0.0.

**Goal.** Avoid: a second gift by moving the clock of the computer a year on. Maintain: an honest player gets his gift every year, whatever he does with sleep, fast start and time zones.

**Draft of coordinator 66, to be checked against the sources before any code, house rule 56.**

1. The number of the start of Windows is KUSER_SHARED_DATA.BootId, its offset 2C4 was named from memory. The date of the start is the time in UTC less the time the machine has been up. To be checked: does that counter go on in sleep and over a fast start of Windows.
2. Two more globals of the plugin beside KrinikTreeYear and KrinikTreeGiven. The pair is compared before the gift is decided, and a pair that was found moved is not overwritten until the clock is back.
3. Its limit: a move shows only when the save has written a pair in the same start of Windows. A clock moved before the first load after switching on is not seen. To be told to him in one sentence.

**Cases,** the module gets another date, the clock of the machine is never touched: an honest year later in another start, an old save, a move forward and back in one start, the clock put right again, sleep, another time zone.
