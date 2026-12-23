# KUMM — Current Status

<!-- main043 -->
## 23 December 2026, 22:51 · the coordinator is the seat main045, session 3f8a29f1 · read this first

🎯 **The next release is 0.4.5,** [plan 178](../OblivionRemastered/plans/178_komp045.md), its contents and steps. [OWNER] 23 December 2026 22:43 Minsk · «сделаем небольшую промежуточную версию 0.4.5, в неё возьмем то, что у нас уже готово или будет готово сегодня...завтра». The generator and the skills stay for 0.5.0.

**The folder of the version is `.work/ft_045`, branch `0.4.5` in both repositories, pushed.** Candidate **c2**: `.work/komp045/c2/Krinik_Oblivion_Mod_Pack_0_4_5`, catalogue 216e07e3cea2, 69 new objects, 382 MB, 19 tests of the composer pass. In it: soul gems, both altars, staves, amulet, compass with the hour, the sound of the stones, the leaves, the letters, the counter in the game thread, 19 mods he chose, the repaired maps. The old guide is still in it.

✅ **Proven in the game on 23 December:** [the letters](testcases/reports/2026-12-23_komp_font280.md), [both altars and the soul gems](testcases/reports/2026-12-23_komp045_t2.md), the chests with blank staves. **Piecewise updates** hold on the stand, 56 of 56 and 6 of 6: 0.4.5 weighs some hundred MB instead of 11.7 GB. They need launcher 0.5.5, seat `updates`, `feature/updates`, its list of what is left stands in its own section. 🔴 [Bug 281](bugs/281_komp_lua_second_thread.md), our Lua on a second thread, repaired, waits for its run.

**Closed by his word.** [OWNER] 24 December 2026 00:02 Minsk · «и закрывай твой чат, пожалуйста, открывай нового кооринатора».

✅ **All three kinds of staves work,** [run t3](testcases/reports/2026-12-24_komp045_t3.md), the dead leave them, the living carry none.

**The order of the game:** the run `m3` of the amulet goes on by itself since 00:03, closes the game about 00:10 and gives the lock `kumm-amulet` back · then the seat `updates` has five minutes without a game and releases launcher 0.5.5, its own word from him: «выпускай 0.5.5 лаунчер по твоей готовности», 23:59 · only after its line «опубликовано» the next game.

**Next, in this order:**

1. **The amulet:** read `.work/amulet/m3.txt`, the control without the module. Then `python -B -X utf8 testcases/tools/komp_hidden.py .work/amulet/m4.txt python -B -X utf8 testcases/tools/komp-amulet/run.py go m4 with effects`, 6 minutes. A5 and A6 decide, m1 showed no fault before a travel. If `m3` left the game open: `run.py stop m3`, then release `kumm-amulet`. The FPS counter of [bug 281](bugs/281_komp_lua_second_thread.md) is in the same module: a number on the stills, its cost line in the log.
2. **A fresh helper runs candidate c2,** the seat mods045 is closed: `node tools/open_chat.mjs .work/team045/run045.txt "Помощник: прогон кандидата 0.4.5"`. First of all the names of the blank staves, he saw «MISSING STRING TABLE ENTRY» on a still of t3 at 00:04 and called it a bug: that run had the plugin without the text table, c2 has the names, nobody has seen them yet. In the same run films and stills of the new things for the notes.
3. **After the launcher is out:** public `main` has two commits more, `0.5.0` and `0.4.5` take it, `git merge main`.
4. **The cost of the leaves with the game in front,** 12 minutes, he turns his film off when he is asked: `python -B -X utf8 testcases/tools/komp-foliage/series.py ab ab .work/team045/leaves`, not through `komp_hidden.py`.
5. **Pictures for the quality of things in the lists,** [idea 37](ideas/oblivion/37_item_level_and_quality.md), his question of 00:04.
6. Steps 4 to 7 of [plan 178](../OblivionRemastered/plans/178_komp045.md): `0.5.0` takes `0.4.5`, the strict review, notes, guide, README, his look, his word.
7. Then the audit of the skills, `.work/team050/skills.txt`, its text names an old coordinator. [Bug 282](bugs/282_komp_greener_grass_header.md), Greener Grass, wants two stills to compare.

🎯 **The launcher may be released, the pack not yet.** [OWNER] 23 December 2026 23:54 Minsk · «Лаунчер можем релизить, но сборку, наверное, рано, там столько модов прошло - их тестировать и снимать для рекламы в релизноутсах нужно». To the seat `updates`, 23:55 to 23:57: v0.4.3 leaves GitHub after 0.4.5 is out, «Да, давай удалим, раз советуешь» · «0.5.0 будет полноценной сборкой, а все до неё удалим потом».

