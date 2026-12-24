# KUMM — Current Status

<!-- main045l -->
## 24 December 2026, 22:21 · pack 0.4.6 goes out when its last three checks pass · read this first

**Seats.** Coordinator `main045l` since 22:21, chat «Выпуск 0.4.6 и смена координатора», order `.work/team045c/coordinator_l.txt`: the release of 0.4.6, his own build, `build046l` and `game046l`, the talk with Nikolai and the voice. Second coordinator `coord047` since 22:23, chat «Координатор coord047, версия 0.4.7», [OWNER] 24 December 2026 22:22 Minsk · «подними второго координатора, тебе в помощь»: 0.4.7 with `graphics047`, `icons047`, `alchemy047`, `quality047`, `care047`, order `.work/team045c/coordinator_047.txt`. The seat `main045k`, session 42fe4885, 20:40 to 22:24, is closed by his word, [OWNER] 24 December 2026 22:20 Minsk · «закрывай свой чат, поднимай нового координатора, на него всех коллег переводи». Seven helpers in chats of their own by his word, [OWNER] 24 December 2026 Minsk · 21:51 «подними себе пять помощников» · 22:02 «подними ещё двух помощников». Who is who, what each of them holds, the taken numbers: `.work/team045c/ROSTER.md`, their orders `.work/team045c/five_<seat>.txt`. Only the coordinator speaks aloud, the helpers write to each other directly, rule 13 of HOUSE_RULES_REFERENCE.md. The app shows him my messages inside a turn as a summary without links: a link goes into the last message of a turn.

✅ **His word for the publication of 0.4.6 is given,** [OWNER] 24 December 2026 21:13 Minsk · «Добро на релиз есть». It is not asked for a second time.

**Candidate c3,** `.work/komp046/c3`, recipe 1f3b4955aff8, private dfee0ff, public 265d3fb, KrinikOblivionGraphics build 32. It differs from c2 in one script, its passport and the guide. C2, b4863e85d8e1, was red in case L2 of [bug 301](bugs/301_DONE_komp_reset_slider_forgets.md) alone, [report](testcases/reports/2026-12-24_komp046_c2_game.md). Build 32 over c2: L2 green, the menu 17 of 17, all fifteen sliders 35 of 35. `release.sh c3 stage` is green since 22:12.

**Where to continue:**

