# KUMM — Current Status

## 23 December 2026 · the main agent since 11:47, session cf1bf3 · resume here first

[OWNER] 23 December 2026 11:47 Minsk · «ТЫ ГЛАВНЫЙ АГЕНТ - КООРДИНАТОР сборки Krinik Oblivion» · 11:48 «движемся к релизу лаунчера 0.5.2» · 11:49 «так же движемся к релизу сборки 0.4.3» · «Руководство пользователя 0.4.3 уже можно готовить и зашивать его в лаунчер 0.5.2» · 11:50 «Главная фича - русская озвучка. что успеем еще сделать - тоже войдет в 0.4.3».

- [x] ✅ **1. Launcher 0.5.2 is released,** 23 December 12:21, [launcher-v0.5.2](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.2), the guide of 0.4.3 inside, public `main` f921db4, [plan](plans/launcher052_disk_space.md), [runs](testcases/reports/2026-12-23_launcher052.md). It lies in his game, his shortcut names 0.5.2.
- [ ] 🎯 **2. Pack 0.4.3 now.** The voices are the main feature, whatever else is finished and proven by then goes in too. Done today: P2, V6, bug 202 does not hold it. Open: P3 (too little space), V8 (the sound of the intro film, `.work/komp043/film.py` found neither the Russian nor the English sound in the recording), his approval of the contents and of the [notes](.work/ft_build43/github/docs/releases/0.4.3.ru.md). README, both pages and the common page of the release are made, local branch `0.4.3-build` of the public repository, 9f4a09b, not pushed, every linked file exists. When a work joins, change the guide, the README and the three pages together. Reported to LTSharpe, [issue 125](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/125).
- The seat on the board is `release043`. The row `coordinator` belongs to the closed chat 5e55c007, only that session can free it. Both helpers know the new main agent.
- [ ] **Disk D,** [OWNER] 12:25 to 12:26 Minsk · «ты мусор за собой удаляешь, как велит канон проекта?» · «не засираешь диск D и C ?». 18.6 GB of today are gone. About 56 GB of closed works wait for his word, he was asked: without saves `komp041/_work/full03` and `stage1`, `ft_042_delivery` (keep `download/KrinikOblivionLauncher_0.5.1.exe`), `effect263`, `magic041`, `launcher_release050`, `tmp/tmpe_01yics` · with copies of his saves `komp112`, `komp042/_work`, `island143`, `perf201` · merged and pushed worktrees `ft_042_graphics`, `ft_042_fonts`, `ft_ru_texts`, `ft_voices43`, `ft_soul_gems`. Stay: `voice_lipsync`, `komp_research` (film 3), `komp041/_work/full05` (update test), `launcher052` until the launcher tests of the seat water are through.
- The game holds the published 0.4.2 again since 12:20. The turn in the game: water since 12:23, then the altar of the soul gems, then combat, whose seat is free.

The next section is the state this began with. It holds where nothing here replaces it.

## 23 December 2026 · handover of the seat combat, session 0774a9, closed at the owner's word

[OWNER] 23 December 2026 11:51 Minsk · «закрывай твой чат»

- [x] **Bug 202:** 10 of 10 loads of the pack with the voices reached the world, 11:37 to 11:56, the least memory Windows had left was 0.27 to 0.52 GB, no fault of the driver, no window. [Report](testcases/reports/2026-12-23_komp202_loads.md), [bug](bugs/202_komp_load_hang.md). One hang in 17 loads, cause not proven, nothing points at the voices. The main agent decides whether it still holds 0.4.3. The [draft for LTSharpe](bugs/202_ltsharpe_issue_draft.md) is complete, **not sent, it waits for Nikolai's word.**
- [ ] 🎯 **Combat goes on in a new chat, nothing of the new cases has run in the game.** When the turn comes, 0.4.2 installed, from KUMM, one command after the other: `python -B -X utf8 testcases/tools/komp-combat/run.py go c6 .work/combat_src/run3 beast spells tools posture rat message again cost` · `… run.py control c6off .work/combat_src/run3 plain cost arrows_of_the_body` · `… run.py english c6en .work/combat_src/run3 message`. The runner takes the lock kumm-combat itself, reports a step that breaks and goes on. A broken step can be a silent remote, EXP-0763: play the rest again under a new run name. Cases C4, C6 to C13, C15, C16, C18, K1 in [TC_komp_combat](testcases/TC_komp_combat.md).
- [ ] **After the rat:** `python -X utf8 testcases/tools/komp-combat/stealth_page.py D:/work/ai_sandbox/OblivionRemastered/releases/0.5.0/comparison/stealth .work/combat_src/runs/c6/rat.json` puts the measured marks on the page Nikolai asked for at 11:21. He has the page without them. Tell him the measured distances.
- [ ] **Then the merge of combat:** a row in `tools/pack050/build.py` as soon as `feature/soul-wear` has brought the third argument `read`, dossiers 2745, 4498, 1921, bug 255, credits and guide.
- [ ] **Difficulty, marks, camera:** first runs, commands in the section of 23 December below. The branches hold `0.5.0` and are pushed. The offline tests of combat and difficulty pass, those of the camera and the marks were not run after the merge.
- KNOWLEDGE: shaders, the garbage collector and the end of a load, values of light and sight, all on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · the stealth numbers in metres in `plans/NEW_combat_mods.md` of `feature/combat-mods` · EXP-0761 · the newest LTSharpe is 2.0.2 and the newest UORP 1.0.9, both are in the pack, looked up on 23 December 11:50.
- Kept on disk: `.work/hang_0835` (14 MB) until bug 202 is closed, `.work/combat_src`, `.work/ft_combat_mods`, `ft_difficulty_scale`, `ft_camera_wheel`, `ft_ssr_marks`.

