# KUMM — Current Status

<!-- main043 -->
## 24 December 2026, 03:55 · pack 0.4.5 and launcher 0.5.6 are public, the work goes on with 0.4.6 · read this first

🌙 **The rule for the night of 24 December, for this coordinator and every one after it.** [OWNER] 24 December 2026 02:38 Minsk · «Тебе как координатору и твоим последователям правило на ночь 24 декабря: автоматически открывать новых координаторов когда твой чат подходит к концу, и продолжать работать над сборкой. Криник рядом, но может невзначай уснуть».

1. At 80 % of the window bring the work to a cut, at 85 % `/end-chat-soft`: this section, commits, pushes, the game back if it is yours.
2. Write the order for the next coordinator into `.work/team045c/coordinator_<n>.txt`, first word `resume`, the seat `main045d`, then `e`, this rule in it. Open it: `node tools/open_chat.mjs .work/team045c/coordinator_<n>.txt "<title>"`. ⏰ **The next one comes by the clock:** [OWNER] 24 December 2026 05:02 Minsk · «Запланируйте в системе через 1 час 50 минут автозапуск нового коардинатора». The task «KUMM coordinator main045e» of the Windows scheduler starts it once, one hour and fifty minutes after his word, with `.work/team045c/coordinator_e.txt`, script `start_main045e.mjs` beside it, log `start_main045e.log`. So `main045d` opens nobody at its end, the helpers go on by their orders until then. To call it off: `Unregister-ScheduledTask -TaskName 'KUMM coordinator main045e'`. After the start the task is removed the same way. Tell the open helpers in one line who coordinates.
3. **Both releases have his word.** [OWNER] 24 December 2026 02:40 Minsk · «На релиз нового лаунчена 0.5.6 есть добро, на релиз сборки 0.4.5 есть добро» · «Буду нужен - зовите голосом, пожалуйста». So they are published as soon as their checks are done, the launcher first. No check is left out because he sleeps. In the window of `launcher056`, [OWNER] 24 December 2026 02:53 to 02:54 Minsk · «Подними помощника нового» · «И делаем релиз новой версии лаунчера и новой версии сборки, красиво оформляем мануал, ридми, релизноутсы, как мы любим» · «И потом работаем дальше над фичами 0.4.6». The new seat is `docs056`, order `.work/team045c/docs056.txt`: guide, README and notes of both releases.
4. **At least one helper is always at work beside the coordinator,** two at the most. [OWNER] 24 December 2026 02:47 Minsk · «Следи, чтобы всегда с тобой работало минимум один помощник». Until 04:32 there were three by his word: `game045`, `docs056` and `lua046`, which has taken the place of `launcher056` at 03:33 and works on [bug 281](bugs/281_komp_lua_second_thread.md) for 0.4.6, order `.work/team045c/lua046.txt`. docs056 writes, the texts of both releases, order `.work/team045c/docs056.txt`. [OWNER] 24 December 2026, to the seat launcher056, 02:53 Minsk · «Подними помощника нового» · 02:54 «И делаем релиз новой версии лаунчера и новой версии сборки, красиво оформляем мануал, ридми, релизноутсы, как мы любим» · «И потом работаем дальше над фичами 0.4.6». So after both releases the work goes on with 0.4.6. A helper at its end hands over the same way, one goes, one comes. Before a helper closes, its next order is ready. 🔴 **Two helpers, no more.** [OWNER] 24 December 2026 04:32 Minsk · «Закрывай лишних помощ6иков, оставь двух». Since then `game045b` and `lua046b`, the texts and the mockup are with the coordinator. **The coordinator writes to every helper after each step of his own,** an answer or the next piece of work. [OWNER] 24 December 2026 03:20 Minsk · «Регулярно пиши коллегам, пока онни не закрылись». Work that needs neither the game nor his word for a free one: phase 1 of [epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md).

