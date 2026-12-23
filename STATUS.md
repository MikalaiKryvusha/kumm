# KUMM — Current Status

## AUTO-RELAY RUN of the coordinator · chat 1 · until 09:00 of 23 December · resume here first <!-- claim-ok: the end named by the owner -->

[OWNER] 23 December 2026 to the coordinator 1b5a33 · 03:08 «ТЫ ГЛАВНЫЙ АГЕНТ - КООРДИНАТОР сборки Krinik Oblivion» · «Компьютер твой, работай автономно» · 03:09 «Научись пересоздать твой чат в ремоут LLM, или в CLI Claude» · 03:09 «Накончится контект этого чата - создавай новый и работай дальше автономно» · 03:10 «До 9 утра работай самостоятельно открывая новые чаты».

- **Goal, his order of 03:08:** 1. Water, [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md): no brown far water, no spot at the islet, then the leaves back on the trees in the water without a hang of the driver. 2. 0.4.3 is checked in the game by the seat souls, ask it for the state, never run it a second time. 3. After 0.4.3 one short game for the seat creatures, then combat.
- **Done when:** [x] the far water keeps its colour at the lake and at `niben-above`, 03:36, one setting, [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) · [x] the trees have their leaves in the water, `niben-above`, 03:37 · [x] no hang in a long flight, memory about as today · [ ] 🔴 smooth in motion: 46.5 FPS against 62.6 and 13 frames over 100 ms in 107 s, first cause found and gone · [x] cost at both views: 15.0 ms today, 18.4 at the lake and 18.0 above the bridge with rays, leaves and true land · [ ] a page with pictures for him · [ ] T, V and P of 0.4.3 reported by souls, T1 to T11 are through, V and P come next · [ ] run n1 of creatures · [ ] combat c3 and c3off.
- **Also done:** the PDF guide of 0.4.2 in public `main`, 1380c09 · the composer of 0.5.0, `tools/pack050/build.py`, 83821b2, eleven tests, no trial pack yet · free space of the update of 0.4.3, 13 GB instead of 24 are possible with launcher 0.5.2, [epic 175](../OblivionRemastered/plans/175_EPIC_komp043.md).
- **Next step:** run b2 is done, films in `.work/water143/runs/b2`. The next game of the water is written as 🎯 in [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md): `python -B -X utf8 .work/water143/start.py b3 40`, `flight.py`, `stop.py b3`. Then the page by `testcases/tools/komp-water/page.py`, the report, and the trial pack: `python -B -X utf8 tools/pack050/build.py <game folder>/Krinik_Oblivion_Mod_Pack_0_4_2 <game folder> .work/pack050/cand1/Krinik_Oblivion_Mod_Pack_0_5_0`.
- **For Nikolai in the morning:** the water as an option of the graphics menu, yes or no, off by default · launcher 0.5.2 before 0.4.3 for the free space · the sentence about beggars who answered in English · his reflection in the water · the trust question of `claude` in the KUMM folder, only for the spare way of new chats.
- **Boundaries:** no release, no publication, no merge into `main`. Game only under the machine lock and in turn. No restart of the video driver by switching `r.RayTracing.Nanite.Mode` in a running game.
- **Turn of the game:** souls since 03:04 · the water in a pause of souls · creatures, `python -B -X utf8 testcases/tools/komp-scene/actor272/run.py go n1`, 20 minutes, the seat starts it itself after a message · combat, two commands in its handover below.
- **Next chat:** `node .claude/auto-relay/relay.mjs continue`, `/resume`, then this block. At nine `/end-chat-soft` with `owner: «До 9 утра работай самостоятельно открывая новые чаты»`, no next chat opens then.

## 23 December 2026 · 03:05 Minsk · handover of session 2beffd · pack 0.4.3 for the Russian version, then 0.5.0

[OWNER] 23 December 01:40 Minsk to the coordinator 2beffd · «ТЫ ГЛАВНЫЙ АГЕНТ - КООРДИНАТОР сборки Krinik Oblivion» · order of the work: bug 276 · the water by rays, [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md), «Картинка мне нравится, но прожорливо. Сбей цену и сравни с SSR в двух моих местах» · the voices of GarikGrea, branch `0.4.3-voices`. 01:42 · «комп твой, работййй автономно». The seat `voices` works on the third since 01:42.

[OWNER] 22 December 2026 22:02 Minsk · «ТЫ ГЛАВНЫЙ АГЕНТ - КОАРДИНАТОР» · «Вас будет трое агентов. Два тебе в помощь по фичам. Ты ведешь архидектуру и приоритеты». 22:04 · «сейчас будет важно - руссская озвучка - тесты камней душ, боевых модов - SSR доделать, если его возможно доделать».

