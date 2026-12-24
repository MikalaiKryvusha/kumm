# KUMM — Current Status

<!-- main045j -->
## 24 December 2026, 18:12 · pack 0.4.6 is open, a new coordinator and a new helper · read this first

**Seats.** Coordinator `main045j` since 18:13. Two helpers since 19:46, [OWNER] 24 December 2026 19:45 Minsk · «Да, запускай еще помощника себе, даже два»: `game046k` has the game, order `.work/team045c/helper_game046k.txt` · `build046k` assembles the candidate without the game, order `helper_build046k.txt` · `build046j` finishes the merge of the sliders into 0.4.6 and closes. No third. ⚖️ The independent reader of the whole batch is at work since 20:04. [OWNER] 24 December 2026 20:02 Minsk · «да, это твоя обязанность судить код». So one independent reader for every large batch before its release is the duty of the coordinator and is not asked for again.

🚀 **The release of 0.4.6 comes first.** [OWNER] 24 December 2026 20:00 Minsk · «я не играть собираюсь. Мы релиз готовим», typed in the other layout of the keyboard. ✅ Candidate c1, `.work/komp046/c1/Krinik_Oblivion_Mod_Pack_0_4_6`, catalogue d3e198b4bd75, composed by `build046k` out of private 950b268 and public 17f3d4a with the fifteen sliders that work, 43.6 MB to upload. The update to it from 0.4.5 and 0.4.4 by launcher 0.5.6 passed, [report](testcases/reports/2026-12-24_komp046_c1.md). ⚖️ The independent reader has handed in, [report](testcases/reports/2026-12-24_komp046_review.md): nothing blocks, five points mended by 20:27, among them [bug 301](bugs/301_komp_reset_slider_forgets.md), a slider put back to its default forgets it at the next start, and the pictures of five robes, better in 0.4.5. Two for 0.4.7: a menu that stays locked after a failed call, a handle that is never let go. Now `build046k` composes c2 out of private a677227 and public 35916a7. Left before his word: L1 and L2 of bug 301 in the game · both editions in both languages · the update to c2 · the English pictures of the clock and of the lesson. Shrubs, particles, textures at an angle and the detail of the fog go to 0.4.7, his words: 19:56 «может и не все 8. я вижу, что ты мог неправильно параметры найти, которые ничего не меняют», 20:00 «остальные войдут в слудующую версию». Their right numbers are to be read in the code first. For the shrubs `game046k` has read it at 20:01: `foliage.CullDistanceScale` works only while the world loads and is held to 0..1, the live lever is `SetCullDistances` of the 2668 groups that carry a distance, not looked at yet. His own newest build is installed after the runs of the candidate.

**His words on 0.4.6,** verbatim in [plan 181](../OblivionRemastered/plans/181_komp046.md): 15:44 no hurry, the more goes in the better · 15:57 🔴 no repair of the reflections, the water by rays lives in his own build alone · 16:19 the menu «Графика» needs no show, «Не обязательно, я тебе верю». His own eye has not seen its last build.

🔴 **His game always holds the newest build with every work in it.** [OWNER] 24 December 2026 19:41 Minsk · «Зачем возвращать мою сборку, если мне нужна всегда самая последняя сборка» · «Со всеми наработками». So `turn.py back` to an older pack is no longer the end of a run: the end is the newest pack of the branch, today 0.4.6 with his water by rays: `.work/own046`, catalogue e43cde00c62b, composed on 24 December 2026 19:55 out of `feature/water-rays`, build 32 of the graphics module, installed by `game046k` with `.work/own046/install.py`, looked at by `look.sh own2`. The three compass files by hand go for good, the pack has held a newer compass at the same path since 0.4.5. ✅ It stands in his game since 19:59, PASS, 828 files compared. Looked at in the hidden game until 20:07, run own2: water 32 of 32, fifteen sliders and the row of the water, ends 9 of 9, menu 16 of 17, M5 late by a tenth of a second beside a composer. The composer tests of the branch: 30 of 30 at 20:04. The long call of 242 ms has its name: the press of the row of the water, once a press, in the release there is no such row. For a run: `turn.py take`, `turn.py install full ru`, at the end `turn.py back` to PASS, `turn.py give`, all in `testcases/tools/komp-mods045`. 🔴 On his screen only a build with his water by rays.

