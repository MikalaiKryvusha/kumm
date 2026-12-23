# KUMM — Current Status

<!-- main043 -->
## 23 December 2026, 19:06 · pack 0.4.4 is next · read this first

**The coordinator of 23 December, session a5aa1e2c, seat `main043c`, is closed at 19:06.** Released that evening on his word: pack 0.4.3 at 17:46, launcher 0.5.4 at 18:41, both «Latest» and links checked. His game holds Full RU 0.4.3 with the far water, recipe 15c7db41fb36, `.work/own043/Krinik_Oblivion_Mod_Pack_0_4_3`. LTSharpe has the hang record and two clean dumps, watch [his issue 125](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/125). `0.5.0` stands at d250c66 private and 2b8344a public, both editions go in step there. Point 1 below is the first thing.

- [ ] 🎯 **1. Pack 0.4.4: the Russian names come into Fixed, then publish.** The word to publish is given, 18:57 «да 0.4.4 релизим», and at 19:03 the contents grew: [OWNER] 23 December 2026 19:03 Minsk, to my question «Добавляем мод русских имён в «Исправленную ваниль» следующим выпуском?», typed in the English layout · «lj,fdkztv ctqxfc», that is «добавляем сейчас». So candidate 4, 80bdfa39ad6f, is NOT published. [Bug 205](bugs/205_komp_load_1509.md), section «Fixed Vanilla», has the facts and the design.
  1. Module: the native half of KrinikOblivionRussianNames becomes a library that its own `main.lua` loads through UE4SS, as `KrinikCast.dll` does it, one file for both editions. OBSE stays out of Fixed. Branch `0.4.4-fixed-ru`, folder `.work/ft_fixed_ru`, private 1a8eac2, public 28108c5, public `main` 69f8082 is inside.
  2. `tools/pack044/build.py`: `belongs` brings the module into Fixed once Fixed has one of its files, both languages. Its tests, then candidate 5.
  3. Game, both editions: a hero «Криник», an autosave and a named save load, [report 205](testcases/reports/2026-12-22_komp_names205.md) has the cases. Fixed RU and EN start, the menu says 0.4.4.
  4. Notes of 0.4.4 in both languages, one line, the guide if it names the fix. Stage 5 with `komp042_stage.py`, four updates by the public launcher 0.5.4 (`.work/fixed044/launcher.txt` holds those of candidate 4: Fixed RU, Fixed EN and Full RU from 0.4.3 PASS by hash, and Fixed RU from 0.4.0 PASS at 19:09 with the real load of 11.47 GB, `launcher2.txt`. The red of 19:05 was the stand, it drops the largest file on purpose and had a second try for Full only). The lock kumm-fixed is free.
  5. Draft v0.4.4 on GitHub: helper6 started the upload of stage 4 at 18:58, process 34980, no file was complete at 19:06, the large files stay the same. `python -B -X utf8 testcases/tools/komp043_publish.py 0.4.4 sync <stage 5>` brings it to the new state, a broken upload goes on where it stopped. Nobody watches it since 19:42, the coordinator has it. 6 of 71 files at 19:41, 2.3 MB/s, the end about 20:25. Stage 5 differs from stage 4 in 7 small files, 8 MB, so the running upload is not stopped, `sync` of the last stage follows it. For the four updates of the last candidate: `bash .work/helper7/launcher.sh <stage number> fixed,ru,0.4.3,12500000000 fixed,en,0.4.3,60000000 full,ru,0.4.3,20000000 fixed,ru,0.4.0,12500000000`, nobody switches the installed game meanwhile, the stand copies from it.
  5a. 🔴 **Two corrections from Nikolai to the draft, before publishing.** [OWNER] 23 December 2026 19:45 Minsk · «переписать релизноутсы, чтобы EN был не отдельным айлом, а в том же релизноутсе» · «мы не делаем отдельными файлами» · 19:46 «и тут анимация не работает». One file `0.4.4.md`, no `0.4.4.ru.md` and `0.4.4.en.md`, buttons and README to its sections. The animation by the tag v0.4.3, v0.4.4 answers 404 until the release. The list of places went to the coordinator at 19:47, he owns the files.
  6. Tell Nikolai in one line what came in and publish, the order as for 0.4.3: tag v0.4.4 and `main` in both repositories with `git push --atomic origin HEAD:main v0.4.4`, `komp043_publish.py 0.4.4 publish <stage 5>`, `komp042_github.py <stage 5> public v0.4.4`, the page and both README buttons by eye.
  7. `0.5.0` takes both `main`, the digest joins `BASES` in `tools/pack050/build.py`, its 15 tests, the output read before the commit.
  8. His own game: 0.4.4 with the far water, `ft_water_rays/tools/pack050/build.py <pack of stage 5> D:/Games/Oblivion/Oblivion_Remastered <new folder> --only water --base <digest> --keep-release`, `komp_switch.ps1 -Expect 15c7db41fb36`, a start, the menu says 0.4.4.
