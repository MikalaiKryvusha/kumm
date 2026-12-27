# The first window: scouting by eye

> **Created:** 2026-12-27 12:23 +03:00 · **Parent:** [README.md](README.md) · **Status:** [NOT-TESTED], waits for «игра твоя» of coordinator 19

The owner's order of 27 December 2026 12:22, words in [plan 188](../../../../OblivionRemastered/plans/188_film_4_wow.md): the agent scouts with its own eyes and asks of every place whether it impresses, and whether it can stand beside the best pictures of the internet. A place that is merely there is not enough.

## Before the start

1. A new chat does this, not one that is four fifths full: pictures are read worse there.
2. Find six to eight reference frames and look at them first: a Blizzard cinematic with one figure before a huge light, the night in 1917 lit by flares, a small figure before a colossus in Dune, a street of lamps in rain, a battle of mages in the dark, the best screenshots of Oblivion Remastered itself. Note for each what makes it strong: the share of darkness, the size of the figure, the number of lights, the depth. Links and notes go into [EPIC.md](../../../manuals/cinematography/EPIC.md), the pictures into `F:/ai_sandbox/KUMM_TEMP/film4/ref`.

## Commands, from KUMM

`S` is `python -B -X utf8 .work/film4/kit/stand.py`, `G` is `testcases/tools/komp-film4/stage.py`. Take the lock `kumm-film4` for 60 minutes, then read the field sheet by `node tools/hooks/film-manual.mjs --read <digest>`.

| Step | Command | Good when |
|---|---|---|
| 1. Open | `KOMP_CALM=1 S open f4a .work/save276/overlay_clean ru` | the hero stands at Rumare, 32 s |
| 2. Slow world | `S do f4a G probe` | `PROBE pass`, both rays 1 |
| 3. The street | `S do f4a G look s02,s03` | six lamps and the Tower at the width of a phone. This decides about the opening |
| 4. Blue candles | `S do f4a G look s17` then `look s17@19.8` | the ring of light and the statue are found at once |
| 5. The Arena | `S do f4a G look s21,s28` | night, rain, tiers. Four journeys are the limit of a start |
| 6. Close | `S close f4a`, release the lock, tell coordinator 19 | saves verified |

The stills lie in `.work/sliders8/runs/f4a`. The fort, the red candles, the hill and the road at Skingrad (`komp_look047.py`, STARTS, liked by coordinator 19) come in a second start.

## The verdict of a place

Lay the still beside its reference frame and answer in one line each. Two answers of «no» send the place to its replacement in the plan.

1. What do I feel in the first second, and is it what the script wants here?
2. Where does the eye go, and is that the thing the pack has added?
3. Is there one large dark shape, one light, one small figure?
4. Would I stop scrolling for it?
5. What does the reference have that this has not, and can hour, weather, height or lens give it?

The Arena is a location of its own, `ArenaMatchCell` 00091B46. The middle of its ring lies at 2052, 2133, 5750, the gates 13 m to the south and north. ChorrolArena is the second choice.