**Asked, no answer yet:** are blank staves too often or too seldom, 10 of 100 in the chests of leaders and mages, 3 of 100 in others, 10 of 100 on dead mages and shamans.

**He wants to hear the voice during a film too,** 23:22, [history](PROJECT_HISTORY.md). House rule 13 has the line in the working copy only, HOUSE_RULES.md holds an older uncommitted rewrite.

KNOWLEDGE of session 3f8a29f1: the fee of a constant effect and the gem that takes the effects off, on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · Lua on a second thread, bug 281, EXP-0802 · a PASS by a guessed word, EXP-0803 · `komp_exe_overlap.py` in the house rules reference · a mage takes a blank staff into his hand, a death item does not, `tools/pack050/staves.py`.

**Waiting for Nikolai:** horses in the generator, the advice is to leave them out · size and colour of the clock, it goes into 0.4.5. The skill epic is not in 0.4.5, whether it is in 0.5.0 is open.

<!-- updates -->
**From the seat updates, session 259c0fee, 23 December 23:59.** His request of 22:48 is written: a release holds only its news, the list names for every file the earlier release where it lies. Launcher 0.5.5 and `pack/pieces.py`, `feature/updates`, private b451daf, public ab8aea5, [plan and cases](../OblivionRemastered/plans/154_EPIC_launcher_compatibility.md) in `plans/NEW_piecewise_updates.md` of the branch. The published launchers know one base, X.Y.0, so 0.5.5 has to come out before pack 0.4.5. The candidate c2 of 0.4.5 weighs 383 MB against 11.9 GB, a player with 0.4.4 fetches 380 MB for Full and 0.7 MB for Fixed Vanilla.

- [x] ✅ **All cases pass,** [report](testcases/reports/2026-12-23_launcher055_pieces.md): installation 56 of 56, the buttons 6 of 6, the live list 70 of 70, the real 0.4.4 to the trial 0.4.5 with pieces from GitHub, seven neighbours.
- [ ] 🎯 **The release of launcher 0.5.5,** [OWNER] 23 December 2026 Minsk · 23:56 «лаунчер можем релизить, если готов» · 23:59 «выпускай 0.5.5 лаунчер по твоей готовности». Branch `release/launcher-0.5.5` e1fb51b from the public `main`, folder `.work/launcher055`, the final file f40bdc15e0cb with the guide of 0.4.4, the draft is on GitHub. Left: `komp_updates_install.py`, `komp_updates_window.py` and `komp_updates_real.py` on that file with the game closed, then `main`, the tag, `komp_launcher_publish.py 0.5.5 publish --tree .work/launcher055`, the page as a player, step 8 of the plan.
- [ ] **Pack 0.4.5 waits:** [OWNER] 23:57 «а сборку нужно тестировать, снимать медиа для релиз ноутсвов. там много новых модов». Its files for GitHub come from `pack/pieces.py stage`, not from `komp042_stage.py`.
- [ ] **After 0.4.5 is public:** delete the release v0.4.3, [OWNER] 23:55 «Да, давай удалим, раз советуешь», after `pieces.py needed` was asked once more. 0.5.0 is a full release, [OWNER] 23:55 «0.5.0 будет полноценной сборкой, а все до неё удалим потом», `cumulative.py` makes it without a base.
<!-- /updates -->

<!-- mods045 -->
## Seat mods045, session 48192f64, handed over on 23 December 2026, 23:51

🎯 **The run of candidate c2 belongs to a fresh chat,** agreed with main045 at 23:50. [OWNER] 23 December 2026 22:52 Minsk · «и поднимай себе новых помощников, когда старые закончатся. у них уже очень тяжелые чаты». It starts when main045 says in one line that the game is free of the staves and the amulet.

