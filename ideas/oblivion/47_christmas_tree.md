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
- More sigil stones are wanted, his word of 12:40.

## Acceptance

- [ ] The smoke. Full RU through Play, the way from the stable of Bruma: the tree is seen from the road, dressed, lit at dusk.
- [ ] The hero looks at every kind of ornament from close by. No prompt appears, the action key gives nothing, the count of his things stays.
- [ ] A load, a journey by the map away and back, an interior and back: one dress each time, never two and never none.
- [ ] The save before and after differs by nothing of ours, and without the mod the spruce stands bare.
- [ ] The days, by a date given to the mod and not by the clock of the machine: 23 December bare, 24 dressed, 31 December and 1 January dressed, 7 January dressed, 8 January bare.
- [ ] The cost: making it in milliseconds, and frames beside the tree with it and without it.
- [ ] Nothing floats: every ornament touches a branch, seen from four sides in 4K.
- [ ] Notes, guide and README in both languages, the row of mod_builds.json, the picture.