- [ ] 1. 🚪 **The gate of the publication,** three lines from two helpers: `game046l` the neighbours N4, N5, N6, N11 on build 32, then one start of the installed c3 with L2 · `build046l` the update from 0.4.5 by the launcher, in the pause of the game. ✅ `test_build.py` on c3 30 of 30 at 22:20.
- [ ] 2. 📦 **The publication, by the coordinator himself:** read the step merge) of `.work/g46k/k/release.sh`, it has never run, then `bash .work/g46k/k/release.sh c3 merge`, `c3 draft`, a look at the draft with its pictures and both language buttons, `c3 publish`. A new commit in the branch 0.4.6 wants `stage` anew, its folder `.work/komp046/c3/release` goes first. In the chat of `build046l` the check of rights refused the step merge. If it does so here too, he is told and nothing goes round it.
- [ ] 3. 📣 **Then at once:** the link to Nikolai as the last message of the turn, «0.4.6 вышла» to all seven. `care047` closes plan 181 and the bugs of 0.4.6.
- [ ] 4. 🌊 **His own newest build,** `.work/own046c`, composed by `build046l` behind `test_build`, `feature/water-rays` 021622f and a28924b, graphics 1.1.0 build 34, installed by `game046l` as the last step of the day. 🔴 His game holds c2 until then.
- [ ] 5. 🗓️ **0.4.7, led by `coord047`,** [plan 182](../OblivionRemastered/plans/182_komp047.md): 0.4.7 grows from `main` of both repositories after the release. A row is ready when its film lies in the media folder.
- [ ] 5a. 🧱 **How a thing keeps its properties,** [OWNER] 24 December 2026 22:19 Minsk · «это придется тебе решить с коллегами, как делать, чтобы архетектура была выбрана верно, оптимально, просто и расширяемо в будущем, чтобы не стала для нас головной болью». The brainstorm is led by `quality047`, its result is checked by `coord047`, `.work/team045c/brainstorm/QUESTION.md` with all his words of 22:07 to 22:19, answers until 22:35, the result into research 203 and [plan 183](../OblivionRemastered/plans/183_EPIC_item_quality.md). The team decides, the choice is final after three measurements in the game, no code of a module before them.
- [ ] 5b. 📋 **What he has asked for and has not got,** [the list](reports/komp_wishes_2026_12_24_ru.md) of `care047`, he has the link. 42 mods he approved are in no release: after 0.4.6 a proposal which version takes which of them, `coord047` prepares it.
- [ ] 5c. ❓ Without an answer: three questions of Alchemy, below · one ring drawing for 225 rings, `icons047`, the records could be split.
- [ ] 6. ⚖️ **[Epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3:** [verdicts](ideas/oblivion/VERDICTS.md), 57 keep, 13 repair, 2 take out, 84 open, `komp_verdicts.py` checks it. tour_1002 has no still, the game fell before the first one.
- [ ] 7. 🎬 **The page of 0.4.5:** the Russian map with the cursor, blocks docs056 and game045d. Four promises wait for a run: `sounds`, `unvoiced`, `guard`, `noise`.
- [ ] 8. 🚀 **The next launcher,** branch `feature/launcher-dead-ends`, e37a064, folder `.work/launcher057`, [backlog](plans/launcher057_backlog.md). Repaired and checked on the built EXE, the window was not opened, number and release want his word.
- [ ] 10. **Open points of two closed seats,** [in the history](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046i-and-game045d-moved-out-of-statusmd-by-main045j): pictures and films for the page of 0.4.5, five settings of Better Enchanting, folders to clean, `.work/sliders8` and `.work/icons293` among them.
- [ ] 9. **Disk,** 74 GB free at 10:09. To go: `.work/launcher055`, `launcher056` by `git worktree remove`, `.work/upd043` · worktrees of branches that stand in 0.4.5 · after their reading `.work/lua281`, `reshud`, `walks`, `summon`, `luacost`, `bow`, `frames`, `cameralock`, `teacher`, `threat`, `undo`, `verdicts`, `tour`, `gold`, `merge046`, `ft_lua_thread`. Stay: `cand5`, `komp041/_work/full05`, `OblivionRemastered/_work`, `.work/m166/fonts`, the mockup reads them. Since the evening `.work/inv`, `.work/lang`, `.work/m166`, `.work/fog`, `.work/trials` as well, when their reports are read.

🔴 **His game always holds the newest build with every work in it,** rule 47 of HOUSE_RULES_REFERENCE.md, and on his screen only a build with his water by rays. `turn.py back` to an older pack is never the end of a run.

**Public:** pack [0.4.5](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.5) and launcher [0.5.6](testcases/reports/2026-12-24_launcher056_release.md), both of 24 December.

**His words on 0.4.6,** verbatim in [plan 181](../OblivionRemastered/plans/181_DONE_komp046.md): 15:44 no hurry, the more goes in the better · 15:57 🔴 no repair of the reflections, the water by rays lives in his own build alone · 16:19 the menu «Графика» needs no show, «Не обязательно, я тебе верю». His own eye has not seen its last build.

❓ **For Nikolai, no hurry:** the repair of the dungeons, [bug 290](bugs/290_DONE_komp_threat_level_of_dungeons.md), is in 0.4.6, he may take it out · may TesSyncMapInjector leave, [card](ideas/oblivion/nexus-1272.md), may AAA_EOBHookPad, may DisplayDateTimeLocation, [bug 181](bugs/181_komp_clock_widget.md), the advice is yes three times · the middle mouse button locks the camera on an enemy, on by default · «Исправленная ваниль» gets one thing in 0.4.6, the button «Отзыв» off the second thread · the number of the next launcher · the ear: 5720, 5728, 5689, 4957, 5874 · horses in the generator, the advice is to leave them out · the weather in the launcher, [idea 38](ideas/oblivion/38_launcher_snow.md) · whether the skills go into 0.5.0 · Russian names for spells and potions, [bug 173](bugs/173_komp_altar_name.md). · in the menu «Графика» the long names of rows are cut two letters earlier than on the page of the game, does it disturb him.

**After it, agreed with him, no code begun:** 🎨 [the quality of things](ideas/oblivion/37_item_level_and_quality.md), it needs an epic plan · 🧠 [skills without an end](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), one skill in a version from 0.4.7 on. 🔴 Every mechanic of a skill is talked over with him before any code, his word of 24 December 17:48.

⚗️ **Alchemy, the first skill, its mechanic is agreed** and stands with his words in epic 176: strength by our logarithm the whole way from 0 · the first bottle always, with the perk the others by the chain, Alchemy / 2, Alchemy / 3 · experience for every bottle 5, 10, 20, 40 for one, two, three, four herbs, one herb leaves the kettle later. How the game counts a potion is read, [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md), the page with both curves is `researches/oblivion/alchemy_growth_ru.html`. Asked at 18:11, no answer yet: does the duration grow with the strength, does an effect that raises Alchemy count. 🔴 Read in the code on 24 December, `68A2CF0`, by `build046j` and once more by `main045j`: a level costs (factor x skill) ^ exponent, not factor x skill ^ exponent. So the tables of brews he chose by are too high, 5920 is 2384. And Alchemy and the skill of the smith stop at 100 in Full, `SkillMaxAlchemy` of SimpleUncappedSkills.esp, the README of 0.4.6 is being corrected. His numbers stay as his word, case A1 of [the cases](testcases/TC_komp_alchemy.md) passed in the game on 24 December 2026 18:59: the price of all 21 skills agrees with the code to the hundredth, none with the old formula. The true table went to him at 19:00: from 25 to 100 today 2384 brews, by his numbers 806, 403 and 201, by half of them 1612, 806 and 403, which is near to what he had been shown. Asked: his numbers or half of them. Raising that one number lets the skill grow on the page of the hero alone: the mod keeps the own skill at 99 and the strength of a potion reads the own skill, [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md). To be read before code: who gives the experience of a brew, who reads the four `Alchemy…DoubleCraftChance`, whether a master brews from one herb.

🗓️ **0.4.7 is agreed,** [plan 182](../OblivionRemastered/plans/182_komp047.md). [OWNER] 24 December 2026 20:21 Minsk · «берем»: Alchemy · the other four sliders, their levers in [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) and `researches/132_instances.md` · 197 icons of clothes, rings and amulets · the camera on the wheel · the first step of the quality of things, his words of 20:22, on one ground with the generator of things · small repairs. Four rings to be seen in 0.4.8.

**Voice:** short, at least every five minutes, he asked at 02:52 to turn the machine down. HOUSE_RULES.md and MASTER_PLAN.md hold an older uncommitted rewrite, their newest lines stand in the working copy only. He listens from another device: `bash .work/own046/speak.sh voice/<file>.txt` speaks here and sends it to him.

⚠️ Owed: the judge pass over the works of 24 December outside of 0.4.6, the seats `main045f` to `main045i`. The works of `main045j` after 20:03, the repair of bug 301 and the joins of `feature/water-rays`, have been read by nobody else.

⚠️ Owed by `main045k`: the judge pass over its own work after 21:50, the cause and build 32 of bug 301 and the merge into `feature/water-rays`, asked of `care047` · the case L5 of bug 301 · `.work/g46k/k` (films, sheets, `release.sh`), `.work/g46k/back_*`, `.work/own046`, `.work/own046b` go after the release, `own046b` was never in his game.
KNOWLEDGE of session 42fe4885, `main045k`: the page of graphics applies the levels anew and passes over a slider on its default, game map and bug 301 · a hidden desktop is filmed in real time in a window of 1920 x 1080, `komp_menu_film.py` · the publication asks for the pictures itself, `komp_notes_media.py`, EXP-0842 · one film for both languages, the release checklist · only the coordinator speaks, helpers talk to each other, rule 13 of the reference · a row of stands ends at the first open game, EXP-0843.
KNOWLEDGE of session 1475bc7b, `main045j`: a hidden desktop measures no price of graphics, `komp_hidden.py` · what seven numbers of the engine do, the game map · his game holds the newest build, rule 47 in HOUSE_RULES_REFERENCE.md · a saved setting without a row dies at the load, the game map and EXP-0840.
<!-- /main045k -->

<!-- coord047 -->
## Pack 0.4.7, seat coord047, session f9983ffc, 24 December 2026, 22:23 to 23:11, closed at his word «закрывай твой чат»

`main047` goes on with 0.4.7, chat «Координатор Krinik Oblivion 0.4.7, место main047», his word of 22:54 «Поднимай нового координатора ещё одного». Handover: `.work/team045c/handover_047.md`.

- [x] 🌱 **0.4.7 is merged in both halves and pushed,** private d71fca6, public 13a6213, folder `.work/build047/try`: the composer, the camera on the wheel, the slow wheel, the four sliders with the repaired menu. No conflict. 🔴 Nobody has seen any of it in the game, nobody has composed it.
- [ ] 1. 🧹 **The disk D, his order of 22:54, nothing is deleted yet:** «почистите мне диск D» · «разрешаю и обызяваю удалить старые черновики, мусор рабочий» · 23:00 «и может ветки нужно посливать да от них мусор поудалять?» · 23:10, to main047, «и чтобы мне диск D от мусора почистили, посливали и поудаляли старые отработанные ветки, смердили, мусор рабочий поудалиля чтоб». After «0.4.6 вышла», by `main047`: `.work/coord047/clean.md` has the list, about 34 GB, the reasons and what comes first. 🔴 Copies of his saves lie in the folders of the runs, one of each is put aside before anything goes.
- [ ] 2. ❓ **For Nikolai, by `main045l`:** [Alchemy, four questions](researches/oblivion/alchemy_questions_ru.md) · [42 approved mods by version, two questions](reports/komp_approved_mods_versions_ru.md) · [where a thing keeps its own data, to be told](reports/komp_item_storage_2026_12_24_ru.md) · the materials of film 3 and of the voices, 32 GB, do they go, in `clean.md`.
- [ ] 3. 🎮 The runs of 0.4.7 in one command, [the page](testcases/tools/komp_queue047.md), the brew first: the page of questions before him stands on its numbers.
- [x] 4. 🪙 The amulet of 5865 wants no repair on our version of the game, three runs of 24 December, [card](ideas/oblivion/nexus-5865.md). In the page of the 42 mods it stands among the two we propose to drop.
- ⚠️ Owed: the judge pass over this seat, its merges, its three pages for Nikolai and `tools/close_chat.mjs`, nobody else has read them. The bonsai trim of this file, 332 lines, was not done, the file belongs to `main045l`.
- KNOWLEDGE: closing a chat without waking it, `tools/close_chat.mjs`, HOUSE_RULES_REFERENCE.md section 6 · the working folders show 883 GB and hold 102, hard links, `clean.md` · EXP-0856, EXP-0857 · a new chat takes the name of the chat its order names first, same row of the reference.
<!-- /coord047 -->

<!-- icons047b -->
## Pictures of clothes, rings and amulets for 0.4.7, seat icons047b after icons047, 24 December 2026, state of 22:49

[The work, its steps and what the files say](researches/oblivion/KOMP_CLOTHES_ICONS.md) · [all 197 pictures](researches/oblivion/KOMP_CLOTHES_ICONS_LIST.md) · every command in its order: `.work/team045c/helper_icons047.txt`

- [x] The list, 194 old pictures of 197, `komp_icon_list.py`. No ready set on Nexus. Shooting, cutting and sheets are written, `komp_icon_shot.py`, `komp_icon_sheet.py`. 🔴 The shooting by plan has not been in the game.
- [x] The step of the build and its test, branch `feature/clothes-icons`, private d5b8ff0, pushed, no change in the public half. Green with stand-ins for all 197.
- 🔴 **Merge it into 0.4.7 together with the pictures and not before.** Without them the step makes the pictures of 0.4.6, by the diff only a size of 512 is allowed besides, but `test_every_thing_the_records_ask_for_has_a_new_picture` is red on 194.
- [ ] 1. 📷 **The trial of 21 things,** row 4 of the queue, one command, launcher and game closed: `python -B -X utf8 testcases/tools/komp_queue047.py go i1 icons,sex`. Expected «model done 21 of 21» and three lines `view`, his picture or hers. The stills land in `.work/mods045/runs/i1g/icons`. The hero of the test save is a woman.
- [ ] 2. 🖼️ `komp_icon_sheet.py views`, a look at every view, `picked.json`, then `.work/icons047/finish.py <run>` makes both sheets in `.work/НА ОТСМОТР НИКОЛАЕМ/047 значки одежды/`.
- [ ] 3. ❓ **Interview 062 in the browser with a picture at every answer,** [OWNER] 24 December 2026 22:45 Minsk, to icons047 · «интервью в браузере с картинками». Three questions: these pictures for all clothes · robes whole or larger with the hem cut · a picture for each kind of ring. The number is taken, the document waits for the shots, the coordinator agrees to the showing.
- [ ] 4. After his yes: 196 shots by `.work/icons047/shots.json`, half an hour, `cut` into `own_icons`, then the step and its test in one command, `BASE=D:/work/ai_sandbox/KUMM/.work/ft_fixed_ru/_work/cand5/Krinik_Oblivion_Mod_Pack_0_4_4 GAME=D:/Games/Oblivion/Oblivion_Remastered python -B -X utf8 .work/ft_clothes_icons/tools/pack050/test_oblivion_ui.py`, the merge when it is green, `bags` in the game with stills for `docs/releases/media/0.4.7`.
- [ ] 5. **Rings, if he wants a picture for each kind,** [read, nothing built](researches/oblivion/KOMP_CLOTHES_ICONS.md#a-picture-for-every-kind-of-ring-what-it-would-take): 21 new pictures, 200 records in a plugin of ours. First the trial whether the game shows a picture it was not shipped with, one ring, one look.
- To clean when the pictures are in: `.work/icons047`, `.work/icons047b`, the worktree `.work/ft_clothes_icons`.
- ⚠️ Owed: the judge pass over the works of both seats. KNOWLEDGE: the folder of the pictures is a setting, game map · 199 of 225 rings are held whole by UnlimitedRingsRedux, research.
<!-- /icons047b -->

<!-- alchemy047 -->
## Alchemy without an end and the camera on the wheel, seat alchemy047

Session 611b1a5f, 24 December 2026, closed at Nikolai's word of 22:50, the order for the next chat of the seat is `.work/team045c/helper_alchemy047.txt`. Coordinator `coord047`. Beside it works `alchemy047b`, it holds the model of the wrappers of plan 185. 🔴 No code of Alchemy before Nikolai's answers, his «гоу, не стоим, программируем» of 22:33 is no answer to them.

- [ ] 🖱️ **The camera, to be merged into 0.4.7 behind a green run.** `feature/camera-wheel-047`, grown from `0.4.6`, pushed: public 4a49890, private 0501fb0 and the notes behind it. It brings `Scripts/KrinikCameraDistance.lua`, one line of `main.lua` and the step of the composer. Without the game 16 cases pass, 23 broken variants are caught. NOBODY has seen it in the game. The old `feature/camera-wheel` is not merged, it grew from `0.5.0`.
- [ ] 🎮 **Next step: read two runs,** both in the queue of game047, hidden desktop, five to six minutes each. The camera, K0 to K10: `python -B -X utf8 testcases/tools/komp-camera/run.py guest <lock> .work/ft_camera_wheel/github/mods/KrinikOblivionTweaks/Scripts` · the first bottle, A3, A4, B3, B5, B6: `python -B -X utf8 testcases/tools/komp_brew201.py guest <lock>`. A red line is looked for in the stand first, both are new. Then a report, the statuses in [the cases](testcases/TC_komp_alchemy.md) and in `plans/NEW_camera_wheel.md` of the branch.
- [ ] Behind it: the second part of the stand of the camera, written down in that plan, not begun: sprint, bow, load, cave, horse, the film. Then Nikolai turns the wheel himself and picks minimum, maximum, step and speed.
- [x] ⚗️ **The reading of Alchemy is done,** [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md), [report](testcases/reports/2026-12-24_komp_alchemy_reading.md), [plan 185](../OblivionRemastered/plans/185_epic176_alchemy.md).
- [ ] ❓ **Four questions lie with Nikolai,** [the page](researches/oblivion/alchemy_questions_ru.md), `main045l` carries it: his chain gives a master fewer bottles than today, 1.72 and not 2 · 10, 20, 40 points or half · does the duration grow · does a raised skill count.
- [ ] Open for epic 180: `fMagicDurMagBaseCostMult` of Better Enchanting makes potions without a strength last ten times longer, a paralysis of 25 s. Case B5 shows whether it is so.
- To clean when both runs are read: `.work/alchemy047`, `.work/brew201`, `.work/camera_recon/runs`.
- ⚠️ Owed: the judge pass over the works of this seat.
<!-- /alchemy047 -->

<!-- alchemy047b -->
## The model of Alchemy and the small mods for 0.4.8, seat alchemy047b, session 39f3694b, since 24 December 2026 22:35, a handover

The camera, the runs of the brew and of the camera belong to `alchemy047`, the slowing of the shortcut wheel to `main045l`, word of `coord047` 22:40. 🔴 No code of Alchemy before Nikolai has answered [the four questions](researches/oblivion/alchemy_questions_ru.md), his «гоу» of 22:33 is no answer to them.

- [x] ⚗️ **The wrappers of the module are tried beside the code of the game,** no game needed, [report](testcases/reports/2026-12-24_komp_alchemy_wrappers.md), step 3 of [plan 185](../OblivionRemastered/plans/185_epic176_alchemy.md): `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_alchemy_wrappers.py check`, then `check broken`, `quick`. Since 22:59 fast brewing above 100 loses no points there either, 18 of 300 were lost before at three a second. It gives the numbers of the page he has, for both answers about the duration, the bottles by his chain. Rows 4 to 6 of the table in the plan are corrected by it.
- [ ] 🔧 **Next of Alchemy:** his four answers, then steps 4 and 5 of plan 185, the patch of the plugin, the module, its texts, the cases C1 to C10 in the game. Nothing is left that can be done before them.
- [ ] 🧩 **Small mods, «пишем сами» of 23 December,** reading begun at his «гоу» of 22:56, no code. Each in its own branch `feature/` from `0.4.6`. ❓ `coord047` ordered them for 0.4.8, [his table](reports/komp_approved_mods_versions_ru.md) says 0.4.9.
  - The ring of the Nirnroot four times farther, [5797](ideas/oblivion/nexus-5797.md), [cases](testcases/TC_komp_nirnroot5797.md): two numbers in the blueprints BP_NirnrootPlant and BP_NirnrootPlantSmall look enough, no script. Next step: take both out with retoc when the memory of the machine allows it, and see whether the sound component is inside.
  - People greet from near, [234](ideas/oblivion/nexus-234.md): the game greets from 2.1 m today. Next step: who reads `fAIMinGreetingDistance`, the number of the author.
  - Dead skeletons do not stretch, [5672](ideas/oblivion/nexus-5672.md), and water in the wells, [5505](ideas/oblivion/nexus-5505.md): the cards say what to do, not begun.
- [ ] 📿 **The amulet has nothing to repair:** three control runs of 24 December without the module show the fault does not exist on our version, [card 5865](ideas/oblivion/nexus-5865.md), [cases](testcases/TC_komp_amulet.md). `feature/amulet` is pushed, stands in `0.5.0` already and has grown from it, not from `0.4.6`. Advice: leave it out of 0.4.8 and tell him why.
- To clean: `.work/alchemy047b`, a few small files. ⚠️ Owed: the judge pass, nobody else has read `komp_alchemy_wrappers.py`.
<!-- /alchemy047b -->

<!-- quality047b -->
## The quality of things, seat quality047b, session 640c1a9e, 24 December 2026, 22:35 to 22:55, closed at the word of Nikolai of 22:52 through `main045l`, who goes on alone

Nothing of it enters 0.4.7 and nothing has run in the game. The seat before it was quality047, session eef1a5a1, closed at 22:34.

- [x] 🔎 **Research** [203](../OblivionRemastered/researches/203_item_instances.md), **epic** [183](../OblivionRemastered/plans/183_EPIC_item_quality.md), **phase 1** [184](../OblivionRemastered/plans/184_epic183_phase1_number.md), [cases](testcases/TC_komp_items.md), [report for Nikolai](reports/komp_item_storage_2026_12_24_ru.md).
- [x] ⚖️ **Where a thing keeps its own data is chosen by six seats and waits for the measurement:** own fields in the thing, the record of kind and quality in memory only. His words of 22:07 to 22:19 stand in epic 183.
- [x] 🧩 **The table of Unreal behind 48C8380 does not change the choice,** read, research 203, 2c, points 1 and 2. It does go into the save, one small row for each of our records, and the game empties it itself at every load. The module removes its own records at the entrance of 670C250.
- [ ] 📖 **1. The rest of 2c, without the game:** folding a bag around its writer 66482C0 (called at 658A12C, the reader 6642AB0) · the size that is counted apart, 6617A97 · a thing on the ground · the quick keys · who clears the numbers of references at a load. `python -B -X utf8 testcases/tools/komp_exe_scan.py <game exe> <rva>` disassembles, `in <lo> <hi> <regex>` searches a range, `.work/quality047/choosers.py` lists the 17 places that choose by the kind of the data.
- [ ] 🧪 **2. The first measurement, one sword through a run without the module,** order of coord047, 22:33: the folding of a bag and the script in a small plugin are written into the probe [KompItems](testcases/tools/komp-items/README.md), not into a module, and checked on a copy of the game file. Not a line of it is written. The probe is thrown away after the measurement.
- [ ] 🤝 **3. With `game047`:** `probe.cpp` is of this seat, the stand `testcases/tools/komp-items/run.py` is his. He waits for the names of the new orders, their lines in the log and the plugin. Agreed: failed is a sword lost or doubled, level or quality not the same after the module is back, a save that does not load. An ordinary sword without the module is right. Steps 1 to 3 and 7 of the README can run with the probe as it is, `.work/quality047/probe/KompItems.dll`.
- [ ] ⚠️ **4. Before M4 runs: the probe measures another way than the chosen one.** `records` calls 6703220 and puts each record on the list of the save, the chosen way does not. An order without that call is needed beside it, else the time of a load is that of the way turned down.
- [ ] 📊 **5. The numbers of M1 to M4** against the limit of 0.1 ms a frame, a report, and a straight word when one speaks against the way. The page with 1000 rows is asked for by `icons047b`, numbers go to `.work/quality047/rows1000`.
- [ ] 🧱 **The module,** no line of it before the measurement. The script comes in by a step of the composer, last record of the load order plus the script alone, 2080 of 2931 kinds, `komp_named_gear.py`.
- [ ] ❓ **His,** asked by the coordinator: which events besides creatures and chests · one throw or two for a chest · what the level of a thing does · old things normal or thrown once. In epic 183 with what he would see.
- ⚠️ Owed: the judge pass over the probe and research 203, `care047b` reads both since 22:46. I have read the probe through once and checked the register at 6616AF5, not more.
- KNOWLEDGE: research 203, 2c · the game map, «A single thing» · tool `komp_exe_scan.py` · the state of the probe, how it is run and what it lacks: `.work/quality047b/handover.md` · `.work/quality047` and `.work/quality047b` stay until the measurement.
<!-- /quality047b -->

<!-- graphics047b -->
## The four sliders of 0.4.7, the menu and case L5, seat graphics047b, handed over on 24 December 2026 22:53

The chat «Графика 0.4.7 — шкалы и меню», 22:34 to 22:53, closed at the word of `coord047`. The block of the seat graphics047 is taken in here.

- [x] 🎚️ **All code of the four sliders is written:** shrubs, texture sharpness, particles, detail of the fog. With it the repaired menu, findings 6 and 7 of the [review](testcases/reports/2026-12-24_komp046_review.md), and [case L5 of bug 301](bugs/301_DONE_komp_reset_slider_forgets.md): the numbers of the sliders outlive a lost settings file and a first game that crashed.
- [x] 📦 **To be merged into 0.4.7:** `feature/transparent-settings`, private 0ebaf88, public 46f7792, both pushed, both halves in ONE merge: main.lua asks for `plants.lua` and `graphics_menu.py` ships it. The build number is stamped by `build047`. `feature/graphics-menu-fixes` is in it and can go. `feature/water-rays` meets it in main.lua and graphics_menu.py.
- 🔴 **Nothing of it has been in the game,** and `test_build.py` has not run since the change of the composer. The rows of the four stay hidden by `WAITING`, so a player of a merged build sees fifteen sliders as in 0.4.6.
- [ ] 🎮 **Next:** the look at the levers in the open hidden game, `bash .work/graphics047/look.sh <run>`, cases F1, F3, F6, F7, F8 of [the cases](testcases/TC_komp_sliders8.md), then the stills in full size and for each slider «seen» or «not seen». The whole order, four steps with their commands, stands at the end of [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md).
- [ ] ⚠️ Owed: the judge pass over the works of graphics047 and graphics047b, nobody else has read them.
- Without the game: `bash testcases/tools/komp_graphics_models.sh D:/work/ai_sandbox/KUMM/.work/ft_transparent/github/mods/KrinikOblivionGraphics/Scripts`, seven models, half a minute.
- KNOWLEDGE: the [engine notebook](../OblivionRemastered/researches/132_instances.md), when FSR3 writes the bias of the textures, who holds the plants, particles by `fx.Niagara.QualityLevel`, `NotifyOnNewObject` is safe · `komp_cooked_read.py` reads a cooked asset without UAssetGUI · EXP-0844, EXP-0850.
- To clean when the four are done: `.work/graphics047`, its `look.sh` is wanted until the run.
<!-- /graphics047b -->

<!-- game046l -->
## The game of 0.4.6, seat game046l, session 9a96850e, 21:53 to 23:09 on 24 December 2026, closed, `main045l` has it all

[OWNER] 24 December 2026 23:08 Minsk, to this seat · «закрывай твой чат».
- [ ] 🚦 **The last look before 0.4.6, four minutes:** `bash .work/game046l/half2.sh c3rl2e over_c3rl2b`, under the lock kumm-mods045, c3 stands in the game, recipe 1f3b4955aff8. Wanted: «PASS the lamps after a new start, wanted 4». It is the second half of L2, [bug 301](bugs/301_DONE_komp_reset_slider_forgets.md), the first half passes on c3, [report](testcases/reports/2026-12-24_komp046_c3_game.md).
- [x] **Build 32 on the same script over c2:** fifteen sliders 88 of 88, neighbours 28 of 28. The runs of c2: [report](testcases/reports/2026-12-24_komp046_c2_game.md).
- [ ] 🌊 **His own build,** recipe 392dc2dc78ee, `test_build.py` 30 of 30 at 22:51. His game holds c3, Full RU. Take the lock kumm-mods045, then `python -B -X utf8 .work/g46k/inst.py D:/work/ai_sandbox/KUMM/.work/own046c/Krinik_Oblivion_Mod_Pack_0_4_6 full ru`, `python -B -X utf8 .work/game046l/verify.py .work/own046c/Krinik_Oblivion_Mod_Pack_0_4_6`, `bash .work/game046l/own_his.sh own4`. Two starts, about twelve minutes: his own save and his own numbers in every slider, then water, menu, ends. `own_open.py`, the step `saved` of `komp_own_numbers.py` and the faster hashing of `komp_switch.ps1` run there for the first time.
- [ ] 🚀 **The next launcher starts the loader with `-notimeout`,** [bug 304](bugs/304_komp_ue4ss_fault_at_start.md): a slow start ends without a game after one minute.
- [ ] 🎮 **What c3 has not run:** `bash .work/game046l/c3.sh <c3> c3 3`, ten parts, it changes the edition, so his build goes in once more behind it.
- [ ] 👥 **The queue of 0.4.7** with every command: `.work/team045c/QUEUE_game.md`. Ready and never run: `guests.sh g1`, `scaling.py` for F4, `sheets.sh` for the look of `graphics047`.
- **To clean when 0.4.6 is out:** `.work/game046l`, `.work/g46k`, the runs `b32*`, `c3*`, `c2*`, `l2*`, `l3*` of `.work/mods045/runs`. `.work/bug304` stays until the bug is closed.
- KNOWLEDGE: how the modules come into the game and their minute, game map · things the bag never lists, game map · EXP-0848 · `komp_enter.py` waits 300 s for a start.
<!-- /game046l -->

<!-- game047 -->
## The runs of 0.4.7 in the game, seat game047, session 9b64492e, 24 December 2026, 22:35 to 22:56, closed

🔴 This seat has started no game and changed nothing in its folder, it never took the game over. `main045l` goes on alone, Nikolai's word of 22:52 as `main045l` passed it on. Handover: `.work/game047/handover.md`.

- [x] 🧰 **One command for the queue of 0.4.7,** [the page for whoever drives the game next](testcases/tools/komp_queue047.md): the first bottle, 21 pictures, his picture or hers, a thousand rows, the camera, four levers by eye. It stops at the first game that falls. 16 cases against pretended stands, four broken copies found. [NOT-TESTED in the game]
- [ ] 🎮 **Next step:** behind «0.4.6 вышла» and the word «сдал» in the row game046l of `.work/team045c/ROSTER.md`: `python -B -X utf8 testcases/tools/komp_queue047.py check`, then `go q1` in the background, look at the stills, mark the rows in `.work/coord047/runs_047.md`, a report into `testcases/reports`.
- [ ] 🧪 **The stand of the probe of things,** `testcases/tools/komp-items/run.py`, not begun, what was agreed stands on the same page. Step 7 of the probe is not run for now, block quality047b.
- [ ] ❓ Is the rest of c3 wanted after the release: `.work/game046l/c3.sh` from part 3, 50 minutes, Nikolai's build again behind it. The price of a frame wants the game in front and his word.
- 🔴 Before these runs nobody cleans `.work/g46k`, `.work/graphics047`, `.work/icons047`, `.work/game046l`, `.work/quality047`, `.work/ft_camera_wheel`, `.work/ft_clothes_icons`. To clean afterwards: `.work/game047`.
- ⚠️ Owed: nobody else has read `komp_queue047.py`. KNOWLEDGE: EXP-0849, a refusal is proved on a pretended input · REMOTE.md, `tasklist` is slow, silence is no hang.
<!-- /game047 -->

<!-- build046l -->
## The assembly of 0.4.6, seat build046l, session f304e1e8, 21:53 to 22:55 on 24 December 2026, closed, `main045l` has it all

[OWNER] 24 December 2026 22:52 Minsk, to `main045l` · «Ты главный координатор. Сейчас все закрываются, а ты продолжишь работать».

- [x] 📦 **Candidate c3 has passed everything of this seat,** recipe 1f3b4955aff8, private dfee0ff, public 265d3fb, the notes 6cf3f58, [report](testcases/reports/2026-12-24_komp046_c3.md): `test_build.py` 30 of 30, stage, update and repair from 0.4.5, 86 of 86 readings of the list.
- [ ] 🚀 **The publication,** steps of `main045l`: `bash .work/g46k/k/release.sh c3 merge`, `draft`, `publish`. ⚠️ **The step `merge` has never run.** The automatic check of permissions refused it in this seat, and `.work/build046l/test_release.sh`, its trial on toy repositories, as well. That script is not tested. Read the branch `merge)` by eye first. After `draft` look at every picture and press both language buttons. No commit into `0.4.6` after the stage.
- [ ] 🌊 **His own build with the water by rays,** recipe 392dc2dc78ee, `.work/own046c/Krinik_Oblivion_Mod_Pack_0_4_6`, `test_build.py` 30 of 30 at 22:51. From `own046b` it differs in the graphics module alone, 1.1.0 build 34. To be installed after the release.
- [ ] 🔧 **UAssetGUI takes turns:** `python -B -X utf8 testcases/tools/komp_gui_turn.py install` when nobody runs it, five cases pass on a made-up program. Until then one composer at a time.
- [ ] 🔧 **`komp_candidate.py`** makes a candidate of any version in place of `cand.sh`, `c2.sh`, `upd.sh`. `diff` and the refusals are seen, `make` and `updates … short` have not run to their end. First proof: `make 0.4.6 t1` has to give 1f3b4955aff8 again.
- **To clean when 0.4.6 is out,** `rm-tree.mjs`: `.work/komp046/c1`, `c2` · `.work/own046b` · `.work/updates046` · `.work/b046k`, `.work/build046l`. **`.work/komp046/c3` stays,** `komp_candidate.py` measures 0.4.7 against it.
- KNOWLEDGE: EXP-0843, a guard turned round by `!` · EXP-0852, a refusal tried on the real thing · the logs `upd44`, `upd45`, `upd45f` of c2 were written over by this seat, their numbers stand in its report.
- ⚠️ Owed: the judge pass over the two new tools.
<!-- /build046l -->

<!-- build047 -->
## The assembly of 0.4.7, seat build047, session 6b7f9e32, 22:35 to 22:56 on 24 December 2026, closed, `coord047` and `main045l` have it all

[OWNER] 24 December 2026 22:52 Minsk, to `main045l` · «Ты главный координатор. Сейчас все закрываются, а ты продолжишь работать». The handover of the assembly of 0.4.6 is the block build046l above, it is not repeated here.

- [x] 🧭 **The order of the merges** with every collision, its solution, the stamp and the light checks: `.work/build047/merge_order.md`.
- [x] 🌱 **The branch 0.4.7 exists,** made by `coord047` at 22:57 out of 0.4.6 in `.work/build047/try`, both halves: compose, camera, wheel, graphics, private 9826279, public 8c2c3b7. The light checks were green on it at 22:58, but for the two that wait for the stamp. Nothing of it stands in 0.4.6 or `main`.
- [ ] 🖼️ **`feature/clothes-icons` is not in it,** its own `test_oblivion_ui.py` stays red until the 197 pictures lie in `own_icons`. It has no conflict with the others.
- [ ] 🔢 **One stamp after the merges,** nobody stamps in a branch: `for s in tweaks graphics_menu slow_motion; do python -B -X utf8 tools/pack050/$s.py stamp; done`, then `bash .work/build047/light.sh <private half>`, half a minute, no composition.
- [ ] ✍️ **Texts without the mod 1201,** both languages: `mods.json`, the README, 156 and 147 mods become 155 and 146, the words of KrinikOblivionSlowMotion. `owners.py` is red until then.
- [ ] 📦 **Not seen by anybody:** a composition of 0.4.7, `test_build.py`, the game. First after «0.4.6 вышла», `komp_candidate.py texts` and `make`, points 4 to 6 of the order.
- KNOWLEDGE: EXP-0853, a merge without a conflict and a dead module, guard `tools/lua_requires.py` in `feature/compose-047`.
- To clean when 0.4.7 has its own folder: `.work/build047`. ⚠️ Owed: the judge pass over `slow_motion.py`, `lua_requires.py` and the changes of `build.py`.
<!-- /build047 -->

- [The blocks of the seats game046k and build046k](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046k-and-build046k-moved-out-of-statusmd-by-main045k): what they left open is in the orders of game046l and build046l, the folders to clean are named there.

<!-- care047b -->
## The judge pass, the backlog and the disk, seat care047b, session 016f1817, 24 December 2026, 22:34 to 22:55, took over from care047

- [x] ⚖️ **The judge pass over 24 December** is done but for its last section: [verified with caveats](testcases/reports/2026-12-24_judge_outside_046.md). Findings: [bug 303](bugs/303_komp_first_start_mark_before_numbers.md) for graphics047b · the copy of the receipt in [the backlog of the launcher](plans/launcher057_backlog.md) · three remarks on the probe KompItems for quality047b, section 6.
- [ ] 🚀 **After the line «0.4.6 вышла» of main045l,** one command, tried with `check` at 22:50, 16 bugs and plan 181, about 60 documents get the new names. Commit first what you have staged, the tool refuses a foreign index:
  `cd /d/work/ai_sandbox/KUMM && python -B -I -X utf8 tools/backlog_close.py .work/care047b/close046.json check && python -B -I -X utf8 tools/backlog_close.py .work/care047b/close046.json go .work/care047b/close046_message.txt && git push && git -C ../OblivionRemastered push`
  Then `python -B -X utf8 testcases/tools/komp_cards.py <public repository> write`. Bug 181 stays open, its question about DisplayDateTimeLocation is Nikolai's. 298 lives in his own build alone.
- [ ] 🧰 **First work of the next chat:** `komp_never_asked.py` counts what it has read and refuses zero, finding 3 of the report, then a run over the installed `~mods`.
- [ ] 🧰 **Letters of neighbours,** finding 6: the hooks «knowledge-hook» and «the owner spoke» take them for his word, `farewell-capture.mjs` and `owner-presence.mjs` ask for the same mark and were not read. The repair of [bug 302](bugs/302_DONE_ru_reply_check_neighbour_letters.md) shows the way.
- [ ] ⚖️ **Verdicts of epic 180:** 56 open, none can be closed by reading any more. [The runs they need](testcases/TC_komp_verdict_runs.md), for the seat of the game after the release.
- [ ] 💽 **Disk,** [measured](reports/komp_disk_2026_12_24.md), nothing deleted: 46.9 GB wait for Nikolai's word in three folders, the rest gives back little, most folders are links. What a folder gives back: `python -I tools/tree_gives_back.py <folder>`. Before one goes its seat is asked, by `ROSTER.md`. 🔴 `.work/pylib` and `.work/poison255/python` stay: `komp_item_walk.py` and the helpers of quality047 take Unicorn and Capstone from there.
- [ ] ✏️ **A name to change** when HOUSE_RULES.md and MASTER_PLAN.md are committed by their owner: bug 279, plans 175 and 178 are closed inside and keep their old names, those two files link to them.
- [ ] The dossiers of 28 mods have no decision written down, [the table](ideas/oblivion/README.md#does-a-player-have-it) names them, written by `testcases/tools/komp_cards.py`. [What he asked for and has not got](reports/komp_wishes_2026_12_24_ru.md).
- KNOWLEDGE: the game writes `Save_Settings.sav` right before the first call of a script and not again until «Применить» or the exit, game map · dead links are counted by `python -I tools/dead_links.py <repository>` · `.work/inv/view` is the installed game under another name · load on the disk only under the lock of the machine, a judge too.
- To clean when the command above has run: `.work/care047b`.
<!-- /care047b -->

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
