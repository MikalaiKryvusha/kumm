# KUMM — Current Status

## 25 December 2026 · Launcher integration and early pack development

[OWNER] 25 December 2026 00:10 Minsk «какой кандидат 0.4.7? только что выпустили 0.4.6». Pack 0.4.7 is in active development. The c1 folder is an internal integration build for launcher tests. It has no release-candidate status. 0.4.6 remains the published version. No release preparation or publication follows from these checks. [OWNER] 00:11 Minsk «да, рано готовить релиз. Работаем. Пишем планы, реализуем фичи, тестируем». Current feature work uses the [camera plan](plans/87_camera_wheel.md). [Camera findings and remaining checks](testcases/reports/2026-12-25_camera_wheel.md) are in feature/camera-wheel-047. The internal package predates the new camera. Seven guarded development runs, last w0044, all with normal exit. The camera row now reports PARTIAL for the physical button and end-to-end frame cost. Keep those open. [K14–K16](testcases/reports/2026-12-25_camera_continuity.md) passed for world-map zoom, a cold restart from the saved distance and Wendelbek. Next independent inputs include a book, a same-process reload, death, sprint, aiming, swimming and riding. These tests run a temporary module and keep the installed version unchanged.

**Owner's game.** Personal 0.4.6 Full RU with ray-traced water is installed and verified on the owner's save. Keep this build in place after any release check. [Run and handover](testcases/reports/2026-12-24_komp_owner_rays.md). Recognition was stopped by request. The two Claude coordinators hit the five-hour limit after the release. Earlier instructions in `.work/team045c/handover_main.md` and `.work/team045c/handover_047.md` are superseded here.

✅ **[Pack 0.4.6](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.6) is public since 23:15:27,** «Latest», [report](testcases/reports/2026-12-24_komp046_release.md). Private dfee0ff, public 6cf3f58, main and v0.4.6 of both halves name them. Plan 181 and 16 bugs are closed.

**Where to continue:**