**Public:** pack [0.4.5](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.5) and launcher [0.5.6](testcases/reports/2026-12-24_launcher056_release.md), both of 24 December.

**Where to continue:**

- [x] 1. 🌊 **The menu with his water by rays stands in his own game** since 24 December 2026 17:15, recipe c698f30c6f5d, 766 files verified, the three compass files by hand stay. Hidden look: water 32 of 32, menu 16 of 17, one fade a moment late beside a busy processor, [report](testcases/reports/2026-12-24_komp_own_menu_installed.md). Open: his eye and his hand · `game046i` repeats M5 and takes the cost of the menu apart, its longest call lasts 242 ms and nobody has named it. `.work/own044` is gone, `.work/own044b` is his installation.
- [ ] 2. 🔧 **The proven repairs stand in 0.4.6** since 24 December 2026 18:07, private 4b12d7d, public a997e08, `test_build.py` 30 of 30 at 18:06, read by `main045i`: the fog, the long shirts, the second repair of the wheel, the eyes, the name of the Russian language and the icons of armour, one new picture for a man and a woman, his words of 17:08 in [bug 293](bugs/293_komp_oblivionui_armour_icons.md). No water by rays in it. Twelve pictures of our own, taken by the camera of the engine and liked by him, and the cuirass of the legion at 256 x 256 are in it. Open, `game046i`: all icons in the game, case T15. [Bug 300](bugs/300_DONE_komp_attack_cancelling.md): the mod works, six of six on 24 December 17:29, `.work/sliders8/runs/s1_cancel.out`, the first trial had pressed too early, the bug is not written to its end yet.
- [ ] 3. 🎚️ **The eight sliders,** `game046i`, last chapter of [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), stand `testcases/tools/komp_sliders8.py`, in the game since 17:39, run s1: the distance of the fog shows well, blur in motion goes by `r.MotionBlurQuality`, the shrubs are looked at again. Seen by two pairs of eyes at 18:17, stills in `.work/sliders8/runs/s1`: the distance of the fog, the shadows of lamps from near, the clouds from 16 to 128 and the blur change the picture, the shrubs and the particles change nothing, textures at an angle want a restart, the detail of the fog one more view. 🔴 The price of a frame is not known: a hidden desktop does not measure the video card, one start in front, on his word. The page of the six for him, `.work/sliders8/page/sliders_ru.html`, opened on 24 December 2026 18:20: do the shrubs leave, the advice is yes, two places and his own eye of 21 December. The particles are not asked yet, they were seen beside a fireplace alone, a fire spell and the rain are left. The first four rows stand in `feature/transparent-settings`, private 284cee5, public df407e0, tests without the game are green, the page with them was not in the game yet, [report](testcases/reports/2026-12-24_komp_sliders8.md). The blur goes by its strength, `r.MotionBlur.Scale` 0 to 1, the quality from 1 to 4 does not grow evenly. Then the menu in English, M20 and M21.
- [ ] 4. ✍️ **The texts of 0.4.6,** `build046i`, `.work/ft_046/github`, public 98d4b48: the menu, the fog, the shirts, the wheel and the typed number stand in them, `python -B -X utf8 .work/docs046/texts.py list` names what waits. Left for the release: the English pictures of the clock and of the lesson, a film of the menu, weights, builds, the printed guide, a second reader.
- [ ] 5. **The candidate** for all editions and languages, both looked at in the game, `komp_never_asked.py`, the reader, the publication on his word, [plan 181](../OblivionRemastered/plans/181_komp046.md).
- [ ] 6. ⚖️ **[Epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3:** [verdicts](ideas/oblivion/VERDICTS.md), 57 keep, 13 repair, 2 take out, 84 open, `komp_verdicts.py` checks it. tour_1002 has no still, the game fell before the first one.
- [ ] 7. 🎬 **The page of 0.4.5:** the Russian map with the cursor, blocks docs056 and game045d. Four promises wait for a run: `sounds`, `unvoiced`, `guard`, `noise`.
- [ ] 8. 🚀 **The next launcher,** branch `feature/launcher-dead-ends`, e37a064, folder `.work/launcher057`, [backlog](plans/launcher057_backlog.md). Repaired and checked on the built EXE, the window was not opened, number and release want his word.
- [ ] 9. **Disk,** 74 GB free at 10:09. To go: `.work/launcher055`, `launcher056` by `git worktree remove`, `.work/upd043` · worktrees of branches that stand in 0.4.5 · after their reading `.work/lua281`, `reshud`, `walks`, `summon`, `luacost`, `bow`, `frames`, `cameralock`, `teacher`, `threat`, `undo`, `verdicts`, `tour`, `gold`, `merge046`, `ft_lua_thread`. Stay: `cand5`, `komp041/_work/full05`, `OblivionRemastered/_work`, `.work/m166/fonts`, the mockup reads them. Since the evening `.work/inv`, `.work/lang`, `.work/m166`, `.work/fog`, `.work/trials` as well, when their reports are read.

❓ **For Nikolai, no hurry:** the repair of the dungeons, [bug 290](bugs/290_komp_threat_level_of_dungeons.md), is in 0.4.6, he may take it out · may TesSyncMapInjector leave, [card](ideas/oblivion/nexus-1272.md), may AAA_EOBHookPad, may DisplayDateTimeLocation, [bug 181](bugs/181_komp_clock_widget.md), the advice is yes three times · the middle mouse button locks the camera on an enemy, on by default · «Исправленная ваниль» gets one thing in 0.4.6, the button «Отзыв» off the second thread · the number of the next launcher · the ear: 5720, 5728, 5689, 4957, 5874 · horses in the generator, the advice is to leave them out · the weather in the launcher, [idea 38](ideas/oblivion/38_launcher_snow.md) · whether the skills go into 0.5.0 · Russian names for spells and potions, [bug 173](bugs/173_komp_altar_name.md). · in the menu «Графика» the long names of rows are cut two letters earlier than on the page of the game, does it disturb him.

**After it, agreed with him, no code begun:** 🎨 [the quality of things](ideas/oblivion/37_item_level_and_quality.md), it needs an epic plan · 🧠 [skills without an end](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), one skill in a version from 0.4.7 on. 🔴 Every mechanic of a skill is talked over with him before any code, his word of 24 December 17:48.

⚗️ **Alchemy, the first skill, its mechanic is agreed** and stands with his words in epic 176: strength by our logarithm the whole way from 0 · the first bottle always, with the perk the others by the chain, Alchemy / 2, Alchemy / 3 · experience for every bottle 5, 10, 20, 40 for one, two, three, four herbs, one herb leaves the kettle later. How the game counts a potion is read, [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md), the page with both curves is `researches/oblivion/alchemy_growth_ru.html`. Asked at 18:11, no answer yet: does the duration grow with the strength, does an effect that raises Alchemy count. 🔴 Read in the code on 24 December, `68A2CF0`, by `build046j` and once more by `main045j`: a level costs (factor x skill) ^ exponent, not factor x skill ^ exponent. So the tables of brews he chose by are too high, 5920 is 2384. And Alchemy and the skill of the smith stop at 100 in Full, `SkillMaxAlchemy` of SimpleUncappedSkills.esp, the README of 0.4.6 is being corrected. His numbers stay as his word, case A1 of [the cases](testcases/TC_komp_alchemy.md) passed in the game on 24 December 2026 18:59: the price of all 21 skills agrees with the code to the hundredth, none with the old formula. The true table went to him at 19:00: from 25 to 100 today 2384 brews, by his numbers 806, 403 and 201, by half of them 1612, 806 and 403, which is near to what he had been shown. Asked: his numbers or half of them. Raising that one number lets the skill grow on the page of the hero alone: the mod keeps the own skill at 99 and the strength of a potion reads the own skill, [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md). To be read before code: who gives the experience of a brew, who reads the four `Alchemy…DoubleCraftChance`, whether a master brews from one herb.

🗓️ **0.4.7, proposed to him on 24 December 2026 20:20, no answer yet,** each point compared with the release notes: Alchemy, epic 176 · the four further sliders, his word of 20:00, levers in [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) and `researches/132_instances.md` · 197 icons of clothes, rings and amulets, [bug 293](bugs/293_komp_oblivionui_armour_icons.md) · the camera on the wheel, `feature/camera-wheel`, written and never run · small repairs out of epic 180. Left out: the blow from hiding, it is public since 0.4.3 · [the health bar behind a wall](ideas/oblivion/npc-health-occlusion.md), he put it off himself · the generator and the quality of things, 0.5.0. Four rings to be seen in 0.4.8.

**Voice:** short, at least every five minutes, he asked at 02:52 to turn the machine down. HOUSE_RULES.md and MASTER_PLAN.md hold an older uncommitted rewrite, their newest lines stand in the working copy only.

⚠️ Owed: the judge pass over the works of 24 December, the night and the seats `main045f`, `main045g`, `main045h`, `main045i`. Their claims stand with their commands in the reports of the day, nobody else has read them.

KNOWLEDGE of session f12abe6a, `main045i`: the picture of a thing has a man's and a woman's place, how strong a potion is and where Alchemy is held at 100, the address by which code asks for a setting, in the game map · a replacement is checked by its content, EXP-0835 · how one brew and one level are counted, epic 176. Of session 6112ba81: EXP-0834, the game map, the engine notebook.
<!-- /main045j -->

<!-- game046k -->
## The game of 0.4.6, seat game046k, session 761ccda4, from 19:46 on 24 December, it took over from build046j

Order: `.work/team045c/helper_game046k.txt`, confirmed by `main045j` at 19:46. The game is this seat's, lock kumm-mods045, hidden desktop only. In the end his game holds the newest build out of `.work/own046`, not a trial and not a candidate.

- [x] 1. **His newest build stands in his game** since 24 December 2026 19:59, e43cde00c62b, 828 files verified, looked at until 20:07, [report](testcases/reports/2026-12-24_komp_own046_installed.md): water 32 of 32, 15 sliders of ours, the ends 9 of 9, menu 16 of 17. After the candidate it is installed once more, `python -B -X utf8 .work/g46k/inst.py .work/own046/Krinik_Oblivion_Mod_Pack_0_4_6 full ru`.
- [x] 2. **The call of 242 ms** is the press of the row of the water in his own build, the release does not have it, same report. Open of it: M5 once more on a quiet machine.
- [ ] 3. **Full EN:** the menu, M20, M21, N10, the lesson and the clock.
- [ ] 4. **The candidate** in both editions and languages.
- [ ] 5. **The robe 005527** on the hero beside its icon, `.work/g46k/robe.py`, not run yet.
- [ ] 6. **Alchemy,** A3 and A6 of [the cases](testcases/TC_komp_alchemy.md), last.
<!-- /game046k -->

<!-- build046k -->
## The candidate of 0.4.6, seat build046k, session 45e6e1ff, from 19:47 on 24 December, it took over from build046j

Order: `.work/team045c/helper_build046k.txt`. The game belongs to `game046k`, this seat does not start it. **The release goes before everything,** Nikolai 20:00, relayed by `main045j`: fifteen sliders in 0.4.6, the other four in 0.4.7. The code of 0.4.6 is closed since 20:02, an independent reader has it, `.work/review046/brief.md`. Whoever finds a fault in the code tells `main045j` and repairs nothing by himself.

- [x] **0.4.6 is clean and pushed,** private bdedb43, public 45843a3 with the findings of the reader. `test_build.py` Ran 30, OK at 19:48. No water by rays and no SSR in code or texts, searched. Fifteen sliders everywhere, no palace guard, `texts.py rows` 0 wrong.
- [x] ✍️ Row 104 of the README and the guide: up to 100 each point costs more, above 100 the price stays. The Russian and the English guide were read to the end. The names of our own icons are those of the game in both languages.
- [x] 📖 **The printed guide,** 47 pages, `komp_guide_check.py` 12 of 12. It was red first: with the long card about the sliders the cover ran over to a second page. `release_numbers.py guide write` writes the version alone, before the weights are known.
- [x] Performance Fix 2.0.2 is the newest and in all variants of the base. No open issue on GitHub, so 0.4.6 closes none.
- [x] 📦 **Candidate c1 stands and is sound without a game,** recipe d3e198b4bd75, private 950b268, public 17f3d4a, `.work/komp046/c1`, [report](testcases/reports/2026-12-24_komp046_c1.md). 43.6 MB go up.
- [x] 🔄 **The updates** from 0.4.5 (34 MB) and 0.4.4 (411 MB) by launcher 0.5.6 pass, 827 files each, a changed setting stays, 86 of 86 readings of the list. Not run: Fixed Vanilla over an older one, the button in the window.
- [x] ⚖️ **The reader is done,** [review](testcases/reports/2026-12-24_komp046_review.md), nothing blocks. Findings 2, 3, 4, 5, 8 and 10 are mended here, private bdedb43, public 45843a3. The marks in `actors.hpp`, `main.lua` of the manager and `portrait.lua` wait for 0.4.7, a player gets those files. Findings 6 and 7 are 0.4.7.
- [ ] 🔁 **Candidate c2 waits for finding 1,** `main.lua` of KrinikOblivionGraphics, in the hands of `main045j`, with its stamp. Then one command, UAssetGUI free and the game closed: `bash .work/b046k/c2.sh c2`. It writes the tables of builds, prints the guide, commits the public half, composes, weighs, runs `test_build.py` and the updates, Fixed Vanilla over an older one too. The whole of it has not run yet. If the weights differ from 35 and 10 MB, README and notes want the new ones.
- [ ] 🎮 c1 in the game, both editions and languages, `game046k` since 20:17.
- [ ] 🖼️ The English pictures of the clock and of the lesson, when `game046k` sends the stills: `.work/docs046/pictures_ru.py` is the pattern, `notes_pictures.py` puts them in. The mark `language` in the notes waits for Fixed Vanilla in the game.
- [ ] 🔭 **For 0.4.7:** the rows of shrubs, particles, fog detail and textures stand in `feature/transparent-settings`, private 4489225, public 06149e6, off the page by `WAITING`. Their numbers are not the right levers, what is: `132_instances.md`, two points of 24 December 2026. Its `main.lua` still keeps the mark in the settings, which the game drops: it has to take over the repair of finding 1 first.
- [ ] **Left by build046j, in the order of `game046k`:** the page and the menu in English, N10, M20, M21 · M5 and the call of 242 ms, `.work/b046j/timed.py` · three robes of `patch_fields`, `.work/sliders8/runs/j2/sheet_robes.jpg` · the brew of [Alchemy](testcases/TC_komp_alchemy.md). Four sliders and the icons are seen, [report](testcases/reports/2026-12-24_komp_further166.md). In the texts `camera_lock` waits besides.
- **To clean when 0.4.6 is out:** `.work/komp046`, `.work/updates046`, `.work/b046i`, `b046j`, `b046k`, `sliders8`. `.work/gold/t3` and `.work/lua281/t2` when the candidate stands. `ft_soul_wear` holds probes of an open work. `komp_research` 18 GB (film 3), `voice_lipsync` 16 GB and `komp043` 13 GB (until Nikolai has listened) are his question.
- KNOWLEDGE: who reads a number of the engine, `komp_exe_cvar.py`, and the four levers for 0.4.7, both in the engine notebook.
<!-- /build046k -->

<!-- game046i -->
## The eight further sliders, seat game046i, session 634a66e4, closed on 24 December 2026 at his word of 19:45

- [x] **Step 2 has run,** [report](testcases/reports/2026-12-24_komp_sliders8.md). Seen: the distance of the fog, the strength of the blur, shadows of lamps, clouds. `build046j` has taken over the branch and the order `.work/team045c/helper_game046j.txt`, his block leads. Twelve icons from the models of the game, `testcases/tools/komp_icon_shot.py` · [bug 300](bugs/300_DONE_komp_attack_cancelling.md) closed.
- [ ] ⏳ ждёт владельца, case S3: the price of a frame wants the game in front, on his screen, the coordinator main045j asks him for the time.
- **To clean when the sliders are decided:** `.work/sliders8`, `.work/icons293`.
- KNOWLEDGE of session 634a66e4: EXP-0837 · the switch of the blur is the game's own, corrected in the report, the cases, the engine notebook and the map of the game.
<!-- /game046i -->

<!-- lua046h -->
## Epic 180 and the runs, seat lua046h, session cd1f1f7b, from 12:53 on 24 December, it took over from lua046c

🔴 **Overtaken on 24 December 17:00:** bugs 292 to 296 and the fog have run, their statuses and the [report](testcases/reports/2026-12-24_komp046_trials.md) lead, not the points below. The repairs that stand in 0.4.6 moved [to the history](PROJECT_HISTORY.md#24-december-2026--repairs-of-046-moved-out-of-the-block-lua046h-by-main045i). Open of this block: the table of verdicts, `komp_tour.py` with its three parts, two iron pieces of bug 293.

- [ ] ⚖️ **[The table of verdicts](ideas/oblivion/VERDICTS.md):** 58 rows open, 79 keep, 17 repair, 2 take out. Every value of the plugins stands in the running game, 4510 of 4510, [report](testcases/reports/2026-12-24_komp180_records.md). Scripts and loader are measured, [report](testcases/reports/2026-12-24_komp180_cost.md). Armour and profiles of faces pass, [report](testcases/reports/2026-12-24_komp180_tour.md).
- [ ] 🎚️ **Eight further sliders of graphics, for the pack after 0.4.6.** [OWNER] 24 December 2026 13:30 Minsk · «все 8 добавляем». List and steps at the end of [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md). Step 1 needs no game.
- [ ] ✍️ **Texts of 0.4.6,** public 53cebc7: the bow is seen, the paragraph about a fight is gone, icons, eyes and fog stand under a mark `wait` until their runs, `python -B -X utf8 .work/docs046/texts.py list`. The items `view_*` are written when he has taken the menu. The row is called «Настроить в игре», Adjust in game, the button «Открыть», no word about enemies in the texts of the menu, his words of 13:00 and 13:03 by `main045g`.
- KNOWLEDGE: an asset is asked for by the name inside of it, map of the game · EXP-0831 · `komp_never_asked.py` asks wider now, no line LOOK over the candidate, plan 181 step 5 · `komp_swap.py put`, `test_komp_swap.py`.
- **Cleaning when the runs are accepted:** `.work/verdicts`, `luacost`, `frames`, `fog`, `trials`, `tour`, `bow`, `walks`, beside those named below.
<!-- /lua046h -->

<!-- game045d -->
## The game on 24 December, seats game045c and game045d, closed at 10:08 by his word of 10:05, main045f goes on

- [x] **His own 0.4.4 is back,** `turn.py back` PASS at 10:06, aed5d8c2eebe, the three compass files too, 64 saves verified, no game open, the remote clean, the lock kumm-mods045 released. 27 GB of old backups are gone, 74 GB free.
- [x] Every run has its row in the [report](testcases/reports/2026-12-24_komp046_r9.md). From the tour of the mods interface, numbers and marks are accepted by lua046f, the stills of the prison, Vilverin and Fort Sutch wait for a reader, `.work/tour/runs/tour_0948`, sheets 07, 09 and 10.
- [ ] **Not taken,** the commands stand in `.work/game045/queue_left.txt`. First `python -B -X utf8 testcases/tools/komp-mods045/turn.py take`, then `turn.py install full ru`. After it, each with `testcases/tools/<name>.py guest kumm-mods045`:
  - `komp_tour` with `wear,faces` · `cheydinhal_night,bruma_night,skingrad_night` · `west_weald_inn,wawnet_inn,quests`, one start for each, a start holds four journeys at the most.
  - `komp_bow_undraw … with`, only the last arrow, B8, is open.
  - `komp_lua_cost`, `komp_mspr_frames`, nothing heavy beside them. The whole line runs by `bash .work/game045/queue2.sh` out of `queue.txt`.
- [ ] **Pictures of 0.4.5:** the three pairs, `bash .work/game045/r11a.sh <run>`, then `r11b.sh <run>` for the day in the cabin and the two points of the nirnroot, look at them before `film.py dolly`. The same `run.py step <run> shots` on 0.4.4 for the other half.
- [ ] **Russian names after a restart,** [bug 173](bugs/173_komp_altar_name.md): `spell_named.py`, `potion.py`, rewritten and not run, save, `names_back.py`, all in `.work/game045`. Case D4: `run.py open <run> full ru .work/game045/save5` on 0.4.4.
- [ ] **The free screen, the game in front, he is away:** `bash .work/game045/r11f.sh <run>`, the clip of the Russian map and `komp_camera_lock.py front`. Its last part, `komp_view_hand.py`, was made for the transparent page and can serve the separate menu, not run yet.
- [ ] Five settings of Better Enchanting, `fEnchant…Limit`, are not known to the game, the tour says. The row 1414 of the verdicts.
- [ ] **To clean when the journals are read:** `.work/game045`, `.work/mods045/runs`, `.work/tour`, `bow`, `cameralock`, `walks`, `summon`, `threat`, `teacher`, `reshud`, `.work/crash_0959`.
- KNOWLEDGE: EXP-0823, EXP-0826 · `komp_cells.py`, a name is looked up before `coc` · keys of the loader and the memory of a tour, `REMOTE.md`.
<!-- /game045d -->

- [Texts of 0.4.5, seat docs056](PROJECT_HISTORY.md#24-december-2026--the-block-of-the-seat-docs056-moved-out-of-statusmd-by-build046i): open there the film of the Russian map and four promises nobody has seen.

## 23 December 2026, 20:30 · pack 0.4.4 is released · read this first

**Seat main044, session 2674faba.** [Pack 0.4.4](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.4) is public since 20:30, «Latest», 71 files and the text compared without a login, every address answers. Candidate 5, catalogue 9f5bba768501, tag v0.4.4 on `main` of both repositories, private cfc32e2, public 4cf38fa. What came in: [bug 279](bugs/279_komp_fixed_ru_voices.md) and [bug 205](bugs/205_komp_load_1509.md), runs: [names](testcases/reports/2026-12-23_komp044_names.md) and [Fixed](testcases/reports/2026-12-23_komp044_fixed.md). `0.5.0` has taken it, private 3283c89, public 293715a, its composer takes 0.4.4 as the base, 15 tests pass. Nikolai works with one coordinator and no helpers, [OWNER] 23 December 2026 19:42 Minsk · «закрывай чат свой, коардинатор будет работать один».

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

- [FPS after visiting graphics options](bugs/256_komp_graphics_reapply.md) · Camera build 3 on development receipt dc44208c3700. Full RU with the native poison DLL, RussianNames and KrinikOblivionTweaks. The separate sprint archive conflicted with CenteredCamera and was removed. Use the live camera state. [Bow over water](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) takes priority over faint trails in future reflection checks.

- [Custom class names in Cyrillic](bugs/253_komp_class_name.md) · Development build 2 of KrinikOblivionRussianNames on Full RU. The local development catalogue and receipt now include the updated main.lua and version.json. Keep the local build record in .work/class253/build.json for the 0.5.0 assembly. The release ledger for 0.4.1 is unchanged. English Full has no Cyrillic menu fonts, decision of 22 December: the script leaves it and the game refuses Russian names itself. The step is commit 1f93fa6 in `feature/042-fonts` of the private pack, not connected to the build and not seen in the game.

- [Developer remote](bugs/252_komp_remote_menu.md) · New boot 6b2942344a9f31f7 passed the live missing-widget and background dispatch check. [Protocol](testcases/tools/komp-scene/REMOTE.md#background-work-while-the-owner-plays). [Custom class names](bugs/253_komp_class_name.md) accepted Криник in Full RU.

- [Waterfront developer transfer](bugs/189_komp_waterfront_transfer.md) and [meadow after teleport](bugs/190_komp_meadow_return.md) are open with ordinary paths checked separately.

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