- [x] ✅ **2. Candidate 4 of 0.4.4, 80bdfa39ad6f, everything but the Russian names,** seat helper6, session 14f6df22, closed 23 December. His words in [bug 279](bugs/279_komp_fixed_ru_voices.md), [run](testcases/reports/2026-12-23_komp044_fixed.md): Fixed RU and EN pass in the game, four updates pass. For candidate 5: texts come from `.work/pages044/pages.py`, its line «Правила игры и состав модов … прежние» becomes wrong with the new module, `bash .work/pages044/cand.sh 5` builds and stages, `.work/fixed044/launcher.sh` updates (its stage folder stands at the top), `testcases/tools/komp_perffix_latest.py <pack>` before the build. In Fixed the hero of a new game has to be turned to the grate, Enter chooses an answer, `.work/fixed044/nudge.py` presses keys without the remote. `komp_restore.py` refuses the way from Fixed to his own pack, `.work/fixed044/back.sh` goes by way of Full.
KNOWLEDGE: bug 205 lives in Fixed and the traps of the stand in that run · limits and fee of both altars in `researches/NEW_magic_altars.md` of `feature/magic-altars` · house rules 46h and 46i · EXP-0786, EXP-0787.
- [x] ✅ **Launcher 0.5.4 and pack 0.4.4 stand in his game.** [OWNER] 23 December 2026 19:20 Minsk · «а мне последний лаунчре и последнюю сборку локально поставили?» The launcher since 19:23, his desktop shortcut leads to it. Full RU 0.4.4 with the far water since 20:08, recipe aed5d8c2eebe, `.work/own044/Krinik_Oblivion_Mod_Pack_0_4_4`, 765 files by hash, his quicksave at the lake loads.
- [ ] ❓ Four states of the weather in the launcher, no answer yet, [idea 38](ideas/oblivion/38_launcher_snow.md).
- [ ] 🎯 **Altars by the Intelligence, soul gems and the generator, handed over by the seat helper7,** closed on 23 December 19:45 by his word. [OWNER] 23 December 2026 19:26 Minsk · «может ты надгенератором NPC работай и над камнями душ и зачарованием» · 19:42 «закрывай чат свой, коардинатор будет работать один».
  1. **Altars, written, never in the game.** KrinikOblivionMagicAltars 0.1.0, `feature/magic-altars`: the sliders of a spell and the fee of both altars, `researches/NEW_magic_altars.md`. KrinikOblivionSmartSoulGems 0.5.0, `feature/soul-wear`: the limit of an enchantment by charge and Intelligence. Both pass on the game's own code. **Next:** one run in Full after 0.4.4, [cases B1 to B9](testcases/TC_komp_altars.md) with E10 to E13 of [the gems](testcases/TC_komp_souls101.md), then the row `altars` in `tools/pack050/build.py` and the merges.
  2. Build: `python -B -X utf8 tools/pack050/plugin.py KrinikOblivionMagicAltars <game root> <folder>`, gems with `souls.py`. The game root needs `OBSE/Plugins/versionlib-1-512-105-0.bin`, Fixed Vanilla does not have it: put the exe and the library of a stage (asset 15ed36e9c64310c8) into a folder of your own.
  3. **Generator:** the two ready commands below stay the next step. ❓ Which people get a level of their own, [interview 061](interviews/interview_061_komp_people_altars_quality.md) Q1: he asked whether the game brings guards back, the answer (341 of 390 places) and a table of all enemies went to him in the chat at 19:44, his decision is open.
  4. Open for the gems: the row and the details of the inventory. [OWNER] 17:54 Minsk, to helper6 · «и для алтарей зачанование не доделали и создание заклинаний».