- [x] 1. Personal build `.work/own046c` installed. Receipt `392dc2dc78ee`, 828 files. Water setting and hardware rays both 1 on load. The public build `1f3b4955aff8` lacks the module.
- [ ] 2. Launcher **0.6.0**, [bug 304](bugs/304_komp_ue4ss_fault_at_start.md). [OWNER] 24 December 2026 Minsk, 23:21 «Манифест - наше ДНК». The pack supplies configs and flags. The launcher validates and applies them. The [first phase](testcases/reports/2026-12-24_launcher060_manifest.md) of [epic 84](plans/84_EPIC_launcher060.md) is verified. [Integration evidence](testcases/reports/2026-12-25_launcher060_integration.md) covers the test pack, the eight variants and interruption on update and removal. The real slow-loader main menu remains open. Keep the 35 MB update as is.
- [ ] 3. 🗓️ **0.4.7,** [plan 182](../OblivionRemastered/plans/182_komp047.md), merged in both halves, private a227bbd, public f0dacd7, folder `.work/ft_047`. The mod list, 47-page guide and instructions passed their checks. Internal test package c1 includes the merged camera, graphics and shortcut wheel changes. Alchemy, clothing and jewellery icons, item research, gameplay, performance and release evidence remain open. See plan 182. The order: `.work/team045c/handover_047.md`, section 3. The runs: `komp_queue047.py`, and for the slow wheel [W1 to W8](testcases/TC_komp_wheel_slow.md).
- [ ] 4. ❓ **To hear from Nikolai:** [four questions of Alchemy](researches/oblivion/alchemy_questions_ru.md), before him since 22:29, no answer, no code of Alchemy before it. **To bring to him:** [the 42 approved mods by version](reports/komp_approved_mods_versions_ru.md) with its questions. Film 3 and the original voice archives remain. Two redundant voice extracts were deleted after archive verification.
- [x] 5. [Disk D and merged branches](testcases/reports/2026-12-24_komp_owner_rays.md). 33 local branches retired, 37.64 GiB net gain. 261 unique saves archived in `.work/saves_kept_20261224`, 32 archives protected in the library. Both 0.5.0 branches now contain released main.
- [ ] 5a. 🧱 **How a thing keeps its properties is decided by the team** and told to him at 22:33, [the decision](reports/komp_item_storage_2026_12_24_ru.md): fields in the thing itself, the record of its quality in memory alone. Final after three measurements in the game, no module before them.
- [ ] 5b. 📋 **What he has asked for and has not got,** [the list](reports/komp_wishes_2026_12_24_ru.md) of `care047`, he has the link. 42 mods he approved are in no release: the proposal which version takes which of them is written, point 4.
- [ ] 5c. ❓ Without an answer: three questions of Alchemy, below · one ring drawing for 225 rings, `icons047`, the records could be split.
- [ ] 6. ⚖️ **[Epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3:** [verdicts](ideas/oblivion/VERDICTS.md), 57 keep, 13 repair, 2 take out, 84 open, `komp_verdicts.py` checks it. tour_1002 has no still, the game fell before the first one.
- [ ] 7. 🎬 **The page of 0.4.5:** the Russian map with the cursor, blocks docs056 and game045d. Four promises wait for a run: `sounds`, `unvoiced`, `guard`, `noise`.
- [ ] 8. 🚀 **The next launcher,** branch `feature/launcher-dead-ends`, 13be06e, folder `.work/launcher057`, [backlog](plans/launcher057_backlog.md). Checked on the built EXE in both languages on a hidden desktop. Version 0.6.0, development only.
- [ ] 10. **Open points of two closed seats,** [in the history](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046i-and-game045d-moved-out-of-statusmd-by-main045j): pictures and films for the page of 0.4.5, five settings of Better Enchanting, folders to clean, `.work/sliders8` and `.work/icons293` among them.
- [ ] 9. Keep launcher056 for komp_candidate.py, cand5 and komp041/_work/full05 for baselines, OblivionRemastered/_work and .work/m166/fonts for current work. Review pending run folders when the corresponding reports close. Keep original media and archive sources.

🔴 **His game always holds the newest build with every work in it,** rule 47 of HOUSE_RULES_REFERENCE.md, and on his screen only a build with his water by rays. `turn.py back` to an older pack is never the end of a run.

**Public:** pack [0.4.6](testcases/reports/2026-12-24_komp046_release.md) and launcher [0.5.6](testcases/reports/2026-12-24_launcher056_release.md), both of 24 December.

**His words on 0.4.6,** verbatim in [plan 181](../OblivionRemastered/plans/181_DONE_komp046.md): 15:44 no hurry, the more goes in the better · 15:57 🔴 no repair of the reflections, the water by rays lives in his own build alone · 16:19 the menu «Графика» needs no show, «Не обязательно, я тебе верю». His own eye has not seen its last build.

❓ **For Nikolai, no hurry:** the repair of the dungeons, [bug 290](bugs/290_DONE_komp_threat_level_of_dungeons.md), is in 0.4.6, he may take it out · may TesSyncMapInjector leave, [card](ideas/oblivion/nexus-1272.md), may AAA_EOBHookPad, may DisplayDateTimeLocation, [bug 181](bugs/181_komp_clock_widget.md), the advice is yes three times · the middle mouse button locks the camera on an enemy, on by default · «Исправленная ваниль» gets one thing in 0.4.6, the button «Отзыв» off the second thread · the number of the next launcher · the ear: 5720, 5728, 5689, 4957, 5874 · horses in the generator, the advice is to leave them out · the weather in the launcher, [idea 38](ideas/oblivion/38_launcher_snow.md) · whether the skills go into 0.5.0 · Russian names for spells and potions, [bug 173](bugs/173_komp_altar_name.md). · in the menu «Графика» the long names of rows are cut two letters earlier than on the page of the game, does it disturb him.

**After it, agreed with him, no code begun:** 🎨 [the quality of things](ideas/oblivion/37_item_level_and_quality.md), it needs an epic plan · 🧠 [skills without an end](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), one skill in a version from 0.4.7 on. 🔴 Every mechanic of a skill is talked over with him before any code, his word of 24 December 17:48.

⚗️ **Alchemy, the first skill, its mechanic is agreed** and stands with his words in epic 176: strength by our logarithm the whole way from 0 · the first bottle always, with the perk the others by the chain, Alchemy / 2, Alchemy / 3 · experience for every bottle 5, 10, 20, 40 for one, two, three, four herbs, one herb leaves the kettle later. How the game counts a potion is read, [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md), the page with both curves is `researches/oblivion/alchemy_growth_ru.html`. Asked at 18:11, no answer yet: does the duration grow with the strength, does an effect that raises Alchemy count. 🔴 Read in the code on 24 December, `68A2CF0`, by `build046j` and once more by `main045j`: a level costs (factor x skill) ^ exponent, not factor x skill ^ exponent. So the tables of brews he chose by are too high, 5920 is 2384. And Alchemy and the skill of the smith stop at 100 in Full, `SkillMaxAlchemy` of SimpleUncappedSkills.esp, the README of 0.4.6 is being corrected. His numbers stay as his word, case A1 of [the cases](testcases/TC_komp_alchemy.md) passed in the game on 24 December 2026 18:59: the price of all 21 skills agrees with the code to the hundredth, none with the old formula. The true table went to him at 19:00: from 25 to 100 today 2384 brews, by his numbers 806, 403 and 201, by half of them 1612, 806 and 403, which is near to what he had been shown. Asked: his numbers or half of them. Raising that one number lets the skill grow on the page of the hero alone: the mod keeps the own skill at 99 and the strength of a potion reads the own skill, [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md). To be read before code: who gives the experience of a brew, who reads the four `Alchemy…DoubleCraftChance`, whether a master brews from one herb.

🗓️ **0.4.7 is agreed,** [plan 182](../OblivionRemastered/plans/182_komp047.md). [OWNER] 24 December 2026 20:21 Minsk · «берем»: Alchemy · the other four sliders, their levers in [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) and `researches/132_instances.md` · 197 icons of clothes, rings and amulets · the camera on the wheel · the first step of the quality of things, his words of 20:22, on one ground with the generator of things · small repairs. Four rings to be seen in 0.4.8.

**Voice:** short, at least every five minutes, he asked at 02:52 to turn the machine down. HOUSE_RULES.md and MASTER_PLAN.md hold an older uncommitted rewrite, their newest lines stand in the working copy only. He listens from another device: `bash .work/own046/speak.sh voice/<file>.txt` speaks here and sends it to him.

⚠️ Owed: the judge pass over the works of 24 December outside of 0.4.6, the seats `main045f` to `main045i`. The works of `main045j` after 20:03, the repair of bug 301 and the joins of `feature/water-rays`, have been read by nobody else.

⚠️ Owed by `main045k`: the judge pass over its own work after 21:50, the cause and build 32 of bug 301 and the merge into `feature/water-rays`, asked of `care047` · the case L5 of bug 301 · `.work/g46k/k` (films, sheets, `release.sh`), `.work/g46k/back_*`, `.work/own046`, `.work/own046b` go after the release, `own046b` was never in his game.
KNOWLEDGE of session 1e179739, `main045l`: the pack declares and the launcher executes, rule 49 of the reference · the minute of the loader, bug 304 · the regeneration by a rule of the SDK, game map · chats take the memory of the game, EXP-0855 · the look at a release page, `komp_page_look.cjs`, section 6 of the reference.
⚠️ Owed by `main045l`: nobody else has read KrinikOblivionSlowMotion 1.1.0 and its stand `komp_wheel_slow.py`, they go to the one reader of the batch of 0.4.7.
KNOWLEDGE of session 42fe4885, `main045k`: the page of graphics applies the levels anew and passes over a slider on its default, game map and bug 301 · a hidden desktop is filmed in real time in a window of 1920 x 1080, `komp_menu_film.py` · the publication asks for the pictures itself, `komp_notes_media.py`, EXP-0842 · one film for both languages, the release checklist · only the coordinator speaks, helpers talk to each other, rule 13 of the reference · a row of stands ends at the first open game, EXP-0843.
KNOWLEDGE of session 1475bc7b, `main045j`: a hidden desktop measures no price of graphics, `komp_hidden.py` · what seven numbers of the engine do, the game map · his game holds the newest build, rule 47 in HOUSE_RULES_REFERENCE.md · a saved setting without a row dies at the load, the game map and EXP-0840.
<!-- /main047 -->











- [The blocks of the seats game046k and build046k](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046k-and-build046k-moved-out-of-statusmd-by-main045k): what they left open is in the orders of game046l and build046l, the folders to clean are named there.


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
