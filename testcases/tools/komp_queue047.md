# The runs of 0.4.7 in the game, one command

> **Created:** 2026-12-24 22:49 +03:00 Minsk · seat `game047` · **For:** the chat that drives the game after us, it needs nothing but this page
> **Parent:** the queue `.work/coord047/runs_047.md`, [plan 182](../../../OblivionRemastered/plans/182_komp047.md)
> **Status:** the camera row has run on a hidden desktop. Other rows have independent results. See [the camera evidence](../reports/2026-12-25_camera_wheel.md).
> **Outbound:** [the remote](komp-scene/REMOTE.md) · [the program](komp_queue047.py) · [its test](test_komp_queue047.py)

From the folder KUMM:

```
python -B -X utf8 testcases/tools/komp_queue047.py check          ten seconds, no game: is everything there
python -B -X utf8 testcases/tools/komp_queue047.py go q1          all rows, about 35 minutes by the estimates of the seats, on a hidden desktop
python -B -X utf8 testcases/tools/komp_queue047.py go q2 brew,camera
```

A prefix is used once. Start `go` in the background and read `.work/game047/<prefix>/summary.txt`, the whole output of a row lies beside it as `<row>.txt`.

**Before `go`:** a Full edition is installed, Nikolai's own build is one · nobody has the game open · main045l has said «0.4.6 вышла» · `game046l` has written «сдал» into `.work/team045c/ROSTER.md`. The program looks for that word, because both seats hold the lock under the name `kumm-mods045`. When that seat is closed without the word, ask the coordinator whose game it is and write the line then.

| Row | What | Green means | Where the result lies | For |
|---|---|---|---|---|
| `brew` | the first bottle, A3, A4, B3, B5, B6 | RESULT ALL PASS. Skill 50: 12 for 26 s, 164 s. Skill 100: 16 for 34 s, ten bottles, no point. The line `SEE B3` says whether a ring of Alchemy counts | `.work/brew201/runs` | alchemy, his page of questions |
| `icons` | the pictures of `.work/icons047/probe.json` | «model done N of N» | `.work/mods045/runs/<prefix>g/icons` | icons |
| `sex` | his picture or hers | three lines `view` | `.work/game047/<prefix>/sex.txt` | icons |
| `rows` | a thousand rows in the bag | «ROWS … done» | `.work/quality047/rows1000` | quality |
| `camera` | the camera on the wheel, K0 to K13 | RESULT PARTIAL names blocked checks. ALL PASS requires none | `.work/camera_recon/runs` | alchemy047 |
| `look` | four levers by eye, F1, F3, F6 to F8 | 12 steps of 12, 80 stills, then the sheets | `.work/sliders8/runs/<prefix>s`, `.work/game046l/<prefix>s` | graphics |

**The pictures,** word of `icons047b`: the plan has never run in the game, so read the first line `model` in `.work/game047/<prefix>/icons.txt`. An error there goes into the report with its text. The path of the run goes to `coord047`.

Green is what the stand says. The stills of `icons`, `camera` and `look` are looked at by eye afterwards, then the row in `runs_047.md` gets time, run and one line, and the numbers go to the one who asked.

A partial result releases the lock and returns 3. A failed check returns 1 and takes precedence over a partial result. A stopped queue returns 2 and keeps the lock. Look at the individual cases even when the script completed normally.

## Behind a STOP

The program ends nothing by force. Its last lines name the reason, the rows that have not run and what is open. The lock stays taken.
1. `<run>/exit.txt` says `exit 0` when the game left by itself, `<run>/verified.txt` that every save is back. Wait for the second one.
2. The game is open and dumb: end it by the number in `<run>/game.txt`, never by its name, wait for `verified.txt`, compare `actions.lua` with 5a74959b92d8, REMOTE.md.
3. «main.lua … is not back»: `python -B -X utf8 testcases/tools/komp_swap.py back .work/camera_recon/kept_main` with the game closed.
4. `node D:/work/ai_sandbox/_tools/machine-lock.mjs release --who kumm-mods045`, then `go` with a new prefix and the rows that are left.

## What it cannot do

- **The price of a frame.** A hidden desktop has none. It wants the game in front and Nikolai's word through the coordinator.
- **The probe of things,** rows 7 and 8 of the queue. The stand `komp-items/run.py` is not written. Agreed with `quality047b`, who owns `probe.cpp`: the stand lays the DLL into `OBSE/Plugins` and takes it out with its `.log` and `.cmd`, sends the orders as lines of `KompItems.cmd`, waits for the answers in `KompItems.log`. The probe of 24 December does for steps 1 to 3 of [the README](komp-items/README.md). 🔴 Step 7, `records`, is not run for now, his word of 22:53: the order puts the records into the list of the save, the chosen way does not, so the number would speak of something else. The new orders and a plugin `.esp` for `Content/Dev/ObvData/Data` and `Plugins.txt` are written by the next chat of that seat, block quality047b in STATUS.md. A run without the module fails when the sword is missing or doubled, when level or quality differ after the module is back, when the save does not load. An ordinary sword without the module is what is expected. No save of a session with `records` is kept.
- **F4,** the sharpness of the textures under every kind of scaling: `.work/game046l/scaling.py`, in the open game of `look`, never run.
- **The rest of candidate c3:** `bash .work/game046l/c3.sh <folder of c3> c3 3`, 50 minutes. It installs other editions, so Nikolai's build has to be installed again behind it. Whether it is still wanted after the release is for main045l to say.
- **The slowing of the shortcut wheel,** `feature/wheel-slowmotion`, asked for by main045l with cases of its own.
- It reads the programs of others and does not own them: `.work/graphics047/look.sh`, `.work/g46k/f.sh`, `four.py`, `plants.lua`, `fog.lua`, `.work/game046l/sheets.sh`, `sheets.py`, `.work/icons047/probe.json`, `.work/ft_camera_wheel`, `.work/ft_clothes_icons`. 🔴 None of these folders is cleaned before `look`, `icons`, `rows` and `camera` have run. After a change of `look.sh` or of the camera module run `check` again.

## What was checked without the game, 24 December 2026, 22:37 to 22:49

- `test_komp_queue047.py`, 16 cases: a red case goes on, and a game that falls, stands dumb, stays open, never begins or belongs to somebody else stops everything behind it. Four broken copies of the program are found, each with one of its questions taken out, `test_komp_queue047_broken.py`.
- `check`: numbers of the brew, 21 things and 45 views, a thousand kinds, the camera module in the installed `main.lua` with a sound syntax, 12 steps of `look.sh`, both pretended games. Its one red line was the game of `game046l`, open at that moment.
- Found on the way: the thousand rows end with an open chest, and `run.close()` asks for the menu of the hero alone, read in the code and not seen in the game, so they are the last of the three · `look.sh` goes on behind a fallen game and `f.sh` leaves out the lines `LIGHTS`, both are mended in the copy the program makes · `tasklist` needs eleven seconds to over a minute here, measured by `game046l`, the program reads the snapshot of Windows instead.
