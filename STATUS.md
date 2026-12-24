# KUMM — Current Status

<!-- main043 -->
## 24 December 2026, 01:55 · a new coordinator and two helpers · read this first

🌙 **The rule for the night of 24 December, for this coordinator and every one after it.** [OWNER] 24 December 2026 02:38 Minsk · «Тебе как координатору и твоим последователям правило на ночь 24 декабря: автоматически открывать новых координаторов когда твой чат подходит к концу, и продолжать работать над сборкой. Криник рядом, но может невзначай уснуть».

1. At 80 % of the window bring the work to a cut, at 85 % `/end-chat-soft`: this section, commits, pushes, the game back if it is yours.
2. Write the order for the next coordinator into `.work/team045c/coordinator_<n>.txt`, first word `resume`, the seat `main045d`, then `e`, this rule in it. Open it: `node tools/open_chat.mjs .work/team045c/coordinator_<n>.txt "<title>"`. Tell the open helpers in one line who coordinates.
3. **Both releases have his word.** [OWNER] 24 December 2026 02:40 Minsk · «На релиз нового лаунчена 0.5.6 есть добро, на релиз сборки 0.4.5 есть добро» · «Буду нужен - зовите голосом, пожалуйста». So they are published as soon as their checks are done, the launcher first. No check is left out because he sleeps. In the window of `launcher056`, [OWNER] 24 December 2026 02:53 to 02:54 Minsk · «Подними помощника нового» · «И делаем релиз новой версии лаунчера и новой версии сборки, красиво оформляем мануал, ридми, релизноутсы, как мы любим» · «И потом работаем дальше над фичами 0.4.6». The new seat is `docs056`, order `.work/team045c/docs056.txt`: guide, README and notes of both releases.
4. **At least one helper is always at work beside the coordinator,** two at the most. [OWNER] 24 December 2026 02:47 Minsk · «Следи, чтобы всегда с тобой работало минимум один помощник». Now three by his word: `game045`, `docs056` and `lua046`, which has taken the place of `launcher056` at 03:33 and works on [bug 281](bugs/281_komp_lua_second_thread.md) for 0.4.6, order `.work/team045c/lua046.txt`. docs056 writes, the texts of both releases, order `.work/team045c/docs056.txt`. [OWNER] 24 December 2026, to the seat launcher056, 02:53 Minsk · «Подними помощника нового» · 02:54 «И делаем релиз новой версии лаунчера и новой версии сборки, красиво оформляем мануал, ридми, релизноутсы, как мы любим» · «И потом работаем дальше над фичами 0.4.6». So after both releases the work goes on with 0.4.6. A helper at its end hands over the same way, one goes, one comes. Before a helper closes, its next order is ready. **The coordinator writes to every helper after each step of his own,** an answer or the next piece of work. [OWNER] 24 December 2026 03:20 Minsk · «Регулярно пиши коллегам, пока онни не закрылись». Work that needs neither the game nor his word for a free one: phase 1 of [epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md).

