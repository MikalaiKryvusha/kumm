# komp-tree · the Christmas tree of Bruma, tools

Parent: [the plan](../../../ideas/oblivion/47_christmas_tree.md) · Evidence: [shift 61](../../reports/2027-01-01_coord61.md#tree), [shift 62](../../reports/2027-01-01_coord62.md). Status: they run in the open game of a protected run, no part of the pack.

| File | What it does |
|---|---|
| `verts.py` | the vertices of a cooked mesh that retoc to-legacy took out, 966 for SM_TreeEastHemlockSnow |
| `dress_make.py` | the places of balls, gems, candles, garland and small lights, even over the whole outline, no like neighbours, writes `table.lua` and prints its own count |
| `gifts_make.py` | the heap of presents round the foot, writes `gifts_table.lua` |
| `join.py` | `OUT.lua` the dress with its table, `OUT.lua gifts` the presents with theirs |
| `dress.lua` | `X Y Z or g, TURN, top= sink= s= glow=` the whole tree, [its head](dress.lua) names the words |
| `gifts.lua` | `X Y TOP foot=Z` the presents, paper and ribbons are clean pieces of cloths of the game |
| `star.lua` | the star alone in another material and light, to choose by eye |
| `paths.py`, `ground.lua` | how far a place lies off the ways of the citizens, the heights of the ground |
| `swatch.lua`, `gifts_row.lua`, `material.lua` | a wall of cloths, a row of models, the parameters of a material |
| `tour.py`, `tour.lua`, `views_square.txt` | eleven 4K views by one operation of the run |
| `cams.py`, `views_fire.txt`, `face.lua`, `rec.py` | single 4K pictures, a camera before a face, a film of the game in front |
| `page.py`, `page_check.mjs` | the page mesto.html of the phone of KRINIK and a walk through it |
| `puff_curve.py` | the light of a breath frame by frame, the worst frame in percent |

The sigil stone and the signs turn brown inside InstancedStaticMeshComponent. Candles, pearls, golden balls and the cloths work there.