- [ ] **Soul gems, a later pack.** [OWNER] 23 December 2026 16:07 Minsk, to helper3 · «Зачарование на алтаре переделываем. Она смотрит на заряд, который можем взять из каменя. 5 фиксированных размеров душ отменяем.» Limit = 400 × charge / 1600, [cases](testcases/TC_komp_souls101.md), section E. helper3 takes it after the release. The files that left `0.4.3-build` stand in its history before a015c67, `0.5.0` has its own.
- [ ] 🎯 **Compass, the first part of our module KrinikOblivionHUD.** [OWNER] 23 December 2026 19:01 Minsk · «компас идет в KrinikOblivionHUD». [OWNER] 23 December 2026 18:53 Minsk · «компас хочется чтобы ты через имейдж ген нраисовал по образцу оригинального.» · «Бумага более прозрачная, не такая яркая. А то, что в нем появляется - икогки врагов, перещер - без изменений». The plate comes out of an image generator after the game's own picture, dimmer and more see-through than the drawings A and B, letters, marks and icons stay. [OWNER] 18:59 Minsk, to the page with nine of them · «вариант 5 хороший. Но все сохрани три, пригодятся на выбор в будущем». **Done:** `tools/pack050/hud.py` in `feature/compass`, 9000a22, pushed, tobacco paper at 35 %, scale 0.82, letters and icons untouched, 4 tests offline. All three papers and the painted sheet lie in `tools/pack050/hud/compass`, `PAPER` and `OPACITY` choose. **Next:** one game when the lock is free, `python -B -X utf8 .work/hud_mods/hud_run.py go paper5`, about five minutes, pictures `.work/hud_mods/runs/paper5`, look at the letters, the marks and an enemy's icon, show him, then the row in `FEATURES`, notes `games/OblivionRemastered/mods/KrinikOblivionHUD.md` and the merge into `0.5.0`. His page: `../OblivionRemastered/releases/0.5.0/comparison/compass/index.html`.
- [ ] 🎯 **The hour on the screen, the second part of KrinikOblivionHUD,** after the release and the compass, [bug 181](bugs/181_komp_clock_widget.md). [OWNER] 23 December 2026 20:15 Minsk · «мод времени получится сделать заодно?» · 20:16 «навай попробуем над компасом. свой мод»
- [ ] **Creatures for 0.5.0:** helper4 left two ready commands, see the section of the creature generation below and `feature/creature-generator`.
- [ ] **Disk:** `.work/ft_build43`, `.work/stage11` and `.work/voice_lipsync/full` stay until 0.4.4 is composed. Then they go, with `.work/review043`, `.work/combat_src/runs`, `.work/dialog_name`.

- [ ] **Leftovers of mine:** `.work/compass/out/A` and `B`, two trial archives of 100 KB, the safety check stopped their removal, Nikolai knows. `.work/launcher054` holds the single commits of 0.5.4, local on purpose, the public history has one commit so that the surprise is kept.
- **Voice:** the project is named «Кей Ю Эм Эм», never «Кумм», [OWNER] 18:55 Minsk · «ты опять неправильно себя называешь. Кумм». The guard refuses the word now.

KNOWLEDGE: how the compass of the game is drawn, [notes](ideas/oblivion/hud_compass_and_names.md) · pictures by `codex exec -i`, the same notes · one picture for a mechanic, footage during development, no T-poses, in the [release checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска) · a value is proven where the game reads it, house rule 46f · EXP-0780 and 0782 to 0785 · `komp_switch.ps1` and `komp_run.ps1` take `-Beside <pid>` for a launcher window without effect · `qqq` through the remote hangs the game on closing, `quit` does not.
<!-- /main043 -->

<!-- helper5 -->
**From the seat helper5, closed on 23 December 17:52, now with helper6.** The launcher part is done, see the top.

- [ ] **The altar by the charge** is written, KrinikOblivionSmartSoulGems 0.4.0, `feature/soul-wear`, pushed. Green on the game's own code, `komp_souls101.py`. One run in the game after the release, E10 to E13 of [TC_komp_souls101](testcases/TC_komp_souls101.md), `MaxMagickaCost` of the page. Armour and jewellery follow the same line: Fortify Attribute +61 at 1600, +31 at 800, +6 at 150, before it was +61, +59, +57.
- [ ] Then: spell deletion by a button, the settings over the world.
- `testcases/tools/komp-souls/wear_mutants.py` waits for Nikolai's word, the reason is written nowhere · line 85 of `plans/NEW_combat_mods.md` in `feature/combat-mods` still takes 100 units for a metre, it is 70, helper4 owns it.
<!-- /helper5 -->

