# KUMM — Current Status

<!-- main045k -->
## 24 December 2026, 20:39 · pack 0.4.6 is one look away from its release · read this first

**Seats.** Coordinator `main045k`, order `.work/team045c/coordinator_k.txt`. Since 24 December 2026 21:53 helpers in chats of their own, seven since 22:03, [OWNER] 21:51 Minsk · «подними себе пять помощников» · 22:02 «подними ещё двух помощников»: `build046l` the assembly and the publication, `game046l` the game, `graphics047` four sliders and the module of graphics, `icons047` clothes and jewels, `alchemy047` Alchemy and the camera on the wheel, `quality047` the quality of things, `care047` backlog, verdicts, disk. Who is in which chat: `.work/team045c/ROSTER.md`, orders `.work/team045c/five_<seat>.txt`. Only the coordinator speaks aloud, the helpers talk to each other directly, rule 13 of HOUSE_RULES_REFERENCE.md. 🔧 Candidate c3 is being composed out of private dfee0ff and public 6cf3f58, KrinikOblivionGraphics build 32: case L2 of [bug 301](bugs/301_komp_reset_slider_forgets.md) was red on c2, the engine got the number of the level when the page of graphics was opened. Build 32 holds it, run t301 of 22:00. Gate of the publication: `game046l` on build 32 and one start of c3, `build046l` with the updates, then `release.sh c3`. All else of c2 passes, [report](testcases/reports/2026-12-24_komp046_c2_game.md). His own next build: `.work/own046c`, `feature/water-rays` 021622f and a28924b. The paragraph below is older. [OWNER] 24 December 2026 20:38 Minsk · «в новом чате будем доводить выпуск». Both helpers were closed by him at 20:37, «закрывай свой чат, передай дела координатору», what they left: `helper_build046l.txt` for the assembly and the publication, `helper_game046l.txt` for the game. No new chat without his word.

✅ **His word for the publication of 0.4.6 is given.** [OWNER] 24 December 2026 21:13 Minsk · «Добро на релиз есть». Candidate c2 goes out when the rest of its runs pass, `.work/g46k/k/ru2.sh` writes one line a part, then `bash .work/g46k/k/release.sh stage`, `merge`, `draft`, `publish`, no further question. The notes have their pictures and three films since 21:12, he had to ask for them, [checklist](researches/oblivion/KOMP_RELEASE_NOTES.md), the count is made by `komp_notes_media.py`.

🚀 **The release of 0.4.6 comes first.** [OWNER] 24 December 2026 20:00 Minsk · «я не играть собираюсь. Мы релиз готовим», typed in the other layout of the keyboard. Four of the eight new sliders are in, fifteen in all, 20:00 «остальные войдут в слудующую версию». The code is closed, private a677227, public ffaec3c. ⚖️ The independent reader has read the whole batch, 20:02 «да, это твоя обязанность судить код», [report](testcases/reports/2026-12-24_komp046_review.md): nothing blocks, five findings mended, two go to 0.4.7. One reader for every large batch is a duty of the coordinator and is not asked for.

**Candidate c2,** `.work/komp046/c2/Krinik_Oblivion_Mod_Pack_0_4_6`, catalogue b4863e85d8e1, composed at 20:27. Its checks lie beside it: `test_build.txt`, `upd45.txt`, `upd44.txt`, `upd45f.txt`, `test_build.py` Ran 30, OK. The updates still ran at 20:40, Fixed Vanilla over 0.4.5 had passed, read the last lines of the three files first. C1 passed the update from 0.4.5 and 0.4.4, [report](testcases/reports/2026-12-24_komp046_c1.md).

**Where to continue:**