[OWNER] 23:34 Minsk · «ТЫ ГЛАВНЫЙ АГЕНТ - КООРДИНАТОР сборки Krinik Oblivion 0.5.0» · «Приоритеты: русская озвучка, боевой мод и камни душ, отражения на воде» · «большую работу раздаёшь свежим окнам». The coordinator is 883953 since then, the seats voices and ssr_marks were told at 23:35.

[OWNER] 23:41 Minsk to the coordinator · «0.4.3 будет посвящена русской локализации + то, что еще успеем сделать». 23:59 about the lips in the prison · «Да, работает отлично.» · «Знаешь героев, которым через ИИ синтезировали озвучку? Дашь с таким поговорить?» He went on until 23 December 00:50 · «закрывай чат». What he looked at stands in the [report of the night](testcases/reports/2026-12-23_komp_owner_looks.md). Every seat is free. He names the voices or the reflections as the next work, advice: the voices, 0.4.3 needs them.

**First steps of the next coordinator, handover of session 2beffd, 23 December 03:05:**

[OWNER] 02:53 Minsk · «Напиши в конце сам себе старт промпт, я скопирую и начну тебе новый чат».

1. `/resume`, the [constitution](TEAM_CONSTITUTION.md), `node tools/team-board.mjs join coordinator --session "<window [ref]>" --work "Coordination of 0.4.3 and 0.5.0" --branch "0.4.3"`. `ListAgents` first: a window «Сборка 0.4.3, износ камней душ» (seat souls) and one of the seat creatures were at work at 03:03.
2. **0.4.3 in the game belongs to the seat souls,** told by me at 03:02 and accepted: both candidates again with `--english`, then T1 to T11, V1 to V11, P1 to P5 of [TC_komp043](testcases/TC_komp043.md), after that the gems E1 to E9. Do not run them a second time, ask for the state. Next in the order of the game: one short run of the seat creatures, then combat build 3.
3. **The water, your own work, first the brown far water,** top of [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md), [report](testcases/reports/2026-12-23_komp_water_rays.md). Rays for the water alone cost 53 FPS instead of 62 at both his places, 48 as at night. Open: brown far water with a spot at the islet, he asked for it at 02:44 · leaves missing on half of the kinds of trees, cause proven · then his decision about an option in the menu. Tools `testcases/tools/komp-water`, test save without enemies `.work/save276/overlay_clean`.
4. **Ask Nikolai, he has not answered yet:** what he says to the page of the water, `../OblivionRemastered/releases/0.5.0/comparison/water/rays23/index.html` · the voices need 11.46 GB of download and about 24 GB of free space for the update, because the launcher keeps the pack a second time, accept it or teach the launcher to link the files · the sentence of the draft of 0.4.3 that beggars and many citizens used to answer in English, his rule of 20 December forbids remarks about the coverage of the voices · may the hero lose his reflection in the water, question of 22 December.
5. The guide and the composer are done, see the run block above. `0.5.0` and `0.4.3` still take public `main` (1380c09).

**Done in this chat:** [bug 276](bugs/276_DONE_komp_unconscious_creatures.md), the crabs and sheep die again. A test command of 20 December had made both kinds immortal and stood in four of his saves, the pack was never affected. The originals of these saves lie in `.work/save276/original`, delete them when he has played on. · The cost of the water by rays. · The seats voices, ru_texts, souls and creatures were given out and reported.

