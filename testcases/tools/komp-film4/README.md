# komp-film4 · the stage of the fourth film

> **Created:** 2026-12-27 11:47 +03:00 · the film chat, led by coordinator 19
> **Parent:** [plan 188](../../../../OblivionRemastered/plans/188_film_4_wow.md) · **Craft and staging:** [EPIC.md](../../../manuals/cinematography/EPIC.md) · **Before every shoot:** [SHOOT.md](../../../manuals/cinematography/SHOOT.md)
> **Status:** [NOT-TESTED] in the game. Tested without it: 16 cases in `test_stage.py`, `stage.py dry all`

| File | What it does |
|---|---|
| `shots.json` | the shot list: 26 shots and the title card, five launches and the journey into the game without the pack |
| `stage.py` | camera, hero and the speed of the world by the number of the frame. `dry`, `list` without the game. `probe`, `look`, `take` beside an open game |
| `bars.json`, `beats.py` | the bars of the theme and of the orchestral take, and how they were found |
| `animatic.py` | the rough cut from stand-ins or takes, and its sheet at the width of a phone |
| `places.py` | places, lamps, streets, halls, weathers, spells and the numbers of the captions, read from the plugins |
| `weigh.py` | how dark a frame is, how much of it is bright, warm or cold, and where the light lies. For a still beside its reference frame |
| `test_stage.py` | the tests. The Lua of a take runs in Lua 5.4 against stand-ins of the engine |

Order of a shoot: the yes of the coordinator, the lock, `node tools/hooks/film-manual.mjs --read <digest>`, `stage.py dry <shot>`, then beside the open game `look`, and `take` when the angle is chosen.
Video goes to `F:/ai_sandbox/KUMM_TEMP/film4` alone. A take is not begun while the rays of the water are off.