[The day of session 6533ebc5](PROJECT_HISTORY.md#23-december-2026--the-day-of-session-6533ebc5-and-the-blocks-of-its-helpers-moved-at-its-closing) and [the handovers of the sessions eb1c91 and cf1bf3 of 23 December](PROJECT_HISTORY.md#23-december-2026--the-handovers-of-the-sessions-eb1c91-and-cf1bf3-moved-at-the-close-of-session-ef0443) stand in the history.

## 23 December 2026 · the works and their state

[OWNER] 22 December 23:41 Minsk to the coordinator · «0.4.3 будет посвящена русской локализации + то, что еще успеем сделать» · 23:34 «Приоритеты: русская озвучка, боевой мод и камни душ, отражения на воде». [Handover of session 2beffd and the table of the night](PROJECT_HISTORY.md#23-december-2026--the-handover-of-session-2beffd-and-of-the-seat-ssr_marks-moved-by-the-coordinator-1b5a33).

- **Souls** are in `0.5.0`. Wear of gems, module 0.3.0, holds in the game, [run](testcases/reports/2026-12-23_komp_soul_wear.md) of 23 December 07:33: E1, E3, E4, E5, E7 pass, E9 too, the numbers survive a restart. Open: the sentence of the window («Заключена: 450/1600 душа», a line of the language tables), E6 at the altar, the row and the details of the inventory, then the merge.
- **Water by rays,** first point at the top, [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md).
- **Difficulty, the marks on the hero, the camera on the wheel** wait for their first game. Marks: the two commands `komp-marks/run.py` in plan 143, `feature/ssr-marks` needs `KrinikHeroMarks.lua` in the build step. Camera: one command in `plans/NEW_camera_wheel.md` of `feature/camera-wheel`, Nikolai turns the wheel himself before the merge.
- [ ] **Merges into 0.5.0** wait for reports. Every branch still open takes `0.5.0` once more, then a row in `tools/pack050/build.py`.
- Keep for 0.4.3: `.work/ft_build43`, `.work/voice_lipsync/full/pack`, `full/archives`, `files` and `src`, `.work/komp043/v1`, `v1b` and `prison_0802` until Nikolai has listened.
- [ ] The originals of the four saves of Криник that were repaired in [bug 276](bugs/276_DONE_komp_unconscious_creatures.md) lie in `.work/save276/original`. Delete them when he has played on.
- Kept on disk for their works: `.work/ssr267/far2` (1.1 GB) until its pictures are judged, `.work/ssr_marks/lip`, `.work/voice_lipsync`, `.work/ft_*`.

## 22 December 2026 · 22:00 Minsk · pack 0.4.2 is released

[OWNER] 22 December 2026 20:45 Minsk · «ты главный агент, в помощь в фоне будет работать ещё несколько» · 21:26 «Релиз делаем» · 21:58 «и пора закрывать чат, в новом чате продолжим разрабатывать сборку».

- [x] ✅ **Issue 4 is closed** on 23 December 19:50, the player had not answered. [OWNER] 23 December 2026 19:49 Minsk · «закрывай, даже если не ответил». The comment asks him to write again if the game still crashes. That his hero has a Russian name stays unconfirmed, [bug 205](bugs/205_komp_load_1509.md).
- [ ] **Gallery of the README.** Frames without the interface come from Delete, `testcases/tools/komp-hideui/gallery.py`. His rule of 21:25: wide open space, a street at an angle, from afar, [checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска). Good so far: Market District at night, `rel14/market0.webp` with the moon, and `hide1/d1.webp`, statue and crates by day, 1920 wide. Shoot the lake from his save, more of the Market District, then the page `gallery042.py`. He picks.
- [ ] **The first build of 0.5.0 gets its own composer** `tools/pack050/build.py` from the published 0.4.2, it does not exist yet. Decided on 22 December 22:30: its check compares EVERY added or changed file with the bytes its step produced from the sources, not a selection. The check of pack042 accepted swapped language tables, an emptied Lua module, a wrong DLL and lines missing in mods.txt. These four become its broken test packs. Reset can lose one own slider number. Both in [bug 272](bugs/272_DONE_komp_slider_defaults.md).
- [ ] Bug 264, a creature vanishing once under Soul Trap, was not reproduced with all our mods, [bug](bugs/264_komp_soul_trap_vanish.md).

KNOWLEDGE: layers of the interface and saved settings on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), EXP-0736 to 0738 and EXP-0741.

## 22 December 2026 · 18:08 · several agents work at the same time

[OWNER] 22 December 2026 18:07 Minsk · «я поднимать буду еще агентов в помощь, найдешь их, напишешь им сообщения, работайте совместно, делите работу, создавайте фича ветки».

- [ ] **A new helper starts here:** read [TEAM_CONSTITUTION.md](TEAM_CONSTITUTION.md) in full, look at the board with `node tools/team-board.mjs show`, pick a free work in [plan 173](../OblivionRemastered/plans/173_team050.md) and write to the coordinator, the seat `coordinator` on the board.

### Open works of 0.5.0, handed over by the coordinator

- **Order of the owner** (18:46, [constitution](TEAM_CONSTITUTION.md), section 5): every seat judges its own work, the branch is merged, who merged judges the upstream branch, one chief tests everything together.
- [ ] **Three works of 0.5.0 wait for one game window after 0.4.2.** Each command takes its own lock, starts the game, runs its cases and cleans up. In this order, from KUMM:
  1. Souls, two games: `python -X utf8 testcases/tools/komp-souls/souls.py go s2 .work/ft_soul_gems/_work/dll`. A3, the charge after a restart, decides about the design.
  2. Difficulty, one game: `python -X utf8 testcases/tools/komp-difficulty/run.py go d1 .work/ft_difficulty_scale`. It stays open for the menu, end with `run.py stop d1 .work/ft_difficulty_scale`.
  When a case fails the game stays open and the lock stays taken: look, then the runner's own `stop`.
  **State:** souls and combat have been in the game, difficulty has not, see the handover of the seat runs below.
- [ ] **Difficulty**, module KrinikOblivionDifficultySettings, branch `feature/difficulty-scale`, folder `.work/ft_difficulty_scale`. One slider −100 to 100, module, menu of both languages and build step are there, the step takes the foreign «Difficulty Slider Fixed» out of Full. Proven on the damage code of the game, never in the game. [Bug 191](bugs/191_komp_damage_scale.md), [cases](testcases/TC_komp_difficulty191.md).
- [ ] **Russian voices with lip sync, the FIRST work after the release of 0.4.2.** [OWNER] 22 December 2026 20:59 Minsk · «Так же важно с русской озвучкой разобраться. После релиза 0.4.2 - будет первым приоритетом попробовать ту озвучку с Плейграундн». Nikolai wants to see the talk with the Emperor in the prison with it and with ours. [Notes](ideas/oblivion/russian-voice-coverage.md). The seat `souls` runs the rest of the download in `.work/voice_lipsync` since 20:59, see `download.log`. If it stops, go on with `python -I -X utf8 get.py <id> <name> <sha256 or -> files` for the rest of `want.txt`, one at a time, it continues a partial file.
- [ ] **Water reflections:** the picture first, top of [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md).
- [ ] **Unanswered questions to Nikolai:** the line of the README about difficulty, now or with 0.5.0 · the version for the Russian voices, issue 5 · film the trail of the bow · does our combat module replace the three approved mods.

KNOWLEDGE (22 December, 18:50): the difficulty tables and the formula are in [bug 191](bugs/191_komp_damage_scale.md), the soul capture event in [plan 101](../OblivionRemastered/plans/101_smart_soul_gems.md), the camera lengths and the lessons of Conan in [plan 139](../OblivionRemastered/plans/139_EPIC_komp050.md), the voice pack in the notes above. EXP-0729 and EXP-0732.

## 21 December 2026 16:56 Minsk · resumed on 23 December · creature generation in Full 0.5.0

[OWNER] 23 December 2026 02:35 Minsk to the session f91bfc · «Было бы хорошо продолжить делать генератор NPC». The seat `creatures` works on it since then, without the game until the coordinator gives the turn. 02:41 · «Делать нативными средствами игры там, где можно - это верно».

- [ ] 🎯 **Next for the generator, both ready as one command, never in the game yet,** [cases 273 and 274](testcases/TC_komp_native273.md), after the release of 0.4.3. [OWNER] 23 December 2026 16:38 Minsk, to the session 744f959b · «Гоу, работаем, проси фичи у коардинатора» · «Генератор нпц там нас ждет».
  1. `python -B -X utf8 testcases/tools/komp-scene/actor272/run.py build`, `check`, then `go i1 goblins`: two goblins, level 9 and 37, born with a weapon, a shield and gold of their own, a cold start, their pockets.
  2. `go e1 encounter`: the hero comes to cell 9 7 and the game fills it itself, every head with its own level from the hero, every find with its level from the head, chosen by the game from its own list. No table of ours is needed for that, [plan](../OblivionRemastered/plans/140_epic139_phase1_birth.md), `plans/NEW_native_birth.md` of `feature/creature-generator`, 7e9f00c.
  3. Then the module itself in place of the probe, an independent judge for the moment before the base is written, the reset of a cell, people (NPC_).
  Lock `kumm-creatures`, about 20 minutes each. After a failed case: `run.py stop <run>a` or `b`, then the lock.
- [x] ✅ **The deciding run is through, 23 December 05:17 to 05:25, the way holds.** Two wolves of one species with levels 9 and 37, own numbers at the first reading, both back after a cold start, the wound too, no double. [Report](testcases/reports/2026-12-23_komp050_native272.md). Next: resolved items before the creature is visible, then a natural encounter. The seat creatures is asleep, its window can go on.
- [x] **State at 02:51: the way has changed.** The game has its own recipe for a creature with a personal record, CreateFullActorCopy. Design, evidence and what refutes it: `plans/NEW_native_birth.md` of `feature/creature-generator`, folder `.work/ft_creature_generator`. The custom constructor of design 135 is given up.
- [x] The run that decides, done: `python -B -X utf8 testcases/tools/komp-scene/actor272/run.py go n1`, lock `kumm-creatures`, 20 minutes, [cases](testcases/TC_komp_native272.md). The turn comes from the coordinator, after the cases of 0.4.3. After a failed case: `run.py stop n1a` or `n1b`, then the lock.
- [x] Items: a creature is the parent of its items, words of the owner of 02:57 to 03:09 in [GOAL.md](GOAL.md#generation-and-inheritance-in-krinik-oblivion) and [idea 37](ideas/oblivion/37_item_level_and_quality.md). In the module and checked without the game, `python -B -X utf8 testcases/tools/komp-scene/actor271/tests.py`. Open question to him: how far down the lower qualities go.
- [ ] After the run: items given by our manager at 6627FBA, the point of entry for groups at 693E83D, both in the plan.
- [x] Interrupted birth and retry on the [stand 270](testcases/reports/2026-12-23_komp050_actor270.md), 52 cases, ten broken versions seen. Never in the game.
- [x] The uncommitted generator edits of 15 December are kept in the private branch, 7d71fbd. They still lie in the shared folders too, the coordinator decides about them.

KNOWLEDGE: the game's own personal records and its temporary forms in `researches/132_birth_paths.md` of the branch · EXP-0755 · personal records on the game map · names inside the game file: `komp_exe_refs.py … text`.

[Owner direction](PROJECT_HISTORY.md#2026-12-21--return-to-mob-generation). Resume the private generator with its existing plan and a checklist. Keep prototype code out of public main.

- [ ] Read [phase 140](../OblivionRemastered/plans/140_epic139_phase1_birth.md), [contract 134](../OblivionRemastered/plans/134_birth_contract.md), [design 135](../OblivionRemastered/plans/135_birth_design.md), [bug 188](bugs/188_komp_creature_stats.md), the instance and birth-path notebooks and REMOTE.md. Check existing work and the active catalogue before changing anything.
- [ ] Reconcile the published 0.4.0 baseline from [268 and live 269](testcases/reports/2026-12-16_komp050_actor268.md) with the current 0.4.1 Full RU installation (28d6d47ad1a9, all 691 digests verified at handover). Use a disposable stand for offline cases. Follow house rule 47 on the real player path. Do not apply 0.4.0 pins or old save guards to the current game. Rebuild and replay the per-language catalog as described in 268 only after confirming its inputs.
- [ ] Prove ownership and safe destruction on interrupted registration, then retry with no duplicate. Deliver the computed per-life stats, spells and actual equipment before first visibility. Prove natural creation, unchanged existing lives, independent rolls, save and cold reload, death, respawn, quest exclusions and cost. Observe via the developer remote with a 30-second hold before movement or sampling.
- [ ] Track the outstanding Microsoft PDF request from [the 15:28 handover](PROJECT_HISTORY.md#21-december-2026-1528-minsk--first-steam-issue-1) separate, with submission ID and no email. Do not resubmit. At handover the inherited test ledger listed 91 entries. Run `node .kaif/hooks/test-after-code.mjs --status` for current scope. Reconcile with specific run reports before relying on them. No blanket waiver.

KNOWLEDGE: [Local KAIF scope](KAIF_FRAMEWORK.md#plans-and-checklists-in-kumm), [launcher release checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска), EXP-0719–0721. Upstream KAIF issue 244. Assistant work on the neighboring framework checkout was reverted and verified clean.

## Creature generation checklist

Use the parked creature checklist above. [Generation and inheritance](GOAL.md#generation-and-inheritance-in-krinik-oblivion) is the goal. The [runtime entry points](PROJECT_STRUCTURE_EXTERNAL_MAP.md#entry-points) link the notebook, creation paths, remote and tests.

- [Observation 269](testcases/reports/2026-12-16_komp050_actor268.md#игровой-запуск-269) used 0.4.0, not the current installation. The manager prepared inputs for 24 of 24 natural requests before construction. The visible imps remained level 3. No live assignment was attempted. Use the results only as a control.
- Prove single ownership in both engine registries after an interrupted add, repeated response and recycled RefID. Check lifetime identity through a cold reload. Do not ship late mutation, a hidden actor, or the observer. [Publication rehearsal](testcases/reports/2026-12-16_komp050_actor267.md).
- Resolve eligibility, the lich, NPC and scripted roles, competing gear, direct ACRE/ACHR, summons, resets and production randomness. Keep quest and story NPCs untouched. Check skills, spells, loot, combat, death and respawn. Measure handler cost separately from total frame time. [Earlier cases and paths](PROJECT_HISTORY.md#earlier-task-routes-in-december-2026).
- Preserve the owner's Q binding, saves and settings. Take a new backup for each guarded run. Scripts under .work/komp112 are spent snapshots. Require a fresh [ready signal](bugs/187_komp_benchmark_startup.md) and responsive window. Avoid [unbounded walks](bugs/180_komp_inventory_probe_hang.md), [direct quickload](bugs/186_komp_direct_quickload.md) and intentional crash reproduction. Use house rules 7, 11, 46–48 and 52. Recheck the installed receipt first. The comparison scripts for 0.4.0 cannot validate 0.4.1.
- Development is on branch `0.5.0` of both Oblivion repositories. Keep private pack data outside this repository. Historical run instructions in [previous handovers](PROJECT_HISTORY.md#earlier-handovers-through-21-december-2026) confer no current loop order.

## Where we are now

[Development checkpoints and graphics preferences](PROJECT_HISTORY.md#2026-12-21--local-development-installations-before-numeric-sliders). The current receipt supersedes the earlier pins below.

[Consolidation report](reports/2026_12_21_consolidation.md) · Local working state differs from HEAD. Preserve the existing changes in the Codex hooks, KAIF configuration, game work, test cases and records. Check the actual tree before any handoff or push.

[Krinik Oblivion · active](games/OblivionRemastered/GAME_STRUCTURE_EXTERNAL_MAP.md) · [Conan · parked](games/ConanExiles/STATUS.md) · [SvarogsDream · parked, do not raise](games/SvarogsDream/STATUS.md) · [Palworld](games/Palworld/STATUS.md) · [GTASanAndreas](games/GTASanAndreas/STATUS.md) · [MedievalDynasty](games/MedievalDynasty/STATUS.md) · [Mafia2](games/Mafia2/STATUS.md) · [Cyberpunk2077](games/Cyberpunk2077/STATUS.md) · [DungeonSiege2](games/DungeonSiege2/STATUS.md) · [FarCry3](games/FarCry3/STATUS.md) · [Vivisector](games/Vivisector/STATUS.md)

See [engine phases](MASTER_PLAN.md#from-here-to-there--the-phased-path) for the ongoing engine work. [Earlier state and closure debt](PROJECT_HISTORY.md#earlier-handovers-through-21-december-2026) includes the old install and outstanding cold-load check for the ruins slot.

## Full 0.5.0 plans

- [ ] Quality selectors of the graphics menu, a reversible Minimum for each group: [state and open step](PROJECT_HISTORY.md#22-december-2026--sections-moved-out-of-statusmd-at-the-close-of-session-fb0b67).
- [ ] [Soul accumulation in gems](../OblivionRemastered/plans/101_smart_soul_gems.md) · the owner called it important on 22 December 17:46. State and next steps are in the handover of the seat souls at the top.
- [ ] [Transparent settings over the world](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · on 22 December 17:42 the owner described the behavior: everything except the slider in use fades out while it is held, and for 3 s after a step. Not started. The mockup and the owner of the pause come first.

- [ ] [Full gameplay follow-up](bugs/255_komp_full_actions.md) · Restore the three approved combat mods to the test plan, the owner confirmed on 22 December 17:48 that they are important. Verify headshots and both stealth mods together. Review poison confirmation and [HUD time](bugs/181_komp_clock_widget.md). Do not reintroduce MoreQuickKeys.

- [ ] [Native four rings](plans/82_EPIC_native_four_rings.md). Replace Redux in Full. Preserve the two original slot IDs, rename the visible labels and add one slot per hand. Show the four equipped 3D models on separate fingers. Start with [native behavior](plans/83_epic82_phase1_native_slots.md). Keep fifth-ring refusal and test existing saves on copies.
- [ ] [Steam achievements](plans/komp050_achievements.md). Check whether automatic ring commands affect eligibility before adding a plugin. No change to the generator priority or Fixed Vanilla.

## Open bugs

- [FPS after visiting graphics options](bugs/256_komp_graphics_reapply.md) · Camera build 3 on development receipt dc44208c3700. Full RU with the native poison DLL, RussianNames and KrinikOblivionTweaks. The separate sprint archive conflicted with CenteredCamera and was removed. Use the live camera state. [Bow over water](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) takes priority over faint trails in future reflection checks.

- [Custom class names in Cyrillic](bugs/253_komp_class_name.md) · Development build 2 of KrinikOblivionRussianNames on Full RU. The local development catalogue and receipt now include the updated main.lua and version.json. Keep the local build record in .work/class253/build.json for the 0.5.0 assembly. The release ledger for 0.4.1 is unchanged. English Full has no Cyrillic menu fonts, decision of 22 December: the script leaves it and the game refuses Russian names itself. The step is commit 1f93fa6 in `feature/042-fonts` of the private pack, not connected to the build and not seen in the game.

- [Skill descriptions](bugs/254_komp_skill_descriptions.md) · Three XP plugins override 20 localized fields in Full RU. All corresponding translations are already installed. No skill plugin changes yet.
- [Developer remote](bugs/252_komp_remote_menu.md) · New boot 6b2942344a9f31f7 passed the live missing-widget and background dispatch check. [Protocol](testcases/tools/komp-scene/REMOTE.md#background-work-while-the-owner-plays). [Custom class names](bugs/253_komp_class_name.md) accepted Криник in Full RU.
- [Delete Spells confirmation in English](bugs/251_komp_delete_spells_ru.md) · Full RU 0.4.1, observed on 21 December. Left Shift + left click in Magic opens the dialog.

- [Actual damage scale](bugs/191_komp_damage_scale.md) · on 22 December 17:47 the owner replaced the nine steps with one smooth slider as in the 2006 game. The formula, the reason of the failed trials and the two damage functions are at the top of the bug. [Waterfront developer transfer](bugs/189_komp_waterfront_transfer.md) and [meadow after teleport](bugs/190_komp_meadow_return.md) are open with ordinary paths checked separately.

- [Creature generator](bugs/188_komp_creature_stats.md) · flat HP fixed in the finite build, per-instance SDK proof passed separately. The complete natural encounter path still blocks Full. [Failed developer-only modifier](bugs/192_komp_modifier_trial.md) excluded.

- [Launcher outline](bugs/208_komp_launcher_about_border.md) and [frame thickness](bugs/209_komp_launcher_frame_scale.md) have older deferred labels. [0.5.0 tests](testcases/reports/2026-12-21_launcher050_release.md) cover dismissal and six simulated scales. Preserve the distinction from a physical mixed-monitor transition and owner acceptance.
- 🔧 `bugs/14_pickcard_exact_name_pins_old_file.md` (fixed 2026-10-15, waits for a live `kumm check`) — `kumm check` holds on to an old file if the author once
  put the version into the file name (Bosses My New Besties, 02.10). A bug of the engine itself; the fix plan and the case are in the document.

## 🤖 Autonomous backlog pool (no human / no special hardware needed)

Consult the live task before starting any autonomous work. No loop is started by this list.

- [ ] After beta revisit [plan 78](plans/78_komp_kiss.md) on the installed build. Compare repeated manager work with the earlier [KISS findings](testcases/reports/komp040_kiss78.md).
- [ ] Keep the [logo approval sheet](plans/ui_approvals.md), [case L4](testcases/TC_komp_logo050.md) and [deferred health bars](ideas/oblivion/npc-health-occlusion.md) visible. Verify existing progress before resuming.
- [ ] Return to the [remaining world checks and film 3](PROJECT_HISTORY.md#earlier-task-routes-in-december-2026) only on their own task. The index includes Bruma, the meadow, level tests, weather, magic XP, mod reviews, UI and settings. Film 3 is paused. Preserve the approved cut and reference material.
- [ ] Translate older internal technical text to English when working on it. Preserve owner quotations and localized strings.

## ❓ Awaiting human review (interviews / homework)

- [Interview 055](interviews/interview_055_komp_visuals.md) · closed on 22 December. The date question concerned 0.4.0 and is obsolete, the time readout is in [bug 181](bugs/181_komp_clock_widget.md).
- Chameleon Q1 is recorded. Keep the [revised visual target](../OblivionRemastered/plans/104_after_review.md) separate from the [comparison](testcases/reports/2026-12-15_komp040_chameleon227.md).
- See [older owner items](PROJECT_HISTORY.md#backlog-context-before-consolidation) for prior disk and cleanup decisions. KOMP test authorization does not cover a live Nexus account.
- 🔴 **Do NOT run `Clear-Quarantine.ps1 -Stamp 2026-08-17_2335 -Execute`**: the quarantine holds the only
      copy of an Elden Ring save and the personal video `ref.mp4`.

## KAIF — feedback and tickets

- KAIF 2.11. [Installation record](reports/KAIF_UPDATES/KUMM_KAIF_2.11_UPDATE_REPORT.md). Keep [historical feedback](PROJECT_HISTORY.md#earlier-bug-and-framework-index) separate from current tasks. No local fix for upstream issue 238.
- Fifteen inherited attribution findings on older history and bugs 196/197 lack source quotations. Reconcile from original evidence. Do not waive or silently attribute them.