KNOWLEDGE (coordinator 2beffd): what a save remembers about records in [bug 276](bugs/276_DONE_komp_unconscious_creatures.md) and `komp_save_changes.py` · the water by rays, simplified meshes, two driver hangs in the [engine notebook](../OblivionRemastered/researches/132_instances.md#23-december--water-by-hardware-rays-what-it-costs-and-what-it-loses) · rules of the remote in [REMOTE.md](testcases/tools/komp-scene/REMOTE.md) · EXP-0752 to EXP-0754.

**State at 00:51.**

| Priority | Work | Seat | State |
|---|---|---|---|
| 1 | Russian voices with lips | voices | **The whole pack is built, 23 December 02:18,** 11.46 GB to download, [report](testcases/reports/2026-12-23_komp_voices_whole.md). Next the composer with `--voices`, then the game, V1 to V11 of [TC_komp043](testcases/TC_komp043.md). Accepted by Nikolai in the prison scene, [report](testcases/reports/2026-12-22_komp_lips274.md), cause and repair in [bug 274](bugs/274_komp_voice_demo_crashes.md). The pack of GarikGrea replaces SynthVoiceRu, [OWNER] 23:18 «1 Новая озвучка заменяет старую, такой вариант пока предварительно.» By the files 358 lines stay English instead of 43,629. Built so far: the prison and the two quests of Ilav |
| 1 | English speech in the Russian edition, [bug 273](bugs/273_komp_ru_alt_voice.md) | free | Step one, 236 people, is committed (f3660f9). Step two, nine names, two rewards and four lists of bound armor, is committed (6d363a4) by his «Разрешаю, да» of 23:38, 14 of 14 tests pass. It goes into 0.4.3 after one more run in the game |
| 2 | Souls, then combat | free | **Wear of gems is written, module 0.3.0, not in the game yet,** handover of the seats voices, ru_texts and souls. **Souls are in `0.5.0` since 23:28** (88118a2 private, cd45163 public), the plugin built from the merge equals the tested one. Next there: the owner's rule, any charge taken from a gem wears it, at the altar too, only Azura's Star never wears, verbatim at the top of [plan 101](../OblivionRemastered/plans/101_smart_soul_gems.md). Combat: build 2 doubles a head hit exactly, in 5 of 23 shots the damage leaves one frame earlier. Cause read in the code, build 3 written on 22 December 23:56, its two games are ready as commands, handover of the seat combat below. Seat free since 23 December 00:05. Difficulty not started |
| 3 | Water, [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) | coordinator | 🎯 **His goal, [OWNER] 23 December 00:54** «Я ищу способ сделать красие реалистичное в воде отражение», the bow must not touch it. Path A leads: rays for the water alone, 53 FPS against 62 today, measured at both his places. Two defects open, brown far water and missing leaves. The plugin (path B) rests, its three defects of 00:36 to 00:45 stand in the plan |
| later | Camera on the wheel, ready for its run · difficulty | free | |

**Order of the game:** the guard and the cutlass of bug 273 with the cases of bug 275, combat, `python -B -X utf8 .work/ssr267/go_far.py third1 record`, the marks, the camera.

**The installation holds the published 0.4.2,** 7c3aec8f4fc7, nothing was installed in this chat, only console variables. 64 saves and settings verified after every game, last at 03:02, lock free at 03:02. Four saves of Криник were repaired at 02:14, bug 276.

- [ ] **Merges into 0.5.0** wait for reports. `feature/voices` comes with 0.4.3 first. Every branch still open takes `0.5.0` once more. The coordinator merges, or the next one ([constitution](TEAM_CONSTITUTION.md), section 5). `feature/ssr-marks` needs `KrinikHeroMarks.lua` in the build step, without the file the whole effect repair fails.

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

### Seat souls, session 43f0f0, runs of 0.4.3, since 23 December 03:02

The coordinator 2beffd closed his chat and gave ALL game runs of 0.4.3 to this seat: T1 to T11, V1 to V11, P1 to P5, then E1 to E9 of the soul gems. After them the seat `creatures` asks for one short game.

- [x] Both candidates built again with `--english`, 23 December 03:04: without voices **ca4293952ad1**, `.work/ft_build43/_work/cand3`, 15 new files, 10,779,363 bytes · with voices **7adb21c33264**, `cand4`. The older `cand1` and `cand2` have no English repair, do not install them.
- [x] **The installation holds the published 0.4.2 again since 03:50,** 7c3aec8f4fc7, 681 files, Full in Russian. From a trial pack go back with `komp_restore.py <0.4.2 pack folder> .work/komp043/from042/installation.json <new backup folder>`, with the same language and voices as before.
- [x] T1 to T6, T8 and T9 pass on ca4293952ad1, 23 December 03:05 to 03:23, no crash, [report](testcases/reports/2026-12-23_komp043_game.md). T7 is blocked: the four camps are not on the map in any language. Not seen: the stone of the mod in T6, the class editor in T2, the window of the launcher in T1.
- [x] T10 and T11 pass, 03:43 to 03:54. The English edition has its texts, 0.4.2 shows English or «<MISSING STRING TABLE ENTRY>» at the same places.
- [ ] **Next, in this order, after the flight of the coordinator over the lake:** `cand4`, V1 to V11 with `komp-voices/talk.py` (adamus is V3, mouth is V2, thedret and sheogorath V6, argonian V7) · P1 to P5 · E1 to E9.

### Handover of the seats voices, ru_texts and souls, session a7d5a4, 23 December 02:54

[OWNER] 23 December 2026 02:52 Minsk · «Напиши в конце сам себе старт промпт, я скопирую и начну тебе новый чат». No game was started in this chat, the installation, the saves and the lock were not touched. [Earlier handover of ru_texts](PROJECT_HISTORY.md#23-december-2026--handover-of-the-seat-ru_texts-moved-by-the-seat-souls).

- [ ] **0.4.3 waits for its game run,** the coordinator gives the turn. Two candidates in `.work/ft_build43/_work`: `cand1`, 0472f44799bf, names and texts, a player loads 4.8 MB, first T1 to T11 of [TC_komp043](testcases/TC_komp043.md). `cand2`, ced288a27fab, the same with the voices, 11.46 GB, V1 to V11, then the launcher, P1 to P5. [Report of the build](testcases/reports/2026-12-23_komp043_build.md). T4 and T7 prove two conclusions nobody has seen: strings written straight into the tables, «Лагерь» by words.
- Composer: `tools/pack043/build.py`, branch `0.4.3-build` of the private pack, c08258b, keys `--voices <built> <archives>` and `--english`. Row H goes into 0.4.3, [OWNER] 02:58 «3 чинить», so both candidates are built once more with that key. The four broken packs of bug 272 are its tests.
- [ ] **For Nikolai, through the coordinator:** 24 GB of free space for the update, [epic 175](../OblivionRemastered/plans/175_EPIC_komp043.md) · the sentence that beggars and townspeople used to answer in English · the draft notes, local public branch `0.4.3-build`, d2c2fbe, not pushed.
- [ ] **Wear of soul gems, module 0.3.0,** `feature/soul-wear`, bf1bbf7 private, 4c5938f public, folder `.work/ft_soul_wear`. Written and green on the game's own code without the game. `testcases/tools/komp-souls/wear_mutants.py` is repaired since 23 December 03:02 (it copies all of `tools/`, makes `_work`, lets a broken version compile and first asks that the sound source passes), syntax checked only. The run needs the word of Nikolai himself, asked in the chat of session 43f0f0. The DLLs in `_work/dll` belong to the committed source: built again on 23 December 03:43, equal byte for byte, c19655e10fe5. Then E1 to E9 of [TC_komp_souls101](testcases/TC_komp_souls101.md) in the game, E2 first: does Unreal show «121/1271».
- Keep `.work/voice_lipsync/full/pack` and `full/archives` (11.5 GB, `cand2` links to them), `.work/voice_lipsync/files`, `.work/ft_voices43`, `.work/ft_ru_texts`, `.work/ft_build43`. `.work/voice_lipsync/src` (7 GB) can go, it comes back from `files` in a minute.

KNOWLEDGE: how long a line lasts and the faces of the game on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · the voice build on the [internal map](PROJECT_ARCHITECTURE_INTERNAL_MAP.md) · wear, recharge window and altar in research 200 of `feature/soul-wear` · EXP-0754.

### Handover of the seat combat, session 835062, 23 December 00:05

[OWNER] 23 December 2026 00:02 Minsk · «Закрывай чат, продолжим завтра.» The work is free. No game was started in this chat, the installation, the saves and the lock were not touched.

- [ ] **The late head shot: cause read in the code, build 3 written, never in the game.** An arrow's damage has two sources. Besides Unreal the TES side counts a touch in its own physics and is sometimes a frame earlier. Build 3 lets that touch wait a moment until Unreal has named the bone. Offline: 97 checks, 28 broken versions caught, a race of two threads over 60 000 arrows, the places compared with the executable. All of that is hygiene, no game test.
- [ ] **First thing next, two games as two commands, ready:** `python -X utf8 testcases/tools/komp-combat/run.py go c3 .work/combat_src/run3`, then `… run.py control c3off .work/combat_src/run3`. What to read and what would refute the cause: `plans/NEW_combat_mods.md` of `feature/combat-mods`, «Next step». The changed probe, `cases.py` and `run.py` have not been in the game either. The turn: after ru_texts, look at the lock and tell the coordinator before the start.
- [ ] After that C14 with a picture of an arrow in a HEAD, C15, C16, the other cases of [TC_komp_combat](testcases/TC_komp_combat.md), take `0.5.0` in, report to the coordinator.
- [ ] **Wear of soul gems is not started.** First step without the game: which second field of a gem's data the save keeps, top of [plan 101](../OblivionRemastered/plans/101_smart_soul_gems.md). New branch `feature/soul-wear` from `0.5.0`, folder `.work/ft_soul_wear`, both do not exist yet.
- Two of the 15 arrows of run c2 were missing on the dead man. Likely the game's own rule: the TES side puts an arrow into the inventory by the old `iArrowInventoryChance`, Unreal by 100 %. Read in the code, C15 decides.
- Keep `.work/ft_combat_mods` and `.work/combat_src/run3` (both DLLs for the run) and `runs`.

KNOWLEDGE: the two sources of an arrow's damage on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), «An arrow that hits somebody» · the module and two readers of the executable on the [internal map](PROJECT_ARCHITECTURE_INTERNAL_MAP.md) · EXP-0747 corrected.

### Handover of the seat ssr_marks, session fb0b67, 23:52

The chat closed at 86 % of its window. No game, no lock and no file of this seat is left in the installation, 0.4.2 (7c3aec8f4fc7), 681 files equal at 23:50.
- [ ] **Reflections, first here:** the list «Resume here» on top of [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) with every command: judge `quick*` and `smooth_*` of run far2, `go_far.py third1 record`, the marks with and without the plugin, the hero in shallow water. [Report far2](testcases/reports/2026-12-22_ssrfar267_far2.md): no flicker in a held block, Nikolai has not looked yet. Plugin ba49983288c4 in `.work/ssr267/diag`, `feature/ssr-fix` a1993da.
- [ ] **Marks on the whole hero:** `feature/ssr-marks`, ddf69ff public, 9e50a7b private, [cases](testcases/TC_komp_ssr_marks.md). Green without the game, never run in it. The build step `tools/pack050/reflections.py` is there and tested.
- [ ] **Camera on the wheel:** `feature/camera-wheel`, 72f3293 and 73c6931, one command in `plans/NEW_camera_wheel.md`, «Next step». The middle button is repaired in the module, the first game run is open. Nikolai turns the wheel himself before the merge.
- [ ] **Lips:** with the coordinator, [bug 274](bugs/274_komp_voice_demo_crashes.md). Run king_fix1, Nikolai played it from 23:45 to 23:50: exit 0, no new crash record, the mouth closes early because the length of the animation stayed English. Picture without sound in `.work/voice_lipsync/runs/king_fix1/owner2.mp4`, 23:46 to 23:49.
- Kept on disk: `.work/ssr_marks/lip` (420 MB) and `lengths.py` for the lips, `.work/ssr267/far2` (1.1 GB) until it is judged, `.work/voice_lipsync/{lips_broken,lips_fixed,scene_fixed}`. Delete them when these works close.
- KNOWLEDGE: events of the hero's gear and custom depth, and the messages of the core without their actor, in the [engine notebook](../OblivionRemastered/researches/132_instances.md) · the format of a mouth animation in bug 274 and `lips_check.py` · `testcases/tools/komp_dev_files.py` puts development files over the pack and takes them out to the byte · EXP-0744.

- [ ] Kept from the [seat runs](PROJECT_HISTORY.md#23-december-2026--handover-of-the-seat-runs-moved-by-the-seat-combat): the difficulty module has not been in the game, its command stands under «Three works of 0.5.0» above.
- [ ] Kept from the [seat souls of 21:50](PROJECT_HISTORY.md#22-december-2026--handover-of-the-seat-souls-2150): growth of the world by the difficulty slider (plan 132 in `feature/difficulty-scale`) · the texts and the chart of 0.5.0, [bug 191](bugs/191_komp_damage_scale.md) · [bug 264](bugs/264_komp_soul_trap_vanish.md), the rat.

## 21 December 2026 16:56 Minsk · resumed on 23 December · creature generation in Full 0.5.0

[OWNER] 23 December 2026 02:35 Minsk to the session f91bfc · «Было бы хорошо продолжить делать генератор NPC». The seat `creatures` works on it since then, without the game until the coordinator gives the turn. 02:41 · «Делать нативными средствами игры там, где можно - это верно».

- [ ] 🎯 **State at 02:51: the way has changed.** The game has its own recipe for a creature with a personal record, CreateFullActorCopy. Design, evidence and what refutes it: `plans/NEW_native_birth.md` of `feature/creature-generator`, folder `.work/ft_creature_generator`. The custom constructor of design 135 is given up.
- [ ] **Next: the run that decides, ready as one command.** `python -B -X utf8 testcases/tools/komp-scene/actor272/run.py go n1`, lock `kumm-creatures`, 20 minutes, [cases](testcases/TC_komp_native272.md). The turn comes from the coordinator, after the cases of 0.4.3. After a failed case: `run.py stop n1a` or `n1b`, then the lock.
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