## 23 December 2026 · handover of session 39679f, the main agent

[OWNER] 10:24 Minsk · «Да, добавляем настройки.» (rays for the water) · «А что нужно в лаунчере доработать? Давай сделаем доработку.» · 10:55 «я поднял помощников, чтобы они разрабатывали сборку» · 11:17 «плжалуйста, работаем над лаунчером 0.5.2. Совершенствуем его код.» [Interview 060](interviews/interview_060_komp_water_and_043.md) is closed.

- [ ] 🎯 **1. Launcher 0.5.2 is finished and waits for his word to publish.** Final build 218794081deb91b0, `.work/launcher_release052/release`, Defender clean. Reviewed, corrected, every suite and the real update pass on it, [report](testcases/reports/2026-12-23_launcher052.md), section 8, [plan](plans/launcher052_disk_space.md). Branch `release/launcher-0.5.2`, folder `.work/launcher052`, local commits up to f2abfc0. **Then:** show him `docs/releases/launcher-0.5.2.ru.md` if he has not read it, push the branch into public `main`, tag `launcher-v0.5.2`, release with latest=false and the one EXE, checks by the [checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска) and `.work/launcher_release052/check.py`, model [0.5.1](testcases/reports/2026-12-22_launcher051.md). His shortcut on the desktop still names 0.5.0, the name without a number waits for his word, [backlog](plans/launcher050_backlog.md).
- [ ] **2. Pack 0.4.3 with the voices, after the launcher,** [epic 175](../OblivionRemastered/plans/175_EPIC_komp043.md). Candidate `.work/ft_build43/_work/cand5`, 047976315d53, equal to the tested cand4 but for `voiceAuthors`. Staged as a release in `.work/d43v`, links only. Notes in his words, local branch `0.4.3-build` of the public repository, ce43f51: 43,629 lines were English, 43,271 are Russian now, 15 GB of free space, «Русская (GarikGrea)». **Holds it:** bug 202, seat combat, ten loads on the pack with the voices since 11:37, then he puts 0.4.2 back from `.work/komp043/back274`. Bug 274 is answered, [run](testcases/reports/2026-12-23_komp043_skip274.md). Also open: P2, P3, the film's sound, Sheogorath, his approval, see the next section.
- [ ] **3. The hang of 08:35, [bug 202](bugs/202_komp_load_hang.md):** a crash inside the NVIDIA driver, a hidden message about memory, the load waits for ever. A draft for LTSharpe, `bugs/202_ltsharpe_issue_draft.md`, goes to Nikolai first, he said at 11:09 «мод может быть и не виноват, но LTSharpe тот - что может быть заинтересован в починке таких косяков игры». A second page file only if the series shows that memory is the cause, he was told so at 11:16. Driver 621.40 stays, 621.47 has reports of crashes in Unreal Engine 5.
- [ ] **4. Soul gems,** `feature/soul-wear`: «Заряд: 450/1600» and the wear at the altar are seen in the game, [run](testcases/reports/2026-12-23_komp_soul_sentence.md). Left: 0.3.1 shows the charge in the list of the altar, 5a7e401, tested without the game. `testcases/tools/komp-souls/sentence.py start <run> .work/ft_soul_wear/_work/dll31 .work/pack050/base042/Krinik_Oblivion_Mod_Pack_0_4_2 .work/ft_soul_wear` with 0.4.2 installed, `wear.py <run folder> ready`, `fill 3`, then the altar 0001DFD8 by mouse, points in `.work/tmp/altar3.py`. Then the merge into `0.5.0`.
- [x] ✅ **Only launcher 0.5.2 is left on GitHub.** [OWNER] 23 December 2026 12:23 Minsk · «давай прочие релизы лаунчера удалим» · «отсавим 0.5.2». The releases 0.4.0, 0.4.1, 0.5.0 and 0.5.1 are deleted since 12:28, their tags stay. The pages of packs 0.4.0 to 0.4.2, `docs/releases` and the three guides lead to 0.5.2, public main 079abd2, every link of the four pages answers. The older launchers still find 0.5.2, `komp165_handoff.py --published`. Copies of the four files and of all pages lie in `.work/launcher_old`, 80 MB, delete them when Nikolai has nothing against it.
- [ ] **The stand has to learn the new shortcut before the next game.** The desktop holds `Krinik Oblivion 0.5.2.lnk` now, `testcases/tools/komp_run.ps1` line 28 and `komp_switch.ps1` still name 0.5.0, so every run stops at the start. The water met it on 23 December 12:24, its files are out of the game again, 681 files agree.
- [ ] **5. Water by rays in the graphics menu,** seat water [2ffac8], `feature/water-rays` of both repositories, pushed. **The switch is written and checked without the game, it has never been in the game.** State and open steps on top of [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md), [cases W1 to W13](testcases/TC_komp_water_rays.md). Next, when the coordinator gives the game with 0.4.2 installed: lock `kumm-water`, then from KUMM `python -B -X utf8 testcases/tools/komp-water/slot.py w1 begin`, `open`, `on`, `off`, each read before the next, at the end `testcases/tools/komp-water/menu.py stop w1`. In the same game the snow mountains: `rays.py .work/water_menu/runs/w1 look mountains 1300,1100,1100,420 stock land farworld farworld300 long wide`, and the four frames for the mockup of [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md): `.work/m166/shots.py`, `sheet.py`. Off by default, SSR off while it is on. Page `rays23_3` is open at his place, no word on it yet.
- [ ] **6. Combat, then difficulty, marks, camera,** seat combat, after bug 202. The main agent merges after their reports.
- [ ] **7. His own game faster.** [OWNER] 10:47 Minsk · «а ты сможешь потом мне настройки графики оптимизировать? чтобы FPS поднять немного в моей копии игры?» After the releases. Keep a copy of his settings, measure the price of every setting at two or three places, lower what costs much and is hardly seen, show pairs, he decides.
- [ ] **8. Plates behind the names in dialogues.** Better Dialogue Menu, 3289, [candidate](ideas/oblivion/nexus-3289.md), recommended to him at 11:25.
- **The team:** seats water [f2641c] and combat [0774a9] take their tasks from the main agent, their rows on the board are true. The main agent sits as `release043`, the seat `coordinator` is held by a closed chat. The next main agent writes to both first.
- **Kept on disk:** `.work/d43v`, `.work/pack050/base042` (the complete 0.4.2 for the composer tests), `cand4`, `cand5`, all links · `.work/launcher052`, `.work/launcher_release052` · `.work/review052`, the scripts of the independent reviewer, the automatic check refused their deletion, small · `.work/combat_src/runs` until the combat cases, `.work/komp043` until 0.4.3 is out. D had 33 GB free at 11:37, look before a large stand.
- KNOWLEDGE: hard links and renames in the launcher, the report above, and EXP-0762 · the memory Windows can hand out, machine table in the house rules reference · the list of the altar, research 200 of `feature/soul-wear` · the launcher tests take their sources from `testcases/tools/komp_launcher_tree.py`.
- **Not done in this closing:** a separate judge pass. The batch had its independent reviewer, the corrections were verified by the author.