[OWNER] 24 December 2026 01:49 Minsk · «закрывай чат, поднимай нового координатора и двух ему помощников». The seat main045b, session 334c8fab, is closed. The new seats: `main045c` coordinates, `game045` has the game, `docs045` writes and reviews. Their orders stand in `.work/team045c/`. [What was here before](PROJECT_HISTORY.md#24-december-2026--the-top-of-statusmd-at-the-closing-of-main045b).

🎯 **The next release is pack 0.4.5,** [plan 178](../OblivionRemastered/plans/178_komp045.md) · [OWNER] 23 December 2026 22:43 Minsk · «сделаем небольшую промежуточную версию 0.4.5, в неё возьмем то, что у нас уже готово или будет готово сегодня...завтра». ✅ Launcher 0.5.6 is public since 24 December 03:27. **The pack waits for his word,** [OWNER] 23 December 2026 23:54 Minsk · «Лаунчер можем релизить, но сборку, наверное, рано, там столько модов прошло - их тестировать и снимать для рекламы в релизноутсах нужно».

**In his game** stands his Full RU 0.4.4, aed5d8c2eebe, with the three compass files by hand in `~mods`, given back at 01:05 with PASS. The lock is free.

**Candidate c7 is the last one,** `.work/komp045/c7/Krinik_Oblivion_Mod_Pack_0_4_5`, catalogue 10c362959677, composed on 24 December at 03:40 from `.work/ft_045`, private 64fdb5e, public 9fd6182. It is c6 with the printed guide. **All four editions are green in the game on c6,** Full and Fixed Vanilla in both languages, [report](testcases/reports/2026-12-24_komp045_c5_c6.md). The files for GitHub: `.work/komp045/stage7/patch`, 22 files, 390 MB, an update from 0.4.4 costs 387 MB for Full and 8 MB for Fixed Vanilla. The checks of the update run with `KOMP_LAUNCHER_TREE` on `.work/launcher056`, outputs `.work/team045c/live7.txt` and `real7.txt`. **Both are green:** every launcher from 0.5.0 to 0.5.6 reads it, 77 of 77, and a real 0.4.4 becomes 0.4.5, 386.4 MB, 823 files equal the catalogue, R0 to R3. The texts are final in 138db5f. The private draft 495435921 on GitHub holds all 22 files. **RemoteLLM is restarted on his word of 03:46, every chat breaks off there: whoever comes back goes on from here.** Left: `patch.notes.md` of stage7 from the notes of 138db5f (the mark for the launcher in it stays), `sync` once more, merge the public `0.4.5` into `main`, the private one too, tag v0.4.5, `komp043_publish.py 0.4.5 sync / check / publish .work/komp045/stage7`, the steps of plan 179.

**Proven in the game:** [letters](testcases/reports/2026-12-23_komp_font280.md) · [altars and gems](testcases/reports/2026-12-23_komp045_t2.md) · [three kinds of staves](testcases/reports/2026-12-24_komp045_t3.md) · [names of the staves](testcases/reports/2026-12-24_komp045_look1.md) · [most of the small mods](testcases/reports/2026-12-24_komp045_r1.md) · [the map in the open, in a town, in a dungeon](testcases/reports/2026-12-24_komp045_r2_r3.md). Out of 0.4.5: the module of the amulet, three control runs show no fault, [card](ideas/oblivion/nexus-5865.md).

**Left before the release:**

- [ ] 🎮 **c5, since 02:35 c6, in the game,** seat `game045`, also the films and stills he wants. From KUMM, `turn.py` is `python -B -X utf8 testcases/tools/komp-mods045/turn.py`, it takes c5: `take`, `install full ru`, `cases p1 photos`, then `install` and `load` for full en, fixed ru, fixed en, `back` with PASS, `give`. Open cases: the wear of 5759 (the inventory did not open beside three wolves, was the hero dead?), the gas of 5891, the hand and the ear of Nikolai, the cost line of 5886 with `QuestNames=0`, the English names. Then on his 0.4.4 `run.py go p0 held photos` through `komp_hidden.py`, the pictures «without». `photos` has never run.
- [x] 🍃 **The cost of the leaves and of 5213** is nothing, four starts with the game in front, [report](testcases/reports/2026-12-24_komp045_leaves_cost.md). Both stay. [OWNER] 24 December 2026 01:55 Minsk · «удобно, комп твой, можно на переднем плане», so the screen is free for games in front in this night.
- [ ] 📖 **README, notes, guide of launcher 0.5.6 and pack 0.4.5,** seat `docs056`, by `.work/docs045/HANDOVER.md`. ready.json follows the report of `game045`, the last print waits for c7. The coordinator gives checksum, size and the Defender report of the launcher.
- [ ] 🔍 **The strict review** of the batch is done by `docs045`, [report](testcases/reports/2026-12-24_komp045_review.md), two heavy findings, both true: prototypes in the public branch, gone in 47958b8, and mod 5886 working ten times a second for two keys, repaired in `main.cpp`, waits for candidate c6. The rest goes with c6 and with the runs of `game045`. Commits after 45399b2 and 19075a2 are looked at once more. [OWNER] 24 December 2026 02:10 Minsk · «На судейство отдавать не забудь.»
- [x] 🏛️ **The second review, clean code and architecture of the pack and the launcher,** is done, [report](testcases/reports/2026-12-24_komp045_architecture.md), 18 findings, [the short Russian summary](reports/komp045_architecture_2026_12_24_ru.md), shown to him in the chat. [OWNER] 24 December 2026 02:19 Minsk · «Еще одно ревью на чистоту кода и грамотное построение архетектуры сборки и лаунчера». Three findings go into launcher 0.5.6, bugs [283](bugs/283_DONE_komp_launcher_settings_lock.md) and [284](bugs/284_DONE_komp_launcher_old_folders.md). The rest wants a plan after 0.4.5: the Conan window and the road of one archive leave the launcher, the old layers leave the composer, KrinikCast, KrinikFourRings and KrinikQuestCompatibility get a home before epic 176, one owner for the numbers of the modules, the two dead ends D1 and D2.
- [x] 🚀 **Launcher 0.5.6 is public** since 24 December 03:27, `main` be7b14b, tag launcher-v0.5.6, [report](testcases/reports/2026-12-24_launcher056_settings.md). The coordinator runs the update of 0.5.0 to 0.5.5 from the public address. What waits for the next version: [plan](plans/launcher057_backlog.md). `.work/launcher056`, `.work/l056` and `.work/arch045` go after that run.
- [ ] 📦 **The last candidate,** then `pieces.py stage`, the six steps of [plan 179](../OblivionRemastered/plans/179_piecewise_updates.md) in the branch `0.4.5`, his look, his word. After it v0.4.3 leaves GitHub, his word of 23 December 23:55 stands in plan 179.
- [ ] `0.5.0` takes `0.4.5` in both repositories, `git merge`, in a folder of its own: public `main` with launcher 0.5.5 is in `0.4.5` already.

**The contents of 0.4.5 are frozen.** [OWNER] 24 December 2026 02:28 Minsk · «хорошо, 0.4.5 выпускаем такой, какая она уже есть» · «Картинок и гифок наделаете красивых?» His word to publish came at 02:40, it stands at the top.

**After 0.4.5, decided on 24 December, nothing begun:**

- 🪟 **0.4.6: the settings of graphics are transparent over the game,** all but the row in use fades away. [OWNER] 24 December 2026 02:29 Minsk · «В 0.4.6 хочется сделать меню настроек графики прозрачное поверх игры, с исчезающими опциями, когда с одной из взаимодействуют. Я заказывал раньше». His words of 22 December and the steps stand in [plan 166](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), the mockup comes first.
- ⚖️ **Every mod of the pack is judged once more,** [epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), his order of 24 December 02:26.
- 🎨 **The quality of things,** [idea 37](ideas/oblivion/37_item_level_and_quality.md): colours, numerals, names, the curve, damage, weight, price, rounding and the card are all agreed with him. It needs an epic plan.
- 🧠 **KrinikOblivionHeroLeveling,** [epic 176](../OblivionRemastered/plans/176_EPIC_skills_without_end.md): one mod for all skills, KrinikCast and KrinikOblivionStealth move in. First step the audit, `.work/team050/skills.txt`, its text names an old coordinator.
- [Bug 282](bugs/282_komp_greener_grass_header.md), Greener Grass, wants two stills to compare.

**Voice:** he wants to hear it during a film too, at least every five minutes. HOUSE_RULES.md holds an older uncommitted rewrite, the line of rule 13 stands in the working copy only.

KNOWLEDGE of session 334c8fab: the rows of the lists, the coloured text that scrolls and the panel at the lower right · the order of the calls when the menu turns to the map, both on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · EXP-0805, a pretended game proves only the reading it was made from · the quiet test save gets a visitor, REMOTE.md · `komp_staves_look.py`, `komp_weapon_numbers.py` · the cost of 5886 in its [card](ideas/oblivion/nexus-5886.md).

**Waiting for Nikolai:** horses in the generator, the advice is to leave them out · four states of the weather in the launcher, [idea 38](ideas/oblivion/38_launcher_snow.md) · whether the skills go into 0.5.0.

<!-- updates -->
**From the seat updates, session 259c0fee, closed on 24 December 00:22.** His request for cumulative updates is done: a release holds only its news, the list names for every file the earlier release where it lies. [Launcher 0.5.5](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.5) is public since 00:15, public `main` e1fb51b, reports: [the mechanism](testcases/reports/2026-12-23_launcher055_pieces.md), [the release](testcases/reports/2026-12-24_launcher055_release.md).

- [ ] 🎯 **Pack 0.4.5 in pieces:** six steps in plan 179 of the branch `0.4.5`, «Launcher 0.5.5 is public». The files for GitHub come from `pack/pieces.py stage`, not from `komp042_stage.py`. c2 and c3 weighed 383 MB, a player with 0.4.4 fetches 380 MB for Full and 0.7 MB for Fixed Vanilla. The independent review of 0.5.5 goes with this batch.
- [ ] **On GitHub, his words of 23 December 23:55 stand above and in plan 179:** v0.4.3 is deleted after 0.4.5 is public and `pieces.py needed` was asked once more · 0.5.0 is a full release, `cumulative.py` makes it without a base, 0.5.1 takes files only from its own series, proven on the stand with every older release gone.
- Kept for this: `.work/launcher055`, `.work/updates` with the published launchers in `exe`. The stands of the launcher look at `.work/main_public`.

KNOWLEDGE of session 259c0fee: the contract of the pieces in `pack/CUMULATIVE.md` · the stands and what fooled them in the house rules reference · what may be deleted from GitHub in the [release checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска) · EXP-0799.
<!-- /updates -->

<!-- mods045 -->
## The small mods of 0.4.5, seat run045, session a49398ad, closed on 24 December 2026 by his word

[OWNER] 24 December 2026 00:38 Minsk · «закрывай свой чат, пусть работает один координатор». The game and what follows belong to main045b. At 00:40 his 0.4.4, aed5d8c2eebe, and the three compass files were back, PASS.

**[Run r1](testcases/reports/2026-12-24_komp045_r1.md) on c3, two thirds of [the cases](testcases/TC_komp_mods045.md).** Pass: staves, clock, map in the open world, 5577, 5532, 5732, 5262, 5213, 4994. Red and repaired in branch `0.4.5`, private ead8369, public b7171ed, **not in the game yet**: 5759 beside MSPR, AutoLocalMap in a town. In the same commit the clock a little larger, [OWNER] 24 December 2026 00:30 Minsk · «часы чуть-чуть больше», and a cost line of 5886 that tells the game's own part apart.

- The steps of c4 are done or stand in the list at the top, [runs r2 and r3](testcases/reports/2026-12-24_komp045_r2_r3.md).
- [ ] The ear of Nikolai: 5720, 5728, 5689, 4957. His hand: `]`, `[` and M.
- [ ] **Not read to the end:** 4676, 2369 and 5873. The grass, [bug 282](bugs/282_komp_greener_grass_header.md). After 0.4.5 our own: 2954 (first ways to mark a line in the style of the game), 5672, 5505, 234.
- KNOWLEDGE: the damage and wear function 65A5220 and what MSPR holds in it, on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · `komp_exe_live.py`, who has changed the code of the open game, in the house rules reference · EXP-0804 · `quit` and `positionworld` in REMOTE.md. · from the seat mods045: the player menu and its map page, what a hook of UE4SS may do, on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · `komp_bp_functions.py`, `komp_find_placed.py`, xmake in the house rules reference · EXP-0800 and EXP-0801. · after the run `.work/ft_mods045`, the branch and `.work/mods045` go.
<!-- /mods045 -->

<!-- docs045 -->
## The texts and the review of 0.4.5, seat docs045, session 881dc0a2, closed on 24 December 2026 02:28

[OWNER] 24 December 2026 02:26 Minsk · «Закрывай чат, открывай себе новый, отпиши координатору». The new chat takes the seat `arch045`, its order is `.work/team045c/architecture.txt`.

- **Done:** README, notes, guide and pictures of 0.4.5 in the public branch, 8d0a39d. [The review of the batch](testcases/reports/2026-12-24_komp045_review.md), partial. [The architecture, part 1](testcases/reports/2026-12-24_komp045_architecture.md), one third.
- [x] The launcher `github/KrinikOblivionLauncher` has been read by the seat arch045, its block stands below. `github/launcher` is the old one.
- [ ] **The coordinator prints the texts once more** for the last candidate, ten commands, eleven promises and the checks after it: `.work/docs045/HANDOVER.md`. The PDF in the branch is older than the last changes of the list of mods and of the guide, and `show/index.html` older than the brazier.
- [ ] The repair of `main.cpp` of 5886, 733527b, has been read by the seat arch045 and is right. The other commits after 45399b2 and 19075a2 have been read by nobody independent.
- ⚠️ Force-closed 2026-12-24 02:28: ceremonies skipped (judge pass, bonsai trim, README of KUMM, showcase linters), the first /end-chat-soft pays this debt.
- Standing falsehood: «about 1 MB» for the update of Fixed Vanilla → still stands in README.md and docs/releases/0.4.5.md of the public branch, both languages. The guide in the pack alone weighs 7.6 MB, `weight.json` gets the measured number.
- KNOWLEDGE: a setting that hides a thing does not stop its work, EXP-0807 · how the release texts are made, `.work/docs045/HANDOVER.md` · the sheet of the altars, `testcases/tools/komp-souls/magic_sheet.cjs` · two launchers lie in the public tree, the architecture report.
<!-- /docs045 -->

<!-- launcher056 -->
## Launcher 0.5.6, seat launcher056, session 111717ae, finished on 24 December 2026 03:35

- **Done:** launcher 0.5.6, bugs 283 and 284, [stands](testcases/reports/2026-12-24_launcher056_settings.md), [release](testcases/reports/2026-12-24_launcher056_release.md). What waits: [the next version](plans/launcher057_backlog.md).
- [ ] **Bug 281 for 0.4.6** is with the seat `lua046`, order `.work/team045c/lua046.txt`, branch `feature/lua-one-thread` of both repositories. Written and replayed without the game, the row in the composer and the game are open.
- [ ] **His question of 03:05,** Russian names for spells and potions, waits for a case in the game, [bug 173](bugs/173_komp_altar_name.md), asked of `game045`.
- [ ] `.work/launcher056` goes when 0.4.5 is out, the coordinator uses it for c7.
- KNOWLEDGE: EXP-0811, bytes come free with the last name of a file · his words of 02:59, every weapon and armour is one of a kind, in [GOAL.md](GOAL.md#generation-and-inheritance-in-krinik-oblivion) and [idea 37](ideas/oblivion/37_item_level_and_quality.md) · one window stand of the launcher at a time, in the house rules reference.
<!-- /launcher056 -->

<!-- arch045 -->
## The review of the architecture, seat arch045, session f00ca80e, closed on 24 December 2026 by his word of 02:50

- Done, the report and the summary stand in the list at the top, launcher 0.5.6 belongs to the seat `launcher056`.
- [ ] **After 0.4.5** findings 4 to 18 want one plan, first the two dead ends of the installer, cases D1 and D2 of `testcases/tools/komp_arch045.py`. Finding 11, how often the installer reads each file, is not measured.
- KNOWLEDGE: EXP-0808, files guarded by a digest that the player is invited to change · which old layers of the composer are alive, finding 18 · in the next run look at the line «key pressed … asked in … ms» of 5886 with a long journal. `.work/arch045` goes when launcher 0.5.6 is out.
- The budget door is red: STATUS.md has over 200 lines. The seat trimmed its own block only, the rest is being edited by the coordinator.
<!-- /arch045 -->

<!-- lua046 -->
## Bug 281 and the audit of mods, seat lua046, session afefb4c4, state of 2026-12-24 03:47 +03:00

- [x] **Both of our mods without a second thread are in the composer of 0.4.6,** `feature/lua-one-thread`, private b24af67, public 1b2008b, 21 tests pass. Trial pack `.work/lua281/t1`, catalogue cf6813a56d57. [Bug 281](bugs/281_komp_lua_second_thread.md).
- [ ] **The run in the game,** after the release of 0.4.5, on the word of the coordinator: `python -B -X utf8 testcases/tools/komp_lua281.py turn <folder of the pack he plays>`, [cases](testcases/TC_komp_lua281.md). Nothing of it has been in the game yet.
- [ ] ❓ **For Nikolai:** may TesSyncMapInjector leave? The advice is yes, [card](ideas/oblivion/nexus-1272.md). The coordinator asks him.
- [ ] 🎯 **Next: PassiveWeaponEnchantmentRecharging 4452,** queue 1 of [epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md): what does its thread do and how often. Known so far: 1.1.2 in `OBSE/Plugins`, it looks for a place «update» at 68D29AF of the game, the settings recharge once in 1000 ms, 400 points in a day. The library lies unpacked in `.work/tmp/lua046_foreign`, nothing is disassembled yet, a card has to be made.
<!-- /lua046 -->

<!-- docs056 -->
## The texts of launcher 0.5.6 and pack 0.4.5, the mockup of plan 166, seat docs056, session 81108fa5, state of 24 December 2026 03:38

- [x] **Launcher 0.5.6** is public since 03:27 with these notes and README, be7b14b.
- [x] **Pack 0.4.5:** guide and README printed for c7, public branch `0.4.5` 9fd6182, the notes 1a02993. The files of the guide stay as they are, they go into the pack. Scripts, order and pitfalls: `.work/docs045/STATE056.md`.
- [ ] Left for the notes, by a commit of their own: the Russian films of map and compass and the still of the staff in 4K from the next run full ru · the promises `sounds`, `unvoiced`, `guard`, `noise` of `ready.json`, nobody has heard or seen them · the weight, if c7 measures another one than 388 and 9 MB.
- [ ] **Transparent settings, 0.4.6:** a live mockup, branch `feature/transparent-settings` 509b914 of the private pack, folder `.work/ft_transparent`, `tools/pack050/design/live.html`, 12 of 12 points of plan 166. Next: five stills of the grass by `.work/m166/grass_series.py` in a run full ru, then `worlds.py .work/m166/frames`, `sheet.py`, the four commands of KUIPS, and Nikolai chooses fade and plates by eye.
- [ ] Rubbish of this seat: `.work/m166/raw`, 160 frames of a film, may go.
- KNOWLEDGE: EXP-0809, photographs in a PDF · `komp_guide_sheet.py` and `komp_release_clip.py` in the house rules reference · the point about honest stills in the release checklist.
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
