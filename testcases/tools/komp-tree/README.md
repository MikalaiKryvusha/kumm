# komp-tree · the Christmas tree near Bruma, trial tools of 1 January 2027

Parent: [the plan](../../../ideas/oblivion/47_christmas_tree.md) · Evidence: [shift 61](../../reports/2027-01-01_coord61.md#tree). Status: run in the open game d40rubreath61a and d40rutree61b, no part of the pack.

| File | What it does |
|---|---|
| `verts.py` | the vertices of a cooked mesh that retoc to-legacy took out, 966 for SM_TreeEastHemlockSnow |
| `dress_make.py` | places for ornaments, candles and the garland on the ends of the branches, writes `table.lua` |
| `own_tree.lua` | `MESH X Y Z or g YAW SCALE top=HEIGHT` a tree of our own in the open game |
| `dress.lua` | dresses it, put `table.lua` in the place of `--TABLE--`. Arguments: star 110, warm lights 30, garland 1, flames 1, heading of the star |
| `show.lua` | a row of candidates before the camera |
| `cams.sh`, `face.lua`, `rec.py` | 4K pictures from free points, a camera before a face, a film of the game in front |
| `puff_curve.py` | the light of a breath frame by frame, the worst frame in percent |

The ornaments of a kind stay single components: the materials of the sigil stone and of the signs turn brown inside InstancedStaticMeshComponent. Candles and the garland work there.
