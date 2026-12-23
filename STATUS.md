# KUMM — Current Status

<!-- main043 -->
## 23 December 2026 · session 6533ebc5, the main agent · read this first

[OWNER] 23 December 2026 Minsk, to this session · 15:59 «Приоритет один: ВЫПУСТИТЬ 0.4.3» · «Публикуй сборку и лаунчер только после моего слова» · 16:09 «давай камени в 0.4.3 не брать. я вижу, что алтарь сровно еще не доделан» · 16:11 «готовьте релиз 0.5.3 лаунчера с исправлением по юзер мануалу, и готовьте релиз 0.4.3 сборки». After the release his own game takes 0.4.3 with the far water, the menu has to say 0.4.3.

- [x] ✅ **Candidate 8, 7900973b02bc, 16:20,** `.work/ft_build43/_work/cand8`: voices, texts of both languages, Combat 4, Stealth 1, the difficulty slider, names in conversations without a plate. No soul gems. 18 of 18 tests of the composer. The command stands in `.work/dialog_name/cand8.txt` and in the history of session ef0443: `tools/pack043/build.py` with `--whistle --english --voices --native --scratch`.
- [x] ✅ **Names without a plate:** our `tools/pack043/dialogue_names.py`, two opacities in `WBP_ModernMenu_Dialog_Subtitle`, the frame `Border_0` and the image `Shadow`. No other archive of the pack holds the widget. Seen in the game at 17:10, Russian, by day, N1 and N4 of [TC_komp043](testcases/TC_komp043.md).
- [x] ✅ **The review,** [report](testcases/reports/2026-12-23_komp043_review.md): 1 is gone with the soul gems · 2 every page names launcher 0.5.3 · 3 one slider for both damages stands in the notes and the guide · 4 the tests of Combat and Stealth are in, 8d37ab7 · 7, 8 and 12 done too. Open: 5, an observer in the open, and 6, the old save.
- [x] ✅ **Too little space and Fixed RU** pass with launcher 0.5.3, [run](testcases/reports/2026-12-23_komp043_space.md). Both once more on candidate 8, helper3.
- [x] **Launcher 0.5.3,** branch `release/launcher-0.5.3`, `.work/launcher052`, f8fe218, local. It carries the guide without the soul gems and opens a copy of the guide a pack brings, so a viewer does not hold the file of the pack. G1 to G6 pass, G6 fails on the build before. Defender: clean on the build before the last. 🎯 After the last change of the guide: PDF, build, G1 to G6, Defender report into `docs/releases` of both trees.
- **All pages from one command:** `python -B -X utf8 .work/komp043/pages.py --render`. Texts live in `.work/komp043/feature_docs.py`. It fills the digest of the built launcher and takes the films that lie in `docs/releases/media/0.4.3`: dialogue_name.webp, head_shot.gif, hidden_attack.gif.
- [x] ✅ **The old save, point 6 of the review, passes on candidate 8,** 16:32 to 16:46, [run](testcases/reports/2026-12-23_komp043_old_save.md). A save of a clean 0.4.2, updated by launcher 0.5.3: all 27 records of the houses and the rings are there under their new numbers, the chest 4B0016FE is 4A0016FE now with the same two things, four rings on, the fifth refused. The game finds a record by the NAME of the plugin in the save. The empty chest of 16:40 was the stand, the console had put no sabre in. Candidate 8 stays installed. The way back to his 0.5.0: files of `.work/review043/switch042`, then `komp_restore.py` with `.work/review043/back_0dd0`, his settings in `.work/review043/owner_before`.
- [x] **The draft of the release:** `komp043_publish.py 0.4.3 sync .work/stage8` uploads into the private draft v0.4.3 since 16:27, 68 files, 11.5 GB, log `.work/stage8/sync.txt`. After the last candidate: `komp042_stage.py` anew, `sync` again, only the changed files go up. The launcher: `komp_launcher_publish.py 0.5.3 check / draft / publish`, check passes. His own game: `tools/pack050/build.py … --only water --base <digest> --keep-release` of `feature/water-rays`, tried on candidate 8, the number stays 0.4.3.
- [x] ✅ **Launcher 0.5.3 is public since 17:11,** [release](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.3), [run](testcases/reports/2026-12-23_launcher053.md), public `main` and tag b0554a6, 6b399c7b9125. [OWNER] 23 December 2026 16:55 Minsk · «Да, лаунчер можно публиковать если он протестирован». `0.4.3-build` holds this `main`, b314fff.
- [ ] **Snow in the window of the launcher, 0.5.4,** [OWNER] 23 December 2026 17:06 Minsk · «Автоматически с 20-го декабря по 20-е января чтобы в окне лаунчера шел снег». Given to helper5, session of 16:55, branch `release/launcher-0.5.4`, [idea 38](ideas/oblivion/38_launcher_snow.md). After it the altar, spell deletion and the settings over the world. Built by helper5, `.work/launcher054`, the living window stands open for Nikolai since 17:29, his eye decides the density and the wind.
- [x] ✅ **Every run in the game for 0.4.3 has passed on candidate 8:** the observer in the open, 1194 lines of detection without a difference, the coefficients of the slider in the tables of the game and after a restart, both pages, the talk by day and by night, [run](testcases/reports/2026-12-23_komp_cand8_c10.md). Russian candidate 8 is installed.
- [ ] 🎯 **The pack waits for the word of Nikolai to publish.** He was asked at 17:26 and gave remarks instead: the charts of stealth on one sheet, «как в классическом Oblivion 2006», the deletion of spells in the controls of the guide, all done, 05492cc public, 18ec9a5 private. `.work/komp043/final.sh 10` runs since 17:34: candidate 10, only its guide differs from candidate 8 that has been in the game, stage `.work/stage10`, the private draft v0.4.3 brought to that state, log `.work/dialog_name/final10.txt`, last line «FINAL 10 DONE». A new remark on a text: feature_docs.py, `pages.py --render`, commit, `final.sh 11`. Too little space and Fixed RU passed on candidate 8, `.work/dialog_name/last_launcher.txt`. helper5 reads the last difference. **On his word:** `0.4.3-build` of both repositories goes to `main` by a fast-forward, tag v0.4.3 in both, `python -B -X utf8 testcases/tools/komp043_publish.py 0.4.3 publish .work/stage10`, `komp042_github.py .work/stage10 public v0.4.3`, issue 5 closed with a link, `0.5.0` takes both `main` (no conflict in the rehearsal of 16:50), then his own game: `tools/pack050/build.py <candidate 10> … --only water --base <digest> --keep-release` of `feature/water-rays`, 776ebf7.
- [ ] **Then:** the notes with pictures and films shown to him on one page, his word, publication of pack and launcher by the [checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска): `main` takes `0.4.3`, tag v0.4.3 is Latest, public issue 5 is closed with a link, `0.5.0` takes `main` the same day. After that his game: `tools/pack050/build.py <candidate> … --only water --base <its digest>` of `feature/water-rays`, `RELEASE` 0.4.3, installed with `komp_restore.py`. His game before all this: 0dd01f716b4d, `.work/pack050/trial2`, shadows on «Высоко», his older settings in `.work/water_menu/owner_1425`.
- [ ] **Soul gems, a later pack.** [OWNER] 23 December 2026 16:07 Minsk, to helper3 · «Зачарование на алтаре переделываем. Она смотрит на заряд, который можем взять из каменя. 5 фиксированных размеров душ отменяем.» Limit = 400 × charge / 1600, [cases](testcases/TC_komp_souls101.md), section E. helper3 takes it after the release. The files that left `0.4.3-build` stand in its history before a015c67, `0.5.0` has its own.
- [ ] 🎯 **Compass, after 0.4.3.** Four variants from his bridge, opened for him at 15:55, page `../OblivionRemastered/releases/0.5.0/comparison/hud/index.html`, made by `python -I -X utf8 .work/hud_mods/page.py now light small small70`. His order for our module KrinikOblivionCompass, after 0.4.3: [OWNER] 23 December 2026 15:54 Minsk, to helper3 · «компас старайтесь нарисовать формы оригинальной» · «только меньше размером, и фон полупрозрачный». 15:55 «меньше и прозрачнее в цвет бумаги хочу увидеть вариант» · «формы как оригинальный»: drawings A and B stand first on the page. 15:58 «по компасу решим потом»: do not ask before the release. A see-through plate is not solved: `SetRenderOpacity` on the compass widget takes the letters away too, the plate is drawn by the material M_UI_Compass of `CompassRetainer`, which has no opacity of its own. More in the [notes](ideas/oblivion/hud_compass_and_names.md).
- [x] ✅ **V8, the intro film speaks Russian,** [cases](testcases/TC_komp043.md).
- KNOWLEDGE: where a pack may write a file, EXP-0770 · a check that cannot pass, EXP-0771 · the films and their sound on the [game map](games/OblivionRemastered/GAME_STRUCTURE_EXTERNAL_MAP.md) · the material of the compass plate, [notes](ideas/oblivion/hud_compass_and_names.md) and the point above · one Python process speaks to one start of the game, so `.work/hud_mods/hud_run.py` starts anew for each variant.
<!-- /main043 -->