🎉 **Pack 0.4.5 is public since 24 December 2026 03:50,** [release](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.5), «Latest», 22 files, 390 MB, [report](testcases/reports/2026-12-24_komp045_release.md). Private 64fdb5e and public 138db5f stand on `main` and under the tag v0.4.5. **Launcher 0.5.6 is public since 03:27,** [report](testcases/reports/2026-12-24_launcher056_release.md). The day before it stands in the [history](PROJECT_HISTORY.md#24-december-2026--the-top-of-statusmd-at-the-closing-of-main045c).

**Seats since 24 December 06:54:** coordinator `main045e`, session 297ce438, opened by the scheduler, its task is removed · `game045c`, session fc3fbb, holds the game and the lock kumm-mods045 · `lua046d`, opened at 07:42 after `lua046c`, the texts of 0.4.6, the golden map, bug 288 and the reports of the runs. The night before closed at 05:06, [OWNER] 24 December 2026 05:05 Minsk · «Закрывай скорее себя и коллег».

**In the game folder** his own 0.4.4 has to stand again, aed5d8c2eebe, and the three compass files: `game045b` does `turn.py back` as its last step and says PASS or not in its own words below. Look before the first run: the receipt, the lock, and that `Mods/KrinikOblivionGraphics/Scripts` holds no `view.lua`. He says when he wants 0.4.5 in his game.

**Where to continue, in this order:**

- [ ] 1. 🎬 **The page of 0.4.5** has the Russian compass in motion, the staff in 4K and in a fight, and the corrections of a second reader, main fd946fd, since 24 December 04:21. The page of launcher 0.5.6 has its corrections too. Both compared without a login. Left: the Russian map with the cursor, `docs056b` sends the file. The first line stays the mark krinik-series: `head -1` of the live text, then `tail -n +2` of the file, `gh release edit v0.4.5 --notes-file`, check `.work/notes045/check.py`. The files of the release are never touched. Four promises wait for a run: `sounds`, `unvoiced`, `guard`, `noise`.
- [x] 2. c7, Full RU, started, loaded and stood 32 s in the world at 03:52, PASS.
- [x] 3. `0.5.0` has taken the new `main` at 04:02, private 71efb69, public 0eab228, `test_build.py` 19 of 19, the generator is there. The command of plan 178 lacked `--no-ff`, corrected in the plan.
- [x] 4. **v0.4.3 is gone from GitHub since 24 December 05:00, 11.5 GB.** [OWNER] 24 December 2026 04:59 Minsk · «Можешь удалить старый выпуск». The tag v0.4.3 stands, all pictures of the notes 0.4.3 and 0.4.4 open, «Latest» is 0.4.5, `pieces.py needed` is clean. The update 0.4.3 to 0.4.5 passes without it, [report](testcases/reports/2026-12-24_komp045_update043.md). `.work/upd043` and `.work/updates/tmp*` may go.
- [ ] 5. **0.4.6,** [plan 181](../OblivionRemastered/plans/181_komp046.md), branch `0.4.6` in both repositories, folder `.work/ft_046`, empty so far.
  - 🪟 **The transparent settings pass in the game,** `feature/transparent-settings`, build 19, folder `.work/ft_transparent`, [report r9](testcases/reports/2026-12-24_komp046_r9.md), [cases](testcases/TC_komp_transparent166.md). Seen up to build 17: eight visits of eight with the meadow behind the page, a fight that goes on, a loss of health, the grass that waits until the hand rests, two sowings instead of nine, R and T by their end only, the step before them was not read. **Not seen, builds 18 and 19:** the health comes from the bar of the HUD, because the first way waited up to 47 ms for the old core ten times a second, and held rows are hidden and not drawn. To measure: does the bar follow behind the page, frames at rest and held against 23.9 and 14.7 ms, `visits`, R and T once more, all in `.work/game045/bar.py`, between `komp_resource_hud` and the rest of the line. If the bar stands still, only `HostileAIs` stays. Open: a hand with mouse, keys and gamepad, the composed pack in both languages. Film and page: `.work/review166/index.html`, open on his screen since 07:35, three questions.
  - 🔴 **The menu stopped opening once,** r9a after two fights, `killall`, `forceav` and a second `positionworld`, and in r8c, with the released module as well. A new start helps. Before the release: does it open after a plain fight without console commands.
  - 🧵 `feature/lua-one-thread` with the golden map and the texts waits for its eight runs, the block of lua046 below. The merge of both branches is prepared, `.work/gold/build_merged.py`.
  - The order after the runs: lua-one-thread into `0.4.6`, then transparent-settings, then `main`, `texts.py rows`, a candidate by `build.py` for all editions, an independent reader, both editions looked at, the publication on his word.
- [ ] 6. **Disk,** 42 GB were free at 04:11. Gone on 24 December 04:12: `komp045/c5`, `c6`, `stage6`, `qm6`, `l056pub`, `team045`, `foliage`. Next: 25 GB in `.work/mods045/back_*`, `game045b` takes them away with his `turn.py back` · `.work/launcher055`, `launcher056` and `.work/upd043` after the runs of point 4, both launchers by `git worktree remove` · the worktrees of branches that stand in 0.4.5, about 0.75 GB each, when 0.4.6 needs them no more. Still in use: `komp041/_work/full05`, `testcases/tools/komp247.py` reads its catalogue, only its `_work` and `cook`, 9 GB, are leavings of the build. `OblivionRemastered/_work` holds the bytes of his old pack folders, [bug 284](bugs/284_DONE_komp_launcher_old_folders.md). `.work/ft_fixed_ru/_work/cand5` stays, it is the published 0.4.4 and the base of the composer.
- [ ] 7. 🚀 **The next launcher,** branch `feature/launcher-dead-ends`, e37a064, folder `.work/launcher057`, [backlog](plans/launcher057_backlog.md). Repaired and checked on the built EXE: a way back after a changed file, a copy of the receipt, copies with numbers, the refusals name the file, and what has been read once is not read again: an update of 4 KB reads 1.2 times the pack instead of 3.4, a removal 1.6 instead of 9. The window was not opened, the number and the release want his word. Left there: findings 6 to 10 and 12 to 14.

❓ **For Nikolai, no hurry:** 🪟 **three on the page of the film:** the speed of the fade and the plates, no button of its own, the rule in a fight · «Исправленная ваниль» gets one thing in 0.4.6, the button «Отзыв» off the second thread · the number of the next launcher · may TesSyncMapInjector leave the pack, the advice is yes, a player sees no difference, [card](ideas/oblivion/nexus-1272.md) · may AAA_EOBHookPad leave too, the advice is yes: it stood in for a repair that our UE4SS has by now, [epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), queue 5 · the ear: the sounds of 5720, 5728, 5689, 4957 and 5874 · horses in the generator, the advice is to leave them out · four states of the weather in the launcher, [idea 38](ideas/oblivion/38_launcher_snow.md) · whether the skills go into 0.5.0 · Russian names for spells and potions, [bug 173](bugs/173_komp_altar_name.md).

**FIRST:** the runs of `game045c` in this order: the reset, the price of the sliders, `walks`, `summon_bar`, the golden map, the rest of the line of lua046c. Look at every still, the numbers alone have lied once.

KNOWLEDGE of session 481c23ed: what stands behind the open window of the player and the order in which it opens, the memory of the grass, all in the game map · EXP-0816, a merge that would have been a fast-forward · `komp_view166.lua`, `komp_view166.py`, `komp_widget_tree.py`.

Standing falsehood: none known. ⚠️ Force-closed on 24 December 2026 05:06: ceremonies skipped (judge pass, bonsai trim, README, showcase linters), the first /end-chat-soft pays this debt.

KNOWLEDGE of session dc29b3be: the frame is measured with the game in front, `komp-foliage/series.py`, and three new tools, all in the house rules reference · what runs code in the pack, `komp_mod_audit.py`, [epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · the public 0.4.5 had grown from 0.5.0, plan 178, step 2 · the base for `build.py` is cand5 and not own044, below · RemoteLLM reads its projects at the start only.

**After it, agreed with him, nothing begun:**

- 🪟 **0.4.6: the settings of graphics are transparent over the game,** all but the row in use fades away. [OWNER] 24 December 2026 02:29 Minsk · «В 0.4.6 хочется сделать меню настроек графики прозрачное поверх игры, с исчезающими опциями, когда с одной из взаимодействуют. Я заказывал раньше». His words of 22 December and the steps stand in [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), the mockup comes first.
- ⚖️ **Every mod of the pack is judged once more,** [epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), his order of 24 December 02:26.
- 🎨 **The quality of things,** [idea 37](ideas/oblivion/37_item_level_and_quality.md): colours, numerals, names, the curve, damage, weight, price, rounding and the card are all agreed with him. It needs an epic plan.
- 🧠 **KrinikOblivionHeroLeveling,** [epic 176](../OblivionRemastered/plans/176_EPIC_skills_without_end.md): one mod for all skills, KrinikCast and KrinikOblivionStealth move in. First step the audit, `.work/team050/skills.txt`, its text names an old coordinator.

**Voice:** at least every five minutes, short, he asked at 02:52 to turn the machine down. «Буду нужен - зовите голосом». HOUSE_RULES.md and MASTER_PLAN.md hold an older uncommitted rewrite, their newest lines stand in the working copy only. The base for a candidate is `.work/ft_fixed_ru/_work/cand5/Krinik_Oblivion_Mod_Pack_0_4_4`, `own044` is his own with the far water.

Not read to the end among the small mods: 4676, 2369, 5873. Our own after 0.4.5: 2954, 5672, 5505, 234.

<!-- lua046 -->
## Bugs 281, 285, 286, 287, the audit of mods and the texts of 0.4.6, seat lua046c2 on the board, session 9a05ff92, 24 December 2026 07:30

- [ ] 🎮 **Ten runs wait in the line of `game045c`,** each `python -B -X utf8 testcases/tools/<name> guest <his lock>`, none has ever been in the game: `komp_mspr_walks.py`, [cases](testcases/TC_komp_mspr_walks287.md) · `komp_gold_map.py`, [cases](testcases/TC_komp_gold_map285.md) · `komp_summon_bar.py`, W9 · `komp_teacher.py`, [bug 288](bugs/288_komp_teachers_above_100.md) · `komp_lua281.py`, [cases](testcases/TC_komp_lua281.md) · `komp_resource_hud.py`, [bug 286](bugs/286_komp_two_clocks_resource_hud.md) · `komp_lua_cost.py` · `komp_bow_undraw.py`, [cases](testcases/TC_komp_bow_undraw5801.md) · `komp_mspr_frames.py`, the loader hid.dll by its own frame log · `komp_camera_lock.py`, [cases](testcases/TC_komp_camera_lock5805.md). All of them load without the game. The logs are read here as they come. A run that broke off keeps the files of the game in `kept` of its folder, the golden map comes back by `komp_gold_map.py back`.
- [ ] 🔴 **[Bug 287](bugs/287_komp_mspr_walks.md),** stops of 2 to 13 ms by two foreign modules: both repairs are written, the green bar of summoned creatures stays. Nothing of it has been in the game. The coordinator waits for a sentence with the numbers before and after.
- [x] 🎯 **The golden Russian map, [bug 285](bugs/285_komp_ru_gold_map.md), in the composer:** private e48558f, the step `gold_map` and the guard `tools/archive_order.py`, 26 and 5 tests, [report](testcases/reports/2026-12-24_komp046_gold_map.md). Left: the look in the game, then README row 26 and `mods.json` 1843 after the coordinator has merged `main`, by `texts.py rows`.
- [x] **The merge of `feature/lua-one-thread` with `feature/transparent-settings`** is worked out: both conflicts of `build.py` keep both sides, `.work/gold/build_merged.py`, 26 tests passed on a throwaway copy, the row `teachers` came into it afterwards. The coordinator merges after the runs.
- [ ] ✍️ **The texts of 0.4.6,** public 832b270: `docs/releases/0.4.6.md`, README, `mods.json`, the section on graphics in the guide. An item nobody has seen in the game stands under `<!-- wait: id -->`. `python -B -X utf8 .work/docs046/texts.py list`, then `seen <id> "<report>"` or `drop <id> "<why>"`, both languages at once, README and guide too. Left for the release: weights, builds, pictures, the printed guide, a second reader.
- [ ] ❓ **For Nikolai, the coordinator asks:** may TesSyncMapInjector leave, [card](ideas/oblivion/nexus-1272.md) · may AAA_EOBHookPad leave · the middle mouse button locks the camera on an enemy, Enemy Threat, on by default, no text of the pack says so.
- [ ] **Epic 180:** queues 1 to 3 and 5 are judged but for the loader hid.dll, four rows of 4, 6 and 7 wait for `komp_lua_cost.py`. Phase 3: the 155 changes a later plugin takes back are all read, one real loss, [bug 288](bugs/288_komp_teachers_above_100.md), six of 21 masters taught only up to 100, the step `teachers` repairs it, private 87d7799, 14 small fields stay open there.
- KNOWLEDGE: the number before `_P` is stronger than the alphabet, read in the game file, game map · the loader MSPR has a frame log of its own, [card](ideas/oblivion/nexus-5799.md) · 3.9 C++ exceptions a second belong to the hidden desktop · EXP-0815, EXP-0819.
- **The next seat** is `lua046d`, its order lies ready in `.work/team045c/lua046d.txt`.
- **Cleaning, when the runs are accepted:** `.work/lua281`, `reshud`, `walks`, `summon`, `luacost`, `bow`, `frames`, `cameralock`, `teacher`, `undo`, `gold` with the trial pack t3, `.work/tmp/lua046_mspr`, `.work/tmp/lua046b`. `.work/ft_lua_thread` by `git worktree remove` after the merge.
<!-- /lua046 -->

<!-- docs056 -->
## The texts of pack 0.4.5 and the mockup of plan 166, seat docs056b, session a31f0619, closed on 24 December 2026 04:36 Minsk, the coordinator takes the rest

- [x] **Both release pages are up to date,** public main fd946fd: the Russian compass in motion, the staff on the altar in 4K and in a fight, the corrections of a second reader. The golden Russian map is no longer promised, 5f3d967, [bug 285](bugs/285_komp_ru_gold_map.md), the PDF of 0.4.5 still names it.
- [ ] 🎯 **Show Nikolai the transparent settings.** The page: `D:/work/ai_sandbox/KUMM/.work/ft_transparent/tools/pack050/design/live.html`, private `feature/transparent-settings` 9ce5232. The grass grows with the slider, five stills of a meadow near Skingrad. He answers in two words, fade (quick, medium, slow) and plates (solid, half transparent, nearly transparent), proposed «средне, полупрозрачные». The answer goes into plan 166 of the branch and into `plans/ui_approvals.md`, whose row still speaks of the time before the grass.
- [ ] **One red point of the mockup's own check,** `live_check.cjs`, «a step by a key»: up to 4 % of the menu after 400 ms. Measured apart by `.work/m166/fade_time.cjs` the fade takes 302 to 316 ms, so the eye sees it right. The cause is not found, the limit was not moved.
- [ ] **The Russian map with the pointer and the click,** `game045b` films it when Nikolai has left the computer. Then, from KUMM: `python -B -X utf8 testcases/tools/komp_release_clip.py <film> 40,165,2290,1710 1 7.6 1200 .work/ft_045/github/docs/releases/media/0.4.5/map_ru.webp --fps 30 --quality 90`, commit the picture and push it to `main`, `python -B -X utf8 .work/docs045/notes.py <that commit> apply`, commit, push, the page. In `notes.py` the words of `MAP_RU` get «, щелчок выбирает задание». Till then the still stands there.
- [ ] **Resource HUD,** [bug 286](bugs/286_komp_two_clocks_resource_hud.md). The draft is `.work/docs045/resource_hud.py`. After the stills of lua046, and when the row is really called «Часы над компасом» on the screen: `resource_hud.py apply` writes README row 11, `docs/guide/mods.json`, the known issues in `docs/guide/chapters.json` and one line below the compass in both halves of the notes, then `notes.py <commit of the pictures> apply`. Folder `.work/ft_045/github`, branch `0.4.5`, equal to `main`.
- [ ] **Promises left out,** nobody has seen or heard them: `sounds`, `unvoiced`, `guard`, `noise` in `.work/docs045/ready.json`.
- [ ] The lower part of the README and the older chapters of the guide have been read by nobody but their author. The notes and the new pages of the guide have.
- KNOWLEDGE: EXP-0813 · `komp_page_moves.cjs` in the house rules reference · what stands behind an open page of settings, in the game map · every part of the page and its fate, in plan 166.
<!-- /docs056 -->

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

<!-- /main043 -->


[Parts moved on 23 December, 23:56](PROJECT_HISTORY.md#23-december-2026--closed-parts-of-statusmd-moved-by-the-seat-mods045-at-its-closing): the release of 0.4.2, the team of 22 December, helper5, mods31, the KNOWLEDGE of five sessions. Open there: the gallery of the README, bug 264, the difficulty slider before its first game, the button that deletes a spell, four unanswered questions to Nikolai.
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

## 21 December 2026 16:56 Minsk · resumed on 23 December · creature generation in Full 0.5.0

[OWNER] 23 December 2026 02:35 Minsk to the session f91bfc · «Было бы хорошо продолжить делать генератор NPC». The seat `creatures` works on it since then, without the game until the coordinator gives the turn. 02:41 · «Делать нативными средствами игры там, где можно - это верно».

- [ ] 🎯 **The generator, state of 23 December 21:28:** goblins and the encounter have passed in the game, [report](testcases/reports/2026-12-23_komp050_native273.md), `feature/creature-generator` 1db7416. Left before the pack: records of the dead have to go, a save grows without it · people and guards, persons are records of another kind and guards stand by name (ACHR), a way not read yet · the return after 72 game hours as a new life · the price of a birth. The throw is from the level of the hero for everybody, quests and story stay as they are. Commands: `actor272/run.py go <run> goblins` and `encounter`.

- [ ] After the run: items given by our manager at 6627FBA, the point of entry for groups at 693E83D, both in the plan.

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
- [ ] [Transparent settings over the world](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · **0.4.6 since 24 December, see the top** · on 22 December 17:42 the owner described the behavior: everything except the slider in use fades out while it is held, and for 3 s after a step. Not started. The mockup and the owner of the pause come first.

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
