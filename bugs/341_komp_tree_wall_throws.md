# Bug 341 · The wall round the Christmas tree throws a hero who stands inside it into the sky

**Status:** 🔴 OPEN, holds 0.6.0 · **Severity:** S1, a character can be lost · **Fixing:** coordinator 71, first work of the shift
**Build:** d49 e016c57fac2a, build 7 of KrinikOblivionChristmasTree, public 3e041e7. Never released, d48 and every older build do not have it · **Environment:** Steam 1.512.105.0, Full RU, a disposable hero
**Found:** 2 January 2027, 02:09 Minsk, by the question of audit70: what happens to a hero who has saved on the spot of the tree before the season and loads in it
**Evidence:** run d49rufinal70c, op090 to op140, .work/coord70/inside.lua, hero.lua · [the report](../testcases/reports/2027-01-02_coord70.md#inside)

## Description

The crown of the tree and every present have got a wall nobody sees, so that the citizens walk round them, [why](../testcases/reports/2027-01-02_coord70.md#crown). A hero who finds himself inside is pushed out by the engine. Where the wall of the crown and the column over a present overlap he is flung upwards, kilometres within seconds.

## Steps to reproduce

1. The tree of build 7 stands at the chapel, `mod_trial.py main.lua out.lua place=2`.
2. inside.lua puts the hero at a point inside, without a sweep, his speed is zero.
3. hero.lua reads distance and height, twice, 4 s apart.

## Expected result

He stands outside, on his feet, in front of the tree.

## Actual result

| Point from the trunk, cm | d48, no walls | d49, walls |
|---|---|---|
| (30, -120), the crown alone | 124 cm, height 37049, stays | pushed out to 264 cm, height 37022, stays |
| (-100, 50), crown and columns | 104 cm, height 37108, stays | 265 cm, 37174, then height 236561 |
| (0, 90), crown and columns | 90 cm, height 37102, stays | height 594423, then 1196212 |

## Root cause

Two solid bodies over the same ground. The engine takes a pawn out of a body it stands in along the shortest way, and with two of them each way leads into the other, so the pushes add up. **Seen:** the three points above. **Read and not seen:** the sentence about the adding pushes.

Not reproduced yet: a real load. The hero had been flying, the game refused the quick save, and the load brought an older one. So whether the game puts the hero down before or after the tree is made is open, and so is what happens to a citizen whose day begins inside.

## Fix plan

**Goal vector.** Avoid: anybody stands inside a wall of ours. Maintain: nobody walks nearer than 250 cm to the trunk and nobody steps on a present.

- [ ] 1. The real path first, on d49: fell.lua, walk or jump the hero to (36470, -209715), two metres from the trunk of place 1, with the ground under his feet, quick save, quick load. Then the same save out of a game started anew. Read hero.lua.
- [ ] 2. One body and not two. **The cylinder of 235 cm alone, no columns.** audit70 has reckoned it, .work/audit70/overlap.py: 10 of 15, 18 of 22 and 22 of 29 parcels lie inside it anyway, and no single cylinder round the trunk can take in all of them and leave the chest outside, at the window the chest is 289 cm away and the last parcel 319. A parcel outside can be stepped on then, seen once in 231 cells, which hurts nobody. The places of a saved hero to try include the top of a parcel, place 1, (100, 135) from the trunk.
- [ ] 3. Nobody inside when it is made: at the arrival the hero goes to a free place in front of the chest when he stands within the radius, K2_TeleportTo, before the cylinder is there. The citizens the same way, one pass over them at the arrival and never again. tree_test.py gets both, with a broken version each.
- [ ] 4. Proof: points 1 m apart all over the circle at the three places, each from a standing start, a real load at two of them, a cold start, a citizen moved inside. Every one ends on his feet outside. Then walls.sh at the three places and guests.sh once more.
- [ ] 5. **The way back,** if 2 and 3 do not hold by the morning: build 6 of the tree without walls, `git show 305268d:mods/KrinikOblivionChristmasTree/Scripts/main.lua`. People go through the lower branches then, which costs nobody anything, and KRINIK is told so in the last message. A lost hero weighs more than a citizen between branches.

**Risks.** A citizen who comes out of a house does so by a door and not inside the circle, but one who was saved there is. Thrown people are found by walkers.lua, their height is not read there yet.

## Decisions made without the owner

The wall itself was my decision at 01:12, to keep his word that the citizens walk round the tree. He has not been told of it yet.

## Links

[The plan of the tree](../ideas/oblivion/47_christmas_tree.md) · issue 52 · EXP-0982
