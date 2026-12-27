# komp-film4 · the stage of the fourth film

> **Created:** 2026-12-27 11:47 +03:00 · the film chat, led by coordinator 19
> **Parent:** [plan 188](../../../../OblivionRemastered/plans/188_film_4_wow.md) · **Craft and staging:** [EPIC.md](../../../manuals/cinematography/EPIC.md) · **Before every shoot:** [SHOOT.md](../../../manuals/cinematography/SHOOT.md)
> **Status:** [TESTED: 27 December 2026 · runs f4a and f4b, 4K takes without a lost frame, slow motion, the wave of lamps, spells at their frames] Without the game: 36 cases in `test_stage.py`, `stage.py dry all`. `master.py` has made one Russian draft

| File | What it does |
|---|---|
| `shots.json` | the shot list: 26 shots and the title card, five launches and the journey into the game without the pack |
| `stage.py` | camera, hero and the speed of the world by the number of the frame. `dry`, `list` without the game. `probe`, `look`, `take` beside an open game |
| `bars.json`, `beats.py` | the bars of the theme and of the orchestral take, and how they were found |
| `animatic.py` | the rough cut from stand-ins or takes, and its sheet at the width of a phone |
| `places.py` | places, lamps, streets, halls, weathers, spells and the numbers of the captions, read from the plugins |
| `motion.py` | how a take moves: twelve frames over its length, twelve neighbours in a row, jerks and pops by their second. Run on every take before a word about it |
| `eye.py` | a free eye beside an open game: stills from any point, no travel. The first thing in a new place, straight down from 130 m |
| `people.py` | `put` places the `people` and the `things` of a shot, `back` brings everybody to his mark for the next take, the dead stand up, `gone` hides them [TESTED: 27 December 2026 · run f5c, fifteen people and a fire at the gate of Kvatch, take pG_01. Nobody had died, so the standing up is open] |
| `mages.py` | three mages of the Arena mod in black hoods: `put`, `stand`, `fight`, `calm`, `where` |
| `master.py` | the film in 4K at 60 frames a second, both languages, from accepted takes alone, `missing` names the holes |
| `sight.py` | what a camera could see of the road lanterns and the Tower over the bare land, by numbers and without the game. It found the hill and the road of the third window |
| `mix.py` | the sound of the game from the archives of the installed game, [SOUND.md](SOUND.md) |
| `weigh.py` | how dark a frame is, how much of it is bright, warm or cold, and where the light lies. For a still beside its reference frame |
| `test_stage.py` | the tests. The Lua of a take runs in Lua 5.4 against stand-ins of the engine |

**The keys of a shot since the long views, 27 December 2026.** `seconds: [begin, length]` in place of bars · camera `pan`: `eyes` from and to, `bend`, `yaw`, `pitch`, `fov`, even speed, refused over 2.8 % of the width a second · `alive`: the minds of all go on, so many seconds before the first frame · `aurora` and `moon` as in plan 95 · `march` with `path`: `[1, "path", 0.4, [[x, y], ...]]`, a person walks by his own legs, where he really was stands in `track_<take>_people.txt` [NOT-TESTED in the game]. `FILM_SMALL=1080` before `take` writes a trial take, without it 4K. A second of film takes 17 s to shoot, measured on 660 frames.

**The keys of a fight and of the sky, 27 December 2026.** Seen in the game, run f5c: `settle`, `things`, `held` with `say`, `off`, `focus`, the hands that go down, `alone`. Run f5e: `arm`, `strike`, `face` work, the blade reaches a foe at 154 units and not at 224. `gaze` turns the body and leaves the eyes, the eyes move by the key `eyes` and `.work/film4/kit/face.py`, seen as stills, never as a take. Not yet: `without`, `march` with `path`. The death of a foe out of FightersGuildInfinitum.esp opens a quest window, the world freezes and `open_world` ends the take with an error: the window is `WBP_ModernMenu_QuestSkillPopup_C`, `.work/film4/kit/quest.py` presses «Продолжить» in it. Foes of the game itself carry no script, 00000FE2 the xivilai and 0003F14B the minotaur have the same models, and no weapon: `give` them one. `people` of a shot: `base` is a number of Oblivion.esm or `["plugin.esp", number inside it]`, `at`, `yaw`, `give`, `held` until a line of `say` lets him go · `things`: `base` and `at`, a fire on a wall · `hero.arm`: the forms of his weapon, he draws it before the take and puts it away for the next view without `arm` · `hero.strike`: the parts of the shot at which the key of the blow goes down, none at a dead foe · `hero.face`: the number of the person he keeps his eyes on · `hero.off`: clothes that come off for this view alone · `hero.gaze`: `[[part, degrees up, degrees to the right], ...]`, his look between them · `without`: a word, things with it in the name of their class are hidden, `butterfly` at the pier · `settle`: the pace of the clock while a storm comes · `focus`: metres to the sharp plane and the f-stop. A take of a shot with `people` prints `DEATHS`, the frame at which each of them died. Two views in one place under the same hour and weather wait for the sky once. Marks more than 60 m apart cost a journey, about a minute.

Order of a shoot: the yes of the coordinator, the lock, `node tools/hooks/film-manual.mjs --read <digest>`, `stage.py dry <shot>`, then beside the open game `look`, and `take` when the angle is chosen.
Video goes to `F:/ai_sandbox/KUMM_TEMP/film4` alone. A take is not begun while the rays of the water are off.
