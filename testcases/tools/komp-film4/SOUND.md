# Sound of film 4

> **Created:** 2026-12-27 12:22 +03:00 · **Parent:** [README.md](README.md) · **Status:** a list for the recording, nothing is recorded. [NOT-TESTED]

The game is almost silent on the hidden desktop. Every sound below comes from one visible start, taken by `komp-audio/game_sound.cpp` (`build.cmd` makes the exe), which hears the process of the game alone. The music of the game is off for it. Files go to `F:/ai_sandbox/KUMM_TEMP/film4/sound`. A recording is 20 s long unless said, so that the cut can choose. The music leads, the sound lies under it and comes forward in the quiet part and in the half bar of black.

| Bars | Sound | Recording |
|---|---|---|
| 1–3 | wind over roofs, one torch, a low whoosh when the lamps come | `night_street`, Talos Plaza at 20:30, the hero stands. The whoosh is the start of a fire spell, `cast_fire` |
| 4–6 | steps on stone, a river, then a snowstorm and steps in snow | `steps_stone`, `river`, `snow_walk`, the hero walks |
| 7–8 | wind and birds by the lake | `lake_day` |
| 9–12 | dripping, the torch close, the spell from the hand to the wall, the blast, silence for half a bar | `hall`, `torch`, `cast_fire` with its flight and impact, three times |
| 13–15 | steps on a dirt road, crickets, the torch | `road_night`, the hero walks past two lanterns |
| 16–18 | wind in stones, surf, wind in the mountains | `fort`, `surf`, `mountain` |
| 19–20 | the wind grows with the music | `mountain` again |
| 21–22 | the crowd of the Arena, rain, thunder far away | `arena_crowd` 60 s in ArenaMatchCell, `storm` 60 s outside with the weather 00038EF1 |
| 23–27 | the spell in the hand, fire, frost and shock with their impacts | `cast_fire`, `cast_frost`, `cast_shock`, three times each |
| 25–28 | frost that bursts, a bolt of lightning, the violet gate of a summons, plate of two daedra | `arena_fight` 60 s in ArenaMatchCell, three mages awake, `mages.py put` and `fight`, the hero immortal |
| 28 | all three at once, then everything deep and slow | the three impacts on one beat, slowed in the cut to a quarter |
| 29 | bodies fall, the crowd roars | `arena_crowd`, its loudest part |
| 30–33 | birds, small waves, the torch goes out | `lake_dawn` at 6:30 |

One start holds four places at most: first the lake (`lake_day`, `lake_dawn`, `storm`, all spells), then Talos Plaza, the road, the Arena. The hall, the snow, the surf and the mountains need a second one.