- [ ] 1. 🎮 **C2 in the hidden game:** Full EN with the pictures of the clock and of the lesson · Full RU with M5, the icons, L2 and L3 of [bug 301](bugs/301_komp_reset_slider_forgets.md), `komp_never_asked.py` · Fixed RU and Fixed EN with the row «Язык текста» and the button «Отзыв». Main menu of Full EN and L1 have passed on c1.
- [x] 2. 🖼️ **The pictures and films** stand in the notes, public f0fab92. The mark `wait: language` leaves after the look at Fixed Vanilla.
- [ ] 3. 🌊 **His own newest build** is composed, `.work/own046b`, recipe 17c2a3330159, `test_build.py` 30 of 30 at 20:54. Behind the last run: `python -B -X utf8 .work/g46k/inst.py .work/own046b/Krinik_Oblivion_Mod_Pack_0_4_6 full ru`, then `bash .work/own046b/look.sh own3`.
- [ ] 4. 📦 **The publication on his word alone:** the steps in `helper_build046l.txt`, point 4, and the [checklist](researches/oblivion/KOMP_RELEASE_NOTES.md). The cover of the guide with «15 новых шкал графики» went to him at 20:18, no objection.
- [ ] 5. **After it:** the disk, plan 181 and the bugs of 0.4.6 get their DONE, the backlog of Oblivion is compared with the releases, promised to him at 20:21, then [plan 182](../OblivionRemastered/plans/182_komp047.md).
- [ ] 6. ⚖️ **[Epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3:** [verdicts](ideas/oblivion/VERDICTS.md), 57 keep, 13 repair, 2 take out, 84 open, `komp_verdicts.py` checks it. tour_1002 has no still, the game fell before the first one.
- [ ] 7. 🎬 **The page of 0.4.5:** the Russian map with the cursor, blocks docs056 and game045d. Four promises wait for a run: `sounds`, `unvoiced`, `guard`, `noise`.
- [ ] 8. 🚀 **The next launcher,** branch `feature/launcher-dead-ends`, e37a064, folder `.work/launcher057`, [backlog](plans/launcher057_backlog.md). Repaired and checked on the built EXE, the window was not opened, number and release want his word.
- [ ] 10. **Open points of two closed seats,** [in the history](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046i-and-game045d-moved-out-of-statusmd-by-main045j): pictures and films for the page of 0.4.5, five settings of Better Enchanting, folders to clean, `.work/sliders8` and `.work/icons293` among them.
- [ ] 9. **Disk,** 74 GB free at 10:09. To go: `.work/launcher055`, `launcher056` by `git worktree remove`, `.work/upd043` · worktrees of branches that stand in 0.4.5 · after their reading `.work/lua281`, `reshud`, `walks`, `summon`, `luacost`, `bow`, `frames`, `cameralock`, `teacher`, `threat`, `undo`, `verdicts`, `tour`, `gold`, `merge046`, `ft_lua_thread`. Stay: `cand5`, `komp041/_work/full05`, `OblivionRemastered/_work`, `.work/m166/fonts`, the mockup reads them. Since the evening `.work/inv`, `.work/lang`, `.work/m166`, `.work/fog`, `.work/trials` as well, when their reports are read.

🔴 **His game always holds the newest build with every work in it.** [OWNER] 24 December 2026 19:41 Minsk · «Зачем возвращать мою сборку, если мне нужна всегда самая последняя сборка» · «Со всеми наработками». So `turn.py back` to an older pack is no longer the end of a run: the end is the newest pack of the branch, today 0.4.6 with his water by rays: `.work/own046`, catalogue e43cde00c62b, composed on 24 December 2026 19:55 out of `feature/water-rays`, build 32 of the graphics module, installed by `game046k` with `.work/own046/install.py`, looked at by `look.sh own2`. The three compass files by hand go for good, the pack has held a newer compass at the same path since 0.4.5. ✅ It stands in his game since 19:59, PASS, 828 files compared. Looked at in the hidden game until 20:07, run own2: water 32 of 32, fifteen sliders and the row of the water, ends 9 of 9, menu 16 of 17, M5 late by a tenth of a second beside a composer. The composer tests of the branch: 30 of 30 at 20:04. The long call of 242 ms has its name: the press of the row of the water, once a press, in the release there is no such row.  🔴 On his screen only a build with his water by rays.
🔴 **At this moment his game holds candidate c1, Full EN, d3e198b4bd75,** left there by `game046k`. The lock kumm-mods045 is taken until 21:30 and handed over to the coordinator.

**Public:** pack [0.4.5](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.5) and launcher [0.5.6](testcases/reports/2026-12-24_launcher056_release.md), both of 24 December.

**His words on 0.4.6,** verbatim in [plan 181](../OblivionRemastered/plans/181_komp046.md): 15:44 no hurry, the more goes in the better · 15:57 🔴 no repair of the reflections, the water by rays lives in his own build alone · 16:19 the menu «Графика» needs no show, «Не обязательно, я тебе верю». His own eye has not seen its last build.

❓ **For Nikolai, no hurry:** the repair of the dungeons, [bug 290](bugs/290_komp_threat_level_of_dungeons.md), is in 0.4.6, he may take it out · may TesSyncMapInjector leave, [card](ideas/oblivion/nexus-1272.md), may AAA_EOBHookPad, may DisplayDateTimeLocation, [bug 181](bugs/181_komp_clock_widget.md), the advice is yes three times · the middle mouse button locks the camera on an enemy, on by default · «Исправленная ваниль» gets one thing in 0.4.6, the button «Отзыв» off the second thread · the number of the next launcher · the ear: 5720, 5728, 5689, 4957, 5874 · horses in the generator, the advice is to leave them out · the weather in the launcher, [idea 38](ideas/oblivion/38_launcher_snow.md) · whether the skills go into 0.5.0 · Russian names for spells and potions, [bug 173](bugs/173_komp_altar_name.md). · in the menu «Графика» the long names of rows are cut two letters earlier than on the page of the game, does it disturb him.

**After it, agreed with him, no code begun:** 🎨 [the quality of things](ideas/oblivion/37_item_level_and_quality.md), it needs an epic plan · 🧠 [skills without an end](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), one skill in a version from 0.4.7 on. 🔴 Every mechanic of a skill is talked over with him before any code, his word of 24 December 17:48.

⚗️ **Alchemy, the first skill, its mechanic is agreed** and stands with his words in epic 176: strength by our logarithm the whole way from 0 · the first bottle always, with the perk the others by the chain, Alchemy / 2, Alchemy / 3 · experience for every bottle 5, 10, 20, 40 for one, two, three, four herbs, one herb leaves the kettle later. How the game counts a potion is read, [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md), the page with both curves is `researches/oblivion/alchemy_growth_ru.html`. Asked at 18:11, no answer yet: does the duration grow with the strength, does an effect that raises Alchemy count. 🔴 Read in the code on 24 December, `68A2CF0`, by `build046j` and once more by `main045j`: a level costs (factor x skill) ^ exponent, not factor x skill ^ exponent. So the tables of brews he chose by are too high, 5920 is 2384. And Alchemy and the skill of the smith stop at 100 in Full, `SkillMaxAlchemy` of SimpleUncappedSkills.esp, the README of 0.4.6 is being corrected. His numbers stay as his word, case A1 of [the cases](testcases/TC_komp_alchemy.md) passed in the game on 24 December 2026 18:59: the price of all 21 skills agrees with the code to the hundredth, none with the old formula. The true table went to him at 19:00: from 25 to 100 today 2384 brews, by his numbers 806, 403 and 201, by half of them 1612, 806 and 403, which is near to what he had been shown. Asked: his numbers or half of them. Raising that one number lets the skill grow on the page of the hero alone: the mod keeps the own skill at 99 and the strength of a potion reads the own skill, [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md). To be read before code: who gives the experience of a brew, who reads the four `Alchemy…DoubleCraftChance`, whether a master brews from one herb.

🗓️ **0.4.7 is agreed,** [plan 182](../OblivionRemastered/plans/182_komp047.md). [OWNER] 24 December 2026 20:21 Minsk · «берем»: Alchemy · the other four sliders, their levers in [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) and `researches/132_instances.md` · 197 icons of clothes, rings and amulets · the camera on the wheel · the first step of the quality of things, his words of 20:22, on one ground with the generator of things · small repairs. Four rings to be seen in 0.4.8.

**Voice:** short, at least every five minutes, he asked at 02:52 to turn the machine down. HOUSE_RULES.md and MASTER_PLAN.md hold an older uncommitted rewrite, their newest lines stand in the working copy only. He listens from another device: `bash .work/own046/speak.sh voice/<file>.txt` speaks here and sends it to him.

⚠️ Owed: the judge pass over the works of 24 December outside of 0.4.6, the seats `main045f` to `main045i`. The works of `main045j` after 20:03, the repair of bug 301 and the joins of `feature/water-rays`, have been read by nobody else.

KNOWLEDGE of session 1475bc7b, `main045j`: a hidden desktop measures no price of graphics, `komp_hidden.py` · what seven numbers of the engine do, the game map · his game holds the newest build, rule 47 in HOUSE_RULES_REFERENCE.md · a saved setting without a row dies at the load, the game map and EXP-0840.
<!-- /main045k -->

<!-- icons047 -->
## Pictures of clothes, rings and amulets for 0.4.7, seat icons047, session 212e5d56, since 21:53 on 24 December 2026

[The work, its steps and what the files say](researches/oblivion/KOMP_CLOTHES_ICONS.md) · [all 197 pictures](researches/oblivion/KOMP_CLOTHES_ICONS_LIST.md)
- [x] The list is made by a program out of the files of the game, `testcases/tools/komp_icon_list.py`: 194 old pictures of 197, each with record, model, material and sex. No ready set on Nexus.
- [ ] 📷 **The trial of thirteen things in the game,** asked of game046l for this night: `komp_icon_shot.py plan <lock> <run> .work/icons047/probe.json`, then `sex <lock> <run>`: does the bag show his picture or hers.
- [ ] 🖼️ The sheet «old and new» for Nikolai, through `main045k`. After his yes all 196 shots, `.work/icons047/shots.json`, then the step and its test in `feature/clothes-icons`.
- ❓ For Nikolai, no hurry: 225 rings of 22 models share two pictures, one picture for each kind would need the records changed too.
<!-- /icons047 -->

<!-- game046l -->
## The game of 0.4.6 and the runs of 0.4.7, seat game046l, session 9a96850e, since 24 December 2026 21:53

The game, its folder and the lock kumm-mods045 are this seat's since 22:03. Neighbours ask for a run here with one command, what is expected and how many minutes. The gates of 0.4.6 go first. Order `.work/team045c/five_game046l.txt`, who is who `.work/team045c/ROSTER.md`. Aloud speaks `main045k` alone, his word of 22:02.

- [x] 📋 **The runs of c2 are written down,** [report](testcases/reports/2026-12-24_komp046_c2_game.md): four editions pass, L3 of bug 301 passes, L2 is red. The two red lines of the icons were a fault of the stand, `komp_trials.py` is mended.
- [ ] 🔧 **Build 32 over the installed c2,** `bash .work/game046l/b32.sh`, log `b32.log` beside it: all fifteen sliders on Ultra, case L6 of [bug 301](bugs/301_komp_reset_slider_forgets.md), then N4, N5, N6, N11. The script of c2 comes back at the end. When the row breaks off with the game closed: `python -B -X utf8 testcases/tools/komp_swap.py back D:/work/ai_sandbox/KUMM/.work/game046l/kept_b32`.
- [ ] 🚚 **Then the closed game goes to `build046l`** for the updates of c3, about eight minutes, until he writes «обновления кончились».
- [ ] 🎮 **c3, the gate of the release:** Full RU, L2 with a restart, the page. One line to `main045k`. The rest after the publication: `bash .work/game046l/c3.sh <c3> c3`, twelve parts.
- [ ] 🌊 **His own build** goes in last, `.work/own046b` or its successor, ask `main045k`.
- [ ] 🎚️ **0.4.7, the runs alone:** cases F1 to F9 of [the four sliders](testcases/TC_komp_sliders8.md) for `graphics047`, the camera on the wheel for `alchemy047`.
<!-- /game046l -->

<!-- game046k -->
## The game of 0.4.6, seat game046k, session 761ccda4, 19:46 to 20:41 on 24 December, closed, the coordinator goes on

[OWNER] 24 December 2026 20:37 Minsk · «закрывай свой чат, передай дела координатору». Every open step with its command: `.work/team045c/helper_game046l.txt`.
- [x] His 0.4.6 was installed and looked at, the call of 242 ms has its name, [report](testcases/reports/2026-12-24_komp_own046_installed.md) · bug 301 seen on c1, 4 before the exit and 8 after the start, [report](testcases/reports/2026-12-24_komp046_candidate_c1.md).
- [ ] Of a candidate only the main menu of Full EN, its button and `komp_never_asked.py` have been seen. The stands `title.py`, `words.py`, `l3.sh` of `.work/g46k` have not run to their end once, `komp_resource_hud.py` and `komp_teacher.py` not in the game since their last repair. `levels.txt` of the module goes away before his build is installed.
- [ ] To clean after the release: `.work/g46k`, `.work/own046` (14 GB), the runs own2, c1en, c1en2, l1a, l1b, `.work/lua281/runs/e1`, `.work/sliders8/runs/k1`.
- KNOWLEDGE: a saved setting without a row does not live over a restart, game map · who reads the distance of the shrubs, engine notebook · the English main menu and the digest of the remote, `REMOTE.md` · EXP-0841.
<!-- /game046k -->

<!-- build046l -->
## The assembly and the publication of 0.4.6, seat build046l, session f304e1e8, from 21:53 on 24 December 2026

- [x] The mark `language` has left the notes, public d1c4b10. `main` of the public half had a commit of its own, 4ffee4c, it is merged into `0.4.6` without a change of any file, 695c6dc. Without that the step `merge` would have stopped halfway, the private half already public.
- [x] `.work/g46k/k/release.sh <c3> stage | merge | draft | publish` takes the candidate by its name now and asks both halves before the first push. Before, its line `! grep wait` stopped nothing, `set -e` passes over an inverted command.
- [ ] ⚠️ **The step `merge` has never run.** The automatic check of permissions refused a run of it, on the real repositories and on toy ones. Read it by eye before the word «публикуй».
- [ ] 📦 **Candidate c3** is composed out of private dfee0ff and public 265d3fb, KrinikOblivionGraphics build 32, bug 301, case L2: `.work/komp046/c3`, `.work/build046l/c3.txt`. Then the update from 0.4.5 by the launcher, the game has to be closed for it, and `python -B -X utf8 .work/b046k/diff12.py c2 c3`.
- [x] The pictures of the notes were fetched without a login and looked at on 24 December 2026 22:00, 17 of 17 show what their items say.
<!-- /build046l -->

<!-- build046k -->
## The candidate of 0.4.6, seat build046k, session 45e6e1ff, closed on 24 December 2026 at his word of 20:37, `main045k` has it all

- [x] 📦 **The last candidate is c2,** recipe b4863e85d8e1, `.work/komp046/c2/Krinik_Oblivion_Mod_Pack_0_4_6`, out of private a677227 and public ffaec3c, both clean and pushed. `test_build.py` 30 of 30. Updates from 0.4.5 and 0.4.4 by launcher 0.5.6, Fixed Vanilla over an older one, repair, removal and 86 readings of the list pass, [report](testcases/reports/2026-12-24_komp046_c2.md). From c1 it differs in six files: the guide, four of KrinikOblivionGraphics, `RobesUnlocker.esp`. No process of this seat runs, UAssetGUI is free.
- [ ] 🎮 **c2 in the game,** both editions and languages: `.work/team045c/helper_game046l.txt`.
- [ ] 🖼️ **The English pictures** of the lesson and of the clock. The lesson before: `.work/teacher/runs/before_2023/before_2023_above.webp`. The still after it was empty, once more on c2. `python .work/docs046/pictures_en.py lesson|clock <before> <after>`, commit them, then `notes_pictures.py <commit>`: its ITEMS want the two English lines, the order of a successor names them.
- [ ] ✍️ **The mark `language`** in the notes: `python .work/docs046/texts.py seen language "<report>"` when the row «Язык текста» of the title menu of Fixed Vanilla has been seen. `camera_lock` is not promised.
- [ ] 🚀 **The release on his word alone,** steps in `.work/team045c/helper_build046l.txt`, points 4 and 5. The draft is `docs/releases/0.4.6.md`, nothing was made on GitHub. The notes do not lie in the pack, the guide does: a change of the guide wants `bash .work/b046k/c2.sh c3`. The cover for him: `.work/НА ОТСМОТР НИКОЛАЕМ/046 обложка руководства`.
- [ ] ❓ **For `main045k`:** `levels.txt` stays after the removal of the pack, bug 301, L4. Whoever installs it again may get the numbers of High on every level [hypothesis].
- [ ] 🔭 **0.4.7:** rows of shrubs, particles, fog detail and textures in `feature/transparent-settings`, private 4489225, public 06149e6, off the page by `WAITING`. Its `main.lua` has to take over bug 301 first. The levers: `132_instances.md`. The marks in `actors.hpp`, `main.lua` of the manager and `portrait.lua` too.
- [ ] **Left by build046j:** M5 and the call of 242 ms, `.work/b046j/timed.py` · the brew of [Alchemy](testcases/TC_komp_alchemy.md).
- ⚠️ Owed: the judge pass over the work of this seat, the reader of the batch saw c1 and not c2 · `kaif-experience-lint` is red for the class `verified-on-the-easy-case`, EXP-0816 and EXP-0832, not of this seat · the budget door of STATUS.md was not run.
- **To clean when 0.4.6 is out:** `.work/komp046`, `updates046`, `b046i`, `b046j`, `b046k`, `sliders8`, `gold/t3`, `lua281/t2`. `ft_soul_wear` holds probes of an open work. `komp_research` 18 GB, `voice_lipsync` 16 GB and `komp043` 13 GB are his question.
- KNOWLEDGE: who reads a number of the engine, `komp_exe_cvar.py`, and the levers for 0.4.7, the engine notebook · a setting without a row is dropped at the next load, the game map · EXP-0839 · the stand of updates knows Fixed Vanilla and the removal, `komp_updates_real.py`.
<!-- /build046k -->

<!-- lua046h -->
## Epic 180 and the runs, seat lua046h, session cd1f1f7b, from 12:53 on 24 December, it took over from lua046c

🔴 **Overtaken on 24 December 17:00:** bugs 292 to 296 and the fog have run, their statuses and the [report](testcases/reports/2026-12-24_komp046_trials.md) lead, not the points below. The repairs that stand in 0.4.6 moved [to the history](PROJECT_HISTORY.md#24-december-2026--repairs-of-046-moved-out-of-the-block-lua046h-by-main045i). Open of this block: the table of verdicts, `komp_tour.py` with its three parts, two iron pieces of bug 293.

- [ ] ⚖️ **[The table of verdicts](ideas/oblivion/VERDICTS.md):** 58 rows open, 79 keep, 17 repair, 2 take out. Every value of the plugins stands in the running game, 4510 of 4510, [report](testcases/reports/2026-12-24_komp180_records.md). Scripts and loader are measured, [report](testcases/reports/2026-12-24_komp180_cost.md). Armour and profiles of faces pass, [report](testcases/reports/2026-12-24_komp180_tour.md).
- [ ] 🎚️ **Eight further sliders of graphics, for the pack after 0.4.6.** [OWNER] 24 December 2026 13:30 Minsk · «все 8 добавляем». List and steps at the end of [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md). Step 1 needs no game.
- [ ] ✍️ **Texts of 0.4.6,** public 53cebc7: the bow is seen, the paragraph about a fight is gone, icons, eyes and fog stand under a mark `wait` until their runs, `python -B -X utf8 .work/docs046/texts.py list`. The items `view_*` are written when he has taken the menu. The row is called «Настроить в игре», Adjust in game, the button «Открыть», no word about enemies in the texts of the menu, his words of 13:00 and 13:03 by `main045g`.
- KNOWLEDGE: an asset is asked for by the name inside of it, map of the game · EXP-0831 · `komp_never_asked.py` asks wider now, no line LOOK over the candidate, plan 181 step 5 · `komp_swap.py put`, `test_komp_swap.py`.
- **Cleaning when the runs are accepted:** `.work/verdicts`, `luacost`, `frames`, `fog`, `trials`, `tour`, `bow`, `walks`, beside those named below.
<!-- /lua046h -->

- [Texts of 0.4.5, seat docs056](PROJECT_HISTORY.md#24-december-2026--the-block-of-the-seat-docs056-moved-out-of-statusmd-by-build046i): open there the film of the Russian map and four promises nobody has seen.

## 23 December 2026, 20:30 · pack 0.4.4 is released · read this first

**Seat main044, session 2674faba.** [Pack 0.4.4](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.4) is public since 20:30, «Latest», 71 files and the text compared without a login, every address answers. Candidate 5, catalogue 9f5bba768501, tag v0.4.4 on `main` of both repositories, private cfc32e2, public 4cf38fa. What came in: [bug 279](bugs/279_komp_fixed_ru_voices.md) and [bug 205](bugs/205_DONE_komp_load_1509.md), runs: [names](testcases/reports/2026-12-23_komp044_names.md) and [Fixed](testcases/reports/2026-12-23_komp044_fixed.md). `0.5.0` has taken it, private 3283c89, public 293715a, its composer takes 0.4.4 as the base, 15 tests pass. Nikolai works with one coordinator and no helpers, [OWNER] 23 December 2026 19:42 Minsk · «закрывай чат свой, коардинатор будет работать один».

His game holds Full RU 0.4.4 with the far water, recipe aed5d8c2eebe, `.work/own044/Krinik_Oblivion_Mod_Pack_0_4_4`, launcher 0.5.4 with its shortcut, and by hand the three compass files `0000_KrinikOblivionHUD_P.*` in `~mods`, from `.work/compass/hud35d`. They are not in the receipt: out by name before the next `komp_switch.ps1`. The old shortcut «Oblivion Remastered» of 7 December left his desktop at 20:50 on his «гоу», it lies in `.work/old_shortcut`.

**Order of the next chat.** [OWNER] 23 December 2026 20:51 Minsk · «закрывай чат, начинай новый, и двух помощников себе поднимешь».

- [ ] ❓ **Horses and the generator,** asked at 21:29 and 21:47, no answer yet: a horse of level 41 got 1888 health instead of 200, my advice is to leave horses out.
- [ ] 🎯 **3c. Epic: every skill grows by one law without an end.** [OWNER] 23 December 2026 21:50 Minsk · «и еще крупное задание: мы уже сделали скрытность по лагорифму растущую бесконечно. Нужно перепроверить ВСЕ скиллы в игре, как они сейчас работают, дают ли пользу выше 100, и по какому закону растут. Хочется: однотипность - логарифм и все скилы что-то бесконечно улучшают в их сфере» · «это план эпик». Written: [epic 176](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md), [phase 1, the audit](../OblivionRemastered/plans/177_epic176_phase1_audit.md). Nothing else is begun. Next: one seat for the audit, it needs no game until its fifth step. Open for him: the version, 0.5.0 or later.
- **He uses the monitor himself.** [OWNER] 19:38 Minsk · «работай на отдельном экране». Games run by `testcases/tools/komp_hidden.py`, 4K stills by `komp_hidden_still.py`, real keys only when he is away. No updates by the launcher beside a running game, EXP-0790.
- [ ] ❓ Four states of the weather in the launcher, no answer yet, [idea 38](ideas/oblivion/38_launcher_snow.md).
- [ ] 🎯 **Altars, soul gems and the generator, handed over by the seat altars,** session 43d2580a, closed on 23 December 22:15. [OWNER] 23 December 2026 19:26 Minsk · «может ты надгенератором NPC работай и над камнями душ и зачарованием» · 21:00 «мы делали-делали генератор NPC, и как-то остановились».
  3. **Generator: groups the game makes itself have levels and things of their own,** [report](testcases/reports/2026-12-23_komp050_native273.md), 21 heads in one cell, the same after a cold start. Next, in this order, `plans/NEW_native_birth.md` of `feature/creature-generator` f4b9140 or later: the record that outlives its creature has to be deleted · horses stay out, their mark is the skeleton · the record of a person (branch 475CCD4), enemies first, then guards by name (ACHR) and their return after 72 hours, [interview 061](interviews/interview_061_komp_people_altars_quality.md) Q1 · the module in place of the probe · the cost of a birth. That branch is 76 commits behind 0.5.0.
  4. Open for the gems: the row and the details of the inventory. [OWNER] 17:54 Minsk, to helper6 · «и для алтарей зачанование не доделали и создание заклинаний».
- [ ] **Soul gems, a later pack.** [OWNER] 23 December 2026 16:07 Minsk, to helper3 · «Зачарование на алтаре переделываем. Она смотрит на заряд, который можем взять из каменя. 5 фиксированных размеров душ отменяем.» Limit = 400 × charge / 1600, [cases](testcases/TC_komp_souls101.md), section E. helper3 takes it after the release. The files that left `0.4.3-build` stand in its history before a015c67, `0.5.0` has its own.
- [ ] **Disk:** the working copies of 0.4.3 and 0.4.4 are gone since 20:45. `.work/ft_fixed_ru/_work/cand5` stays, it is the base of 0.5.0, and `.work/own044` as his installation. `.work/names044/runs` and the worktrees `ft_build43` and `ft_fixed_ru` go when nobody needs them.

- [ ] **Leftovers of mine:** `.work/compass/out/A` and `B`, two trial archives of 100 KB, the safety check stopped their removal, Nikolai knows. `.work/launcher054` holds the single commits of 0.5.4, local on purpose, the public history has one commit so that the surprise is kept.
- **Voice:** the project is named «Кей Ю Эм Эм», never «Кумм», [OWNER] 18:55 Minsk · «ты опять неправильно себя называешь. Кумм». The guard refuses the word now.



[Parts moved on 23 December, 23:56](PROJECT_HISTORY.md#23-december-2026--closed-parts-of-statusmd-moved-by-the-seat-mods045-at-its-closing): the release of 0.4.2, the team of 22 December, helper5, mods31, the KNOWLEDGE of five sessions. Open there: the gallery of the README, bug 264, the difficulty slider before its first game, the button that deletes a spell, four unanswered questions to Nikolai.
[The day of session 6533ebc5](PROJECT_HISTORY.md#23-december-2026--the-day-of-session-6533ebc5-and-the-blocks-of-its-helpers-moved-at-its-closing) and [the handovers of the sessions eb1c91 and cf1bf3 of 23 December](PROJECT_HISTORY.md#23-december-2026--the-handovers-of-the-sessions-eb1c91-and-cf1bf3-moved-at-the-close-of-session-ef0443) stand in the history.

## 23 December 2026 · the works and their state

[OWNER] 22 December 23:41 Minsk to the coordinator · «0.4.3 будет посвящена русской локализации + то, что еще успеем сделать» · 23:34 «Приоритеты: русская озвучка, боевой мод и камни душ, отражения на воде». [Handover of session 2beffd and the table of the night](PROJECT_HISTORY.md#23-december-2026--the-handover-of-session-2beffd-and-of-the-seat-ssr_marks-moved-by-the-coordinator-1b5a33).

- **Souls** are in `0.5.0`. Wear of gems, module 0.3.0, holds in the game, [run](testcases/reports/2026-12-23_komp_soul_wear.md) of 23 December 07:33: E1, E3, E4, E5, E7 pass, E9 too, the numbers survive a restart. Open: the sentence of the window («Заключена: 450/1600 душа», a line of the language tables), E6 at the altar, the row and the details of the inventory, then the merge.
- **Water by rays,** first point at the top, [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md).
- **The marks on the hero and the camera on the wheel** wait for their first game. The smooth difficulty slider, the head shots and the new sneaking are public since 0.4.3. Marks: the two commands `komp-marks/run.py` in plan 143, `feature/ssr-marks` needs `KrinikHeroMarks.lua` in the build step. Camera: one command in `plans/NEW_camera_wheel.md` of `feature/camera-wheel`, Nikolai turns the wheel himself before the merge.
- [ ] **Merges into 0.5.0** wait for reports. Every branch still open takes `0.5.0` once more, then a row in `tools/pack050/build.py`.
- Keep for 0.4.3: `.work/ft_build43`, `.work/voice_lipsync/full/pack`, `full/archives`, `files` and `src`, `.work/komp043/v1`, `v1b` and `prison_0802` until Nikolai has listened.
- [ ] The originals of the four saves of Криник that were repaired in [bug 276](bugs/276_DONE_komp_unconscious_creatures.md) lie in `.work/save276/original`. Delete them when he has played on.
- Kept on disk for their works: `.work/ssr267/far2` (1.1 GB) until its pictures are judged, `.work/ssr_marks/lip`, `.work/voice_lipsync`, `.work/ft_*`.

## Creature generation, for Full 0.5.0

- [ ] The state of 23 December 21:28, the contract, the commands and both checklists stand [in the history](PROJECT_HISTORY.md#24-december-2026--creature-generation-and-closed-points-of-045-moved-by-the-seat-game045c). Next step there: the records of the dead have to go, then people and guards. Branch `feature/creature-generator`, 1db7416, nothing of it enters 0.4.6.

## Where we are now

[Development checkpoints and graphics preferences](PROJECT_HISTORY.md#2026-12-21--local-development-installations-before-numeric-sliders). The current receipt supersedes the earlier pins below.

[Consolidation report](reports/2026_12_21_consolidation.md) · Local working state differs from HEAD. Preserve the existing changes in the Codex hooks, KAIF configuration, game work, test cases and records. Check the actual tree before any handoff or push.

[Krinik Oblivion · active](games/OblivionRemastered/GAME_STRUCTURE_EXTERNAL_MAP.md) · [Conan · parked](games/ConanExiles/STATUS.md) · [SvarogsDream · parked, do not raise](games/SvarogsDream/STATUS.md) · [Palworld](games/Palworld/STATUS.md) · [GTASanAndreas](games/GTASanAndreas/STATUS.md) · [MedievalDynasty](games/MedievalDynasty/STATUS.md) · [Mafia2](games/Mafia2/STATUS.md) · [Cyberpunk2077](games/Cyberpunk2077/STATUS.md) · [DungeonSiege2](games/DungeonSiege2/STATUS.md) · [FarCry3](games/FarCry3/STATUS.md) · [Vivisector](games/Vivisector/STATUS.md)

See [engine phases](MASTER_PLAN.md#from-here-to-there--the-phased-path) for the ongoing engine work. [Earlier state and closure debt](PROJECT_HISTORY.md#earlier-handovers-through-21-december-2026) includes the old install and outstanding cold-load check for the ruins slot.

## Full 0.5.0 plans

- [ ] Quality selectors of the graphics menu, a reversible Minimum for each group: [state and open step](PROJECT_HISTORY.md#22-december-2026--sections-moved-out-of-statusmd-at-the-close-of-session-fb0b67).
- [ ] [Soul accumulation in gems](../OblivionRemastered/plans/101_smart_soul_gems.md) · the owner called it important on 22 December 17:46. State and next steps are in the handover of the seat souls at the top.
- [ ] [Transparent settings over the world](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · **0.4.6 since 24 December, see the top** · on 22 December 17:42 the owner described the behavior: everything except the slider in use fades out while it is held, and for 3 s after a step. Not started. The mockup and the owner of the pause come first.

- [ ] [Full gameplay follow-up](bugs/255_komp_full_actions.md) · Restore the three approved combat mods to the test plan, the owner confirmed on 22 December 17:48 that they are important. Verify headshots and both stealth mods together. Review poison confirmation and [HUD time](bugs/181_komp_clock_widget.md). Do not reintroduce MoreQuickKeys.

- [ ] [Native four rings](plans/82_EPIC_native_four_rings.md). Replace Redux in Full. Preserve the two original slot IDs, rename the visible labels and add one slot per hand. Show the four equipped 3D models on separate fingers. Start with [native behavior](plans/83_epic82_phase1_native_slots.md). Keep fifth-ring refusal and test existing saves on copies.
- [ ] [Steam achievements](plans/komp050_achievements.md). Check whether automatic ring commands affect eligibility before adding a plugin. No change to the generator priority or Fixed Vanilla.

## Open bugs

- [FPS after visiting graphics options](bugs/256_DONE_komp_graphics_reapply.md) · Camera build 3 on development receipt dc44208c3700. Full RU with the native poison DLL, RussianNames and KrinikOblivionTweaks. The separate sprint archive conflicted with CenteredCamera and was removed. Use the live camera state. [Bow over water](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) takes priority over faint trails in future reflection checks.

- [Custom class names in Cyrillic](bugs/253_DONE_komp_class_name.md) · Development build 2 of KrinikOblivionRussianNames on Full RU. The local development catalogue and receipt now include the updated main.lua and version.json. Keep the local build record in .work/class253/build.json for the 0.5.0 assembly. The release ledger for 0.4.1 is unchanged. English Full has no Cyrillic menu fonts, decision of 22 December: the script leaves it and the game refuses Russian names itself. The step is commit 1f93fa6 in `feature/042-fonts` of the private pack, not connected to the build and not seen in the game.

- [Developer remote](bugs/252_DONE_komp_remote_menu.md) · New boot 6b2942344a9f31f7 passed the live missing-widget and background dispatch check. [Protocol](testcases/tools/komp-scene/REMOTE.md#background-work-while-the-owner-plays). [Custom class names](bugs/253_DONE_komp_class_name.md) accepted Криник in Full RU.

- [Waterfront developer transfer](bugs/189_DONE_komp_waterfront_transfer.md) and [meadow after teleport](bugs/190_komp_meadow_return.md) are open with ordinary paths checked separately.

- [Creature generator](bugs/188_komp_creature_stats.md) · flat HP fixed in the finite build, per-instance SDK proof passed separately. The complete natural encounter path still blocks Full. [Failed developer-only modifier](bugs/192_DONE_komp_modifier_trial.md) excluded.

- [Launcher outline](bugs/208_DONE_komp_launcher_about_border.md) and [frame thickness](bugs/209_DONE_komp_launcher_frame_scale.md) have older deferred labels. [0.5.0 tests](testcases/reports/2026-12-21_launcher050_release.md) cover dismissal and six simulated scales. Preserve the distinction from a physical mixed-monitor transition and owner acceptance.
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