[Handovers of the sessions eb1c91 and cf1bf3 of 23 December](PROJECT_HISTORY.md#23-december-2026--the-handovers-of-the-sessions-eb1c91-and-cf1bf3-moved-at-the-close-of-session-ef0443) stand in the history.

<!-- combat c6 -->
**Combat, Stealth and the slider, seat `helper4`, 23 December.** His words and the design: `plans/NEW_combat_mods.md` of `feature/combat-mods`, «Two modules and one formula».

- [x] ✅ **Closed for 0.4.3, no fault in the three modules.** Runs [c7](testcases/reports/2026-12-23_komp_stealth_c7.md) · [c8, c9, c9en](testcases/reports/2026-12-23_komp_stealth_c9.md), the line «урон х 2,58!» and «2.58x» seen on the screen · [c10 on candidate 8](testcases/reports/2026-12-23_komp_cand8_c10.md), the three together: seen in the open, not from behind, heavy boots earlier, the factors of the slider in the game's own tables, a blow of 8 and 16, both pages, the setting after a restart.
- Films for the notes, every person alive in them: `.work/combat_src/runs/c10/clip_head.mp4`, `clip_spell.mp4`, `clip_shot.mp4`. Delete `runs/` when they are cut.
- [ ] **After the release, cut from it at 16:51:** each module alone and the control, `run.py combat c8c … apart`, `stealth c8s … apart`, `control c8off … plain apart`, all with `.work/combat_src/run4` · Sneak 100 to 200 in the open, step `watcher` after `field` · a reflected spell, an area spell on two.
- KNOWLEDGE: [REMOTE.md](testcases/tools/komp-scene/REMOTE.md), «the line of the sneak attack» · EXP-0776 and EXP-0778 · the steps `lake`, `field`, `brief`, `slider` of `komp-combat/more.py`, `tables` of `komp-difficulty/blows.py`.
<!-- /combat c6 -->

<!-- helper3 -->
**Seat `helper3`, session 4e2da94c, the review and the launcher cases of 0.4.3. The chat is closed by the owner's word, 23 December 16:52, «Закрывай твой чат». Its open points go to the coordinator main043b.**

- [x] ✅ **Point 6 is closed, old saves keep everything on candidate 8,** the empty chest of run o2 was the stand's fault: 27 things of the moved plugins, six chests, four rings, the fifth refused, [run](testcases/reports/2026-12-23_komp043_old_save.md). Candidate 8 stands in his game. The way back to his 0dd01f716b4d: first the files of `.work/review043/switch042`, then `.work/review043/back_0dd0`, his settings in `owner_before` beside them.
- [x] **The review is read up to candidate 8,** [report](testcases/reports/2026-12-23_komp043_review.md). Nothing in it holds the release. What changes after candidate 8 has to be read once more.
- [ ] 🎯 **P3 and Fixed in Russian on the last candidate,** when nobody plays: `bash .work/review043/last_launcher.sh .work/d43c8`, five minutes, it takes and gives back the lock. Another candidate is staged first: `komp042_stage.py <candidate> .work/<new folder> .work/komp043/notes043_stand.md 0.4.3`. Two lines of the stand have not run inside a whole case yet: the size of the guide expected for Fixed, and the filler by `fsutil`. A red there is the stand's first, results into `p5_last.txt` and `p3_last.txt` of `.work/review043`.
- [ ] **The last difference:** when the batch is frozen, somebody who did not write it reads what came after a015c67 (private), ff56ee6 (public) and f8fe218 (launcher), then the review is complete.
- [ ] **The altar by the charge, after the release, for a fresh window.** His words, the formula and the terms stand in [TC_komp_souls101](testcases/TC_komp_souls101.md), section E, the addresses in `researches/200_soul_gems.md` of `feature/soul-wear`. The page takes the size of the soul as an index into six pointers at 9481C80, readers 67C1110, 67C1841 and 67A8340. Where the page reads the limit itself is not found yet, that is the first step.
- KNOWLEDGE: the game follows the names of the plugins in a save, and which plugins a save needs, [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · the three native modules on the internal map · EXP-0773 tests are part of copied files, EXP-0777 a red from the stand · a filler written by Python costs four minutes, `komp040_transfer.py`.
- After the release delete `.work/review043`, `.work/d43c8` and `.work/d43w`.
<!-- /helper3 -->

## 23 December 2026 · the works and their state

[OWNER] 22 December 23:41 Minsk to the coordinator · «0.4.3 будет посвящена русской локализации + то, что еще успеем сделать» · 23:34 «Приоритеты: русская озвучка, боевой мод и камни душ, отражения на воде». [Handover of session 2beffd and the table of the night](PROJECT_HISTORY.md#23-december-2026--the-handover-of-session-2beffd-and-of-the-seat-ssr_marks-moved-by-the-coordinator-1b5a33).

- **0.4.3:** T1 to T11, V1, V4, V5, V7, V10, P1, P4 and P5 pass, V2, V3, V6 and V9 in part, V8 and V11 are open, [cases](testcases/TC_komp043.md), [epic 175](../OblivionRemastered/plans/175_EPIC_komp043.md). On 23 December 08:17 the prison scene spoke Russian from the first taunt to the secret door with every line whole, [run](testcases/reports/2026-12-23_komp043_prison.md). The update by the players' launcher holds, broken off too, [run](testcases/reports/2026-12-23_komp043_delivery.md). Both candidates are `.work/ft_build43/_work/cand3` without and `cand4` with the voices. **Open:** P2 (removal, on a copy by `--clean-voice`, command in the case file) · P3 (too little space) · the sound of the film (V8), `.work/komp043/prison_0802/movie.wav` · Sheogorath in his palace · a line that the author's archives really cut · the public notes, local branch `0.4.3-build`, d2c2fbe, not pushed. The release waits for Nikolai's words, see the run block.
- [x] ✅ **A player who cuts a line short with E does not bring the game down,** 23 December 11:02 to 11:31, 55 lines of eleven people on the pack with the voices, the Emperor among them, [run](testcases/reports/2026-12-23_komp043_skip274.md), [bug 274](bugs/274_komp_voice_demo_crashes.md). The crash of 04:42:52 came from our own script. Not covered: a gamepad, an attack in the middle of a talk.
- [x] **A hang while loading, once, 23 December 08:35,** on the pack with the voices: ten counted loads went well after it, see the handover of the seat combat above.
- **Souls** are in `0.5.0`. Wear of gems, module 0.3.0, holds in the game, [run](testcases/reports/2026-12-23_komp_soul_wear.md) of 23 December 07:33: E1, E3, E4, E5, E7 pass, E9 too, the numbers survive a restart. Open: the sentence of the window («Заключена: 450/1600 душа», a line of the language tables), E6 at the altar, the row and the details of the inventory, then the merge.
- **Water by rays,** first point at the top, [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md).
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
