# Bug 341 · The wall round the Christmas tree throws a hero who stands inside it into the sky

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d50 and d51, seen in the game, closes with the release · **Severity:** S1, a character can be lost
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

**Seen, 2 January 2027, 02:27 to 02:45,** the hero put on 36 to 50 points a place from a standing start, [the table](../testcases/reports/2027-01-02_coord71.md#sweep). Wherever two solid bodies meet or overlap a person who stands in both is thrown, up to kilometres. It was more than the columns of build 7:

1. The columns over the presents inside the cylinder, 13 bad points of 36 at the window.
2. The presents and the trunk themselves, solid as they were, inside the cylinder or touching it: one thrown kilometres, one 41 m.
3. Two presents beside each other without any wall, so in d48 and every older build too: one thrown 13 m.
4. The cylinder ended at 2.7 m. From its middle the shortest way out is up, the hero stood on its roof at 263 cm.

**The real load is real.** A save made on the spot without a tree, loaded in the season: the game puts the hero there first, the tree comes round him, [d49ruinside71a](../testcases/reports/2027-01-02_coord71.md#real-load).

## Fix plan

**Goal vector.** Avoid: anybody stands inside a wall of ours. Maintain: nobody walks nearer than 250 cm to the trunk and nobody steps on a present.

- [x] 1. The real path, on d49 and then on d50, [five loads](../testcases/reports/2027-01-02_coord71.md#loads). The game puts the hero down before the tree comes.
- [x] 2. One body and not two. The cylinder of 235 cm alone stops people, 7 m high so that nobody is left upwards, and everything else of ours answers 0 to the channel of pawns. Presents, chests and trunk still meet an arrow.
- [x] 3. Nobody of importance inside when it is made: the hero goes in front of the chest that opens at every load that puts him within 255 cm of the trunk, K2_TeleportTo, his face to the tree. A citizen is pushed out to the side by the one body, seen at three points.
- [x] 4. Proof: 129 points at the three places, real loads at the window, citizens inside, the ways of the evening at all three places.
- [x] 5. The way back was not needed.

INTENT: the code made two and more solid bodies over one place, the sweep expects nobody thrown, the plan of the tree says that the citizens walk round it and the hero opens the chest.
TWINS: searched SetCollision and AddComponentByClass in every mod of ours, audit70, .work/audit70/twins.md. No other body of ours stands where somebody can be at a load.

**Risks.** A citizen who comes out of a house does so by a door and not inside the circle, but one who was saved there is. Thrown people are found by walkers.lua, their height is not read there yet.

## Decisions made without the owner

The wall itself, at 01:12, to keep his word that the citizens walk round the tree. That presents let people through, for two presents beside each other threw the hero 13 m in d48 already: a citizen's foot may pass the corner of a small present at the window, once in 145 steps. Both are named to him in the last message of the night.

## Links

[The plan of the tree](../ideas/oblivion/47_christmas_tree.md) · issue 52 · EXP-0982

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: one body in place of two stops people at the tree, and a hero whose load puts him inside is set before it.
- Where: pack 0.6.0.
- How verified: five real loads, [runs](../testcases/reports/2027-01-02_coord71.md#loads). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