## 23 December 2026 · the works and their state

[OWNER] 22 December 23:41 Minsk to the coordinator · «0.4.3 будет посвящена русской локализации + то, что еще успеем сделать» · 23:34 «Приоритеты: русская озвучка, боевой мод и камни душ, отражения на воде». [Handover of session 2beffd and the table of the night](PROJECT_HISTORY.md#23-december-2026--the-handover-of-session-2beffd-and-of-the-seat-ssr_marks-moved-by-the-coordinator-1b5a33).

- **0.4.3:** T1 to T11, V1, V4, V5, V7, V10, P1, P4 and P5 pass, V2, V3, V6 and V9 in part, V8 and V11 are open, [cases](testcases/TC_komp043.md), [epic 175](../OblivionRemastered/plans/175_EPIC_komp043.md). On 23 December 08:17 the prison scene spoke Russian from the first taunt to the secret door with every line whole, [run](testcases/reports/2026-12-23_komp043_prison.md). The update by the players' launcher holds, broken off too, [run](testcases/reports/2026-12-23_komp043_delivery.md). Both candidates are `.work/ft_build43/_work/cand3` without and `cand4` with the voices. **Open:** P2 (removal, on a copy by `--clean-voice`, command in the case file) · P3 (too little space) · the sound of the film (V8), `.work/komp043/prison_0802/movie.wav` · Sheogorath in his palace · a line that the author's archives really cut · the public notes, local branch `0.4.3-build`, d2c2fbe, not pushed. The release waits for Nikolai's words, see the run block.
- [x] ✅ **A player who cuts a line short with E does not bring the game down,** 23 December 11:02 to 11:31, 55 lines of eleven people on the pack with the voices, the Emperor among them, [run](testcases/reports/2026-12-23_komp043_skip274.md), [bug 274](bugs/274_komp_voice_demo_crashes.md). The crash of 04:42:52 came from our own script. Not covered: a gamepad, an attack in the middle of a talk.
- [x] **A hang while loading, once, 23 December 08:35,** on the pack with the voices: ten counted loads went well after it, see the handover of the seat combat above.
- **Souls** are in `0.5.0`. Wear of gems, module 0.3.0, holds in the game, [run](testcases/reports/2026-12-23_komp_soul_wear.md) of 23 December 07:33: E1, E3, E4, E5, E7 pass, E9 too, the numbers survive a restart. Open: the sentence of the window («Заключена: 450/1600 душа», a line of the language tables), E6 at the altar, the row and the details of the inventory, then the merge.
- **Combat, the seat is free since 23 December 11:56,** then difficulty, the marks and the camera. The open cases are steps of `testcases/tools/komp-combat/more.py`: `run.py go c6 .work/combat_src/run3 beast spells tools posture rat message again cost`, then `run.py control c6off .work/combat_src/run3 plain cost arrows_of_the_body`, then `run.py english c6en .work/combat_src/run3 message`. None has run yet. All four branches hold `0.5.0`, the offline tests of combat and difficulty pass. Page about stealth for Nikolai: `../OblivionRemastered/releases/0.5.0/comparison/stealth/index.html`.
- **Combat** build 3: head shots 40 of 40, from hiding the head takes twice the body and the sneak bonus holds, a hidden spell x2.5 and x3, arrows stay in the head and every one reaches the pockets, [run c4](testcases/reports/2026-12-23_komp_combat_c4.md), 07:11 to 07:28. Open before the merge: C4, C6 to C13, the controls without the module, listed in the verdict of the report. Nobody holds the seat.
- **Water by rays,** the coordinator, [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md).
- **Difficulty, the marks on the hero, the camera on the wheel** wait for their first game. Marks: the two commands `komp-marks/run.py` in plan 143, `feature/ssr-marks` needs `KrinikHeroMarks.lua` in the build step. Camera: one command in `plans/NEW_camera_wheel.md` of `feature/camera-wheel`, Nikolai turns the wheel himself before the merge.
- [ ] **Merges into 0.5.0** wait for reports. Every branch still open takes `0.5.0` once more, then a row in `tools/pack050/build.py`.
- Keep for 0.4.3: `.work/ft_build43`, `.work/voice_lipsync/full/pack`, `full/archives`, `files` and `src`, `.work/komp043/v1`, `v1b` and `prison_0802` until Nikolai has listened.
- [ ] The originals of the four saves of Криник that were repaired in [bug 276](bugs/276_DONE_komp_unconscious_creatures.md) lie in `.work/save276/original`. Delete them when he has played on.
- Kept on disk for their works: `.work/ssr267/far2` (1.1 GB) until its pictures are judged, `.work/ssr_marks/lip`, `.work/voice_lipsync`, `.work/ft_*`.

## 22 December 2026 · 22:00 Minsk · pack 0.4.2 is released

[OWNER] 22 December 2026 20:45 Minsk · «ты главный агент, в помощь в фоне будет работать ещё несколько» · 21:26 «Релиз делаем» · 21:58 «и пора закрывать чат, в новом чате продолжим разрабатывать сборку».

- [ ] **Issue 4** waits for the player's answer to the owner's reply. A Russian hero name and a loading save close it, [bug 205](bugs/205_komp_load_1509.md).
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