`feature/mods045`, private 424b9de, public ae4af7c, is merged into `0.4.5` by main045. In it: 19 mods, a row each, `tools/pack050/nexus_mods.py`, AutoLocalMap with MToCloseMap off the second thread, `map_mods.py`, bug 281. Nothing of it has been in the game. [OWNER] 23 December 2026 23:15 Minsk · «Отметки на карте - пока не делаем» · «все остальное по плану модов нравится», whole in every [card](ideas/oblivion/README.md#the-31-mods-he-chose-on-23-december-2026).

- [ ] **The turn,** from KUMM, one command after the other, [cases](testcases/TC_komp_mods045.md). Candidate `.work/komp045/c2/Krinik_Oblivion_Mod_Pack_0_4_5`, catalogue 216e07e3cea2. Neither script has run in the game, the first corrections are likely. Only when Nikolai does not play himself.
  1. `python -B -X utf8 testcases/tools/komp-mods045/turn.py take` takes the lock kumm-mods045 for an hour, keeps his receipt aed5d8c2eebe and moves the three compass files out of `~mods`.
  2. `python -B -X utf8 testcases/tools/komp-mods045/turn.py install full ru`
  3. `python -B -X utf8 testcases/tools/komp-mods045/turn.py cases r1`, about 20 minutes on a hidden desktop, lines in `.work/mods045/r1.out`, stills in `.work/mods045/runs/r1`. The first look: the alembic of 5577. When a script fails with the game open: `run.py stop r1`, never kill it, REMOTE.md.
  4. `python -B -X utf8 testcases/tools/komp-mods045/turn.py install full en`, then `python -B -X utf8 testcases/tools/komp-mods045/turn.py load e1 full en`
  5. The same with `install fixed ru`, `load f1 fixed ru`, then `install fixed en`, `load f2 fixed en`
  6. `python -B -X utf8 testcases/tools/komp-mods045/turn.py back` returns his 0.4.4 from `.work/own044` and the compass files, it has to end with PASS. Then `python -B -X utf8 testcases/tools/komp-mods045/turn.py give`.
  7. The addresses in the log of RemasteredCrashFixes into `.work/mods045/places/nexus_5884.txt`, then `komp_exe_overlap.py` as in its head: the only library whose places are not all known before the game.
  8. The report in `testcases/reports`, the list «take or wait» for 0.4.5 to main045. What cannot be seen or heard on the hidden desktop is called unproven, the cases name it.
- [ ] 5213 is 86 MB and wants a measured frame with the game in front, the first to leave a light release. The ear of Nikolai: 5720, 5728, 5689, 4957. His hand: `]`, `[` and M.
- [ ] **Not read to the end:** 4676, 2369 and 5873. The grass, [bug 282](bugs/282_komp_greener_grass_header.md). After 0.4.5 our own: 2954 (first ways to mark a line in the style of the game), 5672, 5505, 234.
- KNOWLEDGE: the player menu and its map page, what a hook of UE4SS may do, on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · `komp_bp_functions.py`, `komp_find_placed.py`, xmake in the house rules reference · EXP-0800 and EXP-0801. · after the run `.work/ft_mods045`, the branch and `.work/mods045` go.
<!-- /mods045 -->

## 23 December 2026, 20:30 · pack 0.4.4 is released · read this first

**Seat main044, session 2674faba.** [Pack 0.4.4](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.4) is public since 20:30, «Latest», 71 files and the text compared without a login, every address answers. Candidate 5, catalogue 9f5bba768501, tag v0.4.4 on `main` of both repositories, private cfc32e2, public 4cf38fa. What came in: [bug 279](bugs/279_komp_fixed_ru_voices.md) and [bug 205](bugs/205_komp_load_1509.md), runs: [names](testcases/reports/2026-12-23_komp044_names.md) and [Fixed](testcases/reports/2026-12-23_komp044_fixed.md). `0.5.0` has taken it, private 3283c89, public 293715a, its composer takes 0.4.4 as the base, 15 tests pass. Nikolai works with one coordinator and no helpers, [OWNER] 23 December 2026 19:42 Minsk · «закрывай чат свой, коардинатор будет работать один».

His game holds Full RU 0.4.4 with the far water, recipe aed5d8c2eebe, `.work/own044/Krinik_Oblivion_Mod_Pack_0_4_4`, launcher 0.5.4 with its shortcut, and by hand the three compass files `0000_KrinikOblivionHUD_P.*` in `~mods`, from `.work/compass/hud35d`. They are not in the receipt: out by name before the next `komp_switch.ps1`. The old shortcut «Oblivion Remastered» of 7 December left his desktop at 20:50 on his «гоу», it lies in `.work/old_shortcut`.

**Order of the next chat.** [OWNER] 23 December 2026 20:51 Minsk · «закрывай чат, начинай новый, и двух помощников себе поднимешь».

- [ ] 🎯 **1. Two mods he wants in the pack.** [OWNER] 23 December 2026 20:50 Minsk · «моды, которые хочется взять в сборку» · [5889](https://www.nexusmods.com/oblivionremastered/mods/5889) · [5886](https://www.nexusmods.com/oblivionremastered/mods/5886) · «проверить на конфликтность, нужна ли адаптация, нужна ли ликализация, оптимально ли сделаны». **5889 is read,** [card](ideas/oblivion/nexus-5889.md): a real defect of the game, the mod needs ReShade, **decided:** [OWNER] 23 December 2026 Minsk · 21:12 «Да, делаем свой мод на устранения мерцания листы, идет в KrinikOblivionTweaks» · 21:13 «ReShade нам не нужен». The seat nexus makes it, `feature/foliage-motion`, first step: does the game take shaders from an archive in `~mods`. Full only. 5886 is with the seat altars. A card each in `ideas/oblivion/nexus-<id>.md` by house rule 46, conflicts by asset paths and records against `cand5`, his four questions answered one by one, then his word. Nexus answers 403 to a plain fetch, the page is read through the browser with his account.
- [ ] 🎯 **1b. Four more mods he wants,** 23 December 21:14 to 21:16, read by main050, never started, cards with his words: [amulet 5865](ideas/oblivion/nexus-5865.md), [breath and drops 5868](ideas/oblivion/nexus-5868.md), [sound of the stones 5874](ideas/oblivion/nexus-5874.md), [staves 5842](ideas/oblivion/nexus-5842.md). **Decided by him,** 21:23 and 21:24: 5874 is taken as it is, a row of the composer already · 5842 is taken, thirteen Russian names, the enchanting of staves is our own in KrinikOblivionMagicAltars · 5865 our own code in KrinikOblivionTweaks, point 3a · 5868 our own module. Full only. Nobody has begun, order: stones, amulet, staves with the altars, breath.
- [ ] **5886, quest markers,** read by the seat altars, [card](ideas/oblivion/nexus-5886.md), advice: take it, the markers of other quests on the compass off, told to him at 21:16.
- [ ] ❓ **Horses and the generator,** asked at 21:29 and 21:47, no answer yet: a horse of level 41 got 1888 health instead of 200, my advice is to leave horses out.
- [ ] 🎯 **3c. Epic: every skill grows by one law without an end.** [OWNER] 23 December 2026 21:50 Minsk · «и еще крупное задание: мы уже сделали скрытность по лагорифму растущую бесконечно. Нужно перепроверить ВСЕ скиллы в игре, как они сейчас работают, дают ли пользу выше 100, и по какому закону растут. Хочется: однотипность - логарифм и все скилы что-то бесконечно улучшают в их сфере» · «это план эпик». Written: [epic 176](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md), [phase 1, the audit](../OblivionRemastered/plans/177_epic176_phase1_audit.md). Nothing else is begun. Next: one seat for the audit, it needs no game until its fifth step. Open for him: the version, 0.5.0 or later.
- **He uses the monitor himself.** [OWNER] 19:38 Minsk · «работай на отдельном экране». Games run by `testcases/tools/komp_hidden.py`, 4K stills by `komp_hidden_still.py`, real keys only when he is away. No updates by the launcher beside a running game, EXP-0790.
- [ ] ❓ Four states of the weather in the launcher, no answer yet, [idea 38](ideas/oblivion/38_launcher_snow.md).
- [ ] 🎯 **Altars, soul gems and the generator, handed over by the seat altars,** session 43d2580a, closed on 23 December 22:15. [OWNER] 23 December 2026 19:26 Minsk · «может ты надгенератором NPC работай и над камнями душ и зачарованием» · 21:00 «мы делали-делали генератор NPC, и как-то остановились».
  1. **Altars: the altar of spells holds in the game, the altar of enchanting needs one repeat.** [Report](testcases/reports/2026-12-23_komp050_altars.md): B1, B2, B4, B7, B8 pass, B3 and B5 in part. Both branches hold 0.5.0 of 22:05 with 15 tests each, `feature/magic-altars` d5479cc with the row `altars`, `feature/soul-wear` 5ebf0c8. **Next, one command, 9 minutes, after the lock is free:** `python -B -X utf8 testcases/tools/komp_hidden.py .work/altars/a6.out python -B -X utf8 testcases/tools/komp-souls/altars.py go a6 .work/altars/dll .work/altars/dll_gems`. It takes the lock kumm-altars itself. Its corrections for B3, B5, B6, B9, E10 and E12 have not run. E11, the ring: look at `ring_page.webp` of that run, how the page takes the attribute is open. After a stop with the game open: `altars.py stop a6a`, never kill the runner, REMOTE.md. Staves at the altar are written down as the next work in `researches/NEW_magic_altars.md`, the seat main050b does them.
  2. Build: `python -B -X utf8 tools/pack050/plugin.py KrinikOblivionMagicAltars <game root> <folder>`, gems with `souls.py`. The game root needs `OBSE/Plugins/versionlib-1-512-105-0.bin`, Fixed Vanilla does not have it: put the exe and the library of a stage (asset 15ed36e9c64310c8) into a folder of your own.
  3. **Generator: groups the game makes itself have levels and things of their own,** [report](testcases/reports/2026-12-23_komp050_native273.md), 21 heads in one cell, the same after a cold start. Next, in this order, `plans/NEW_native_birth.md` of `feature/creature-generator` f4b9140 or later: the record that outlives its creature has to be deleted · horses stay out, their mark is the skeleton · the record of a person (branch 475CCD4), enemies first, then guards by name (ACHR) and their return after 72 hours, [interview 061](interviews/interview_061_komp_people_altars_quality.md) Q1 · the module in place of the probe · the cost of a birth. That branch is 76 commits behind 0.5.0.
  4. Open for the gems: the row and the details of the inventory. [OWNER] 17:54 Minsk, to helper6 · «и для алтарей зачанование не доделали и создание заклинаний».
- [ ] **Soul gems, a later pack.** [OWNER] 23 December 2026 16:07 Minsk, to helper3 · «Зачарование на алтаре переделываем. Она смотрит на заряд, который можем взять из каменя. 5 фиксированных размеров душ отменяем.» Limit = 400 × charge / 1600, [cases](testcases/TC_komp_souls101.md), section E. helper3 takes it after the release. The files that left `0.4.3-build` stand in its history before a015c67, `0.5.0` has its own.
- [x] ✅ **Creatures for 0.5.0:** both commands of helper4 ran on 23 December, 21:05 to 21:26, see point 3 above.
- [ ] **Disk:** the working copies of 0.4.3 and 0.4.4 are gone since 20:45. `.work/ft_fixed_ru/_work/cand5` stays, it is the base of 0.5.0, and `.work/own044` as his installation. `.work/names044/runs` and the worktrees `ft_build43` and `ft_fixed_ru` go when nobody needs them.

- [ ] **Leftovers of mine:** `.work/compass/out/A` and `B`, two trial archives of 100 KB, the safety check stopped their removal, Nikolai knows. `.work/launcher054` holds the single commits of 0.5.4, local on purpose, the public history has one commit so that the surprise is kept.
- **Voice:** the project is named «Кей Ю Эм Эм», never «Кумм», [OWNER] 18:55 Minsk · «ты опять неправильно себя называешь. Кумм». The guard refuses the word now.

<!-- /main043 -->

<!-- nexus -->
**From the seat nexus, session 40dc3f92, 23 December 2026, 23:05.** Leaves in the wind, [run](testcases/reports/2026-12-23_komp_foliage_wind.md), [card](ideas/oblivion/nexus-5889.md), `feature/foliage-motion` ad4792f, pushed, holds 0.5.0 of 23:05. Leaves flicker 27 to 39 % less, grass and stones not. The composer passes with it, 15 tests, `test_foliage.py` 13.

- [ ] ❓ Nikolai's eye: `../OblivionRemastered/releases/0.5.0/comparison/foliage_wind/index.html`. Shown to him by the coordinator, then the merge.
- [ ] **The cost of a frame,** case G6 of [the cases](testcases/TC_komp_foliage.md), open. The game IN FRONT, three starts, without, with, without: `komp-foliage/run.py put <archive>` and `out`, `run.py start <run>`, `series.py go <run>`, `series.py cost <run>`, lock kumm-nexus, about 12 minutes. The archive: `python -B -X utf8 tools/pack050/foliage.py <game> <folder>` in the branch, 40 s.
- [ ] After the merge the folder `.work/ft_foliage_motion` and the branch go. `.work/foliage/runs`, 150 MB, goes after his word about the films.
- Search of Nexus: [what was read](researches/oblivion/nexus_search_2026_12_23.md), the 31 he chose are with mods31.
- KNOWLEDGE: shaders of materials and archives that replace them, on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · films of exact frames from a hidden desktop, `busy` with a free lock, in [REMOTE.md](testcases/tools/komp-scene/REMOTE.md) · EXP-0794.
<!-- /nexus -->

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
