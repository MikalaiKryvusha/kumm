# KUMM — Current Status

<!-- main043 -->
## 23 December 2026 · session ef0443, the main agent, at work · read this first

[OWNER] 23 December 2026 Minsk · 14:38 «насколько мы близки к релизу 0.4.3?» · 14:41 «графики эти красивые у тебя получились, их бы в релиз ноутсы и в руководство пользователя» · 14:41 «а наш регулятор сложности готов? может его тоже в 0.4.3 можно взять?» · 14:42 «делаем сейчас, что навык скрытности выше 100 продолжжает делать героя менее заметным» · 14:43 «всё переводим на формулы» · 14:43 «на высоких уровнях скрытности оттадча от навыка все меньше и меньше по логарифму и закону убывающей отдати» · 14:44 «и до 100 тоже логарифм» · 14:44 «Все делаем логарифмический формулой» · 14:48, after the page formula.html, «нравятся графики скрытности, делаем».

- [x] ✅ **His game holds the far water, combat and the soul gems since 14:24,** trial pack 0dd01f716b4d, number 0.5.0, `.work/pack050/trial2`. Seen on his Niben bridge first, [run](testcases/reports/2026-12-23_komp_trial2_bridge.md). Called at 14:38. Shadows on «Высоко» in his own settings, copy of the old ones `.work/water_menu/owner_1425`. Way back in the report.
- [ ] 🎯 **Combat module, build 4,** helper2 does it: no steps and no ceilings, one formula for the hero's skill, E(S) = 100·log2(1 + S/100), for hiding, footsteps, the hidden spell and the hidden shot. Approved by him at 14:48 on the page `../OblivionRemastered/releases/0.5.0/comparison/stealth/formula.html`, made by `testcases/tools/komp-combat/formula_page.py`. An earlier formula with a linear part up to 100 is void. Then run c7 on build 4, c6off, c6en. Afterwards the hash and the build time go into `SEEN` and `COMBAT_BUILD` of `tools/pack043/build.py`, and his own game gets build 4.
- [ ] 🎯 **The curves of stealth** into the notes and the guide, both languages, helper2. The paragraph on stealth waits for C9, C10 and C18.
- [ ] 🎯 **Difficulty slider,** one game run after combat: `python -X utf8 testcases/tools/komp-difficulty/run.py go d1 .work/ft_difficulty_scale`. Passes at once, then it joins 0.4.3 with texts and guide, told to him at 14:42. A fault sends it to 0.5.0.
- [ ] 🎯 **Launcher 0.5.3 is needed.** The guide cannot lie in the root of the game: every launcher refuses the whole pack then. It goes into `KrinikOblivionModPack/`, and 0.5.2 does not look there, it shows its own older guide. Done in the branch `release/launcher-0.5.3`, `.work/launcher052`, 6b5d27e, local, G1 to G6 pass. Open: the final PDF embedded, notes, Defender report. Published only on his word, together with the pack.
- [x] ✅ **V8, the intro film speaks Russian,** [cases](testcases/TC_komp043.md).
- [ ] **P3,** an update with too little space, then the whole candidate in the game in both languages, one independent reviewer, his word on the notes.
- Candidate `cand6` efcaf2e2c22f is spoiled by the guide in the root, build `cand7` when combat 4 is there.
<!-- /main043 -->

## 23 December 2026 · handover of session eb1c91, the main agent · resume here first

[OWNER] 23 December 2026 Minsk, while he played · 13:22 «ты мне включи в настройках на постоянноку» · «я так играть тебпрь буду» · 13:31 «почему-то уроны в голову не работают» · «в момей сборке это стоит?» · 13:32 «стою на мосту Небей, вдали вода не отражает» · «в остальном красиво, но не хватате FPS» · 13:34 «может можно с увеличением расстояния упрощать лучи?» · 13:39 «А земля дальняя отражается?» · 13:41 «Туман дальний отражается?». All were answered in the chat.

- [ ] 🎯 **1. The new far water into his game.** `feature/water-rays` 650d830 and 692dd60, build 13: far shore, far forest and snow mountains stand in the water, [notebook](../OblivionRemastered/researches/132_instances.md#23-december--water-by-hardware-rays-what-it-costs-and-what-it-loses). The VALUES were seen in the game, the MODULE with them not yet. Cases W14 and W15 of [TC_komp_water_rays](testcases/TC_komp_water_rays.md): `.work/water_menu/start_at.py <run> bridge` starts at his bridge with his settings, rays on. Then compose and install for him, together with combat and the soul gems. He plays now with build 12, 778cfc4772d8, rays ON in his settings.
- [ ] 🎯 **2. Decided: his shadows go to «Высоко», not applied yet, the coordinator does it.** [OWNER] 23 December 2026 14:20 Minsk · «Да, пусть тени на высоко мне поставит, если они такие прожорливые». He named the shadows only, global illumination stays on «Ультра». Shadows alone: bridge 57.9 → 66.0 FPS, lake in the sun 52.6 → 55.7. Global illumination on top: 69.2 and 55.6. [Page with three pairs](../OblivionRemastered/releases/0.5.0/comparison/water/far/index.html). Write `ShadowQuality` 2 through the page of the game (`testcases/tools/komp-water/levels.py` shows how), keep a copy of his settings first.
- [ ] 🎯 **3. Combat for 0.4.3 and for his own game.** Results of the runs stand below this list. He expects head shots in his game.
- [ ] 🎯 **4. Pack 0.4.3, folder `.work/ft_build43`.** Soul gems and combat are joined into `tools/pack043/build.py` (`--combat <SDK>`, SDK = `.work/komp112/manager215/sdk/src/include`), the plugins are pinned to the bytes seen in the game, `combat.py` had left out the four variants with the other speech, repaired. Tests: `test_build.py` needs PACK042, GAME, WHISTLE (`OblivionRemastered/_library/_downloads/batch6_qol2/Horse Whistle RU 3155 …zip`), SCRATCH, SDK. The pages are written for both features, 126 mods, 16 of ours: `.work/komp043/feature_docs.py souls,combat` makes them anew from the approved 13f2fe8, with `souls` alone when combat stays out, then `.work/komp043/ledger.py`, then `tools/pack043/notes.py . --write`. The guide as PDF is made, 54af137, one cover page, G5 passes with launcher 0.5.2, its texts wait for his word and the paragraph on stealth for run c7. **Next:** the guide into the root of the game, all four editions · compose with `--english --voices --combat` · one independent reviewer · the runs of point 5 below in the older section · show him the notes.
- [ ] **5. After 0.4.3:** his settings for more FPS, the plates in the dialogues, as in the older section.
- Tools of today: `testcases/tools/komp_owner_play.ps1` starts the game for him, never `komp_run.ps1` · `komp-water/menu.py`, `hot.py`, `levels.py` · the combat stand has its own save and settings without rays, `.work/combat_src/stand`.
- KNOWLEDGE: EXP-0768, a test object that copies the game is a claim about the game · rows of the settings page, wrapped array elements, 300 % screen scale on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · the notebook on far water, the mist that changes the whole light, the price of his quality levels.
- Keep: `.work/pack050/water1` (his installed pack), `.work/water_menu/backup042`, `settings_before`, `bridge`, `bridge_off`, `runs/br1`.

<!-- combat c6 -->
**Combat run c6, 23 December 14:02 to 14:11, [report](testcases/reports/2026-12-23_komp_combat_c6.md). His game holds no combat files, the lock is free.**

- Pass: a creature's head exactly twice, 8 of 8 · a miss changes nothing · a hidden spell by touch, over time and with two effects, x2.5 each.
- [x] **The stand is repaired,** 23 December 14:28, seat `helper2`: a free staff 00091325, the bear's body from its flank, an archer with a bow alone, both targets of the area spell side by side, a quest window is closed before each step. Offline `test_stand.py` and `test_steps.py` of `testcases/tools/komp-combat`, in the game not yet.
- `stand.py` works on a pack that holds the module: the same file stays, only the probe goes in. For `control` the pack's module waits in `run3/aside` and comes back with its hash checked. 🔴 After a run that broke off: `run.py stop <run> .work/combat_src/run3`, otherwise his game has no combat module.
- [ ] 🎯 **Seat `helper2` plays when the coordinator gives the game:** `go c7 .work/combat_src/run3 beast area tools posture rat message cost again window`, `control c6off … plain cost arrows_of_the_body`, `english c6en … message cost`.
<!-- /combat c6 -->

## 23 December 2026 12:53 · handover of session cf1bf3, the main agent

[OWNER] 23 December 2026 12:52 Minsk · «До выпуска 0.4.3 осталось:» · «Делаем» · «в новом чате, этот закрывай, дай промпт для нового чата». 12:53 «воду лучами мне локально сделай, я поиграю посмотрю» · «Боевой мод» · «тоже хотелось бы в 0.4.3». Earlier today: 11:47 «ТЫ ГЛАВНЫЙ АГЕНТ - КООРДИНАТОР сборки Krinik Oblivion» · 11:50 «Главная фича - русская озвучка. что успеем еще сделать - тоже войдет в 0.4.3».

- [x] ✅ **Launcher 0.5.2 is released,** 12:21, the guide of 0.4.3 inside, [plan](plans/launcher052_disk_space.md), [runs](testcases/reports/2026-12-23_launcher052.md). Older launchers from 0.4.0 on update to it. It lies in his game, his shortcut names 0.5.2. Sent to LTSharpe: [issue 125](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/125), look whether he answered, [bug 202](bugs/202_komp_load_hang.md).
- [x] ✅ **Water by rays stands in his own game and is ON,** 23 December 13:22. W1 to W5 pass, a defect was found and repaired on the way: the row switched and nothing happened, [run](testcases/reports/2026-12-23_komp_water_switch.md). [OWNER] 13:22 Minsk · «ты мне включи в настройках на постоянноку» · «я так играть тебпрь буду» · «чтобы я не переключал». **Installed: the trial pack 778cfc4772d8, number 0.5.0,** `.work/pack050/water1`, it is 0.4.2 with the switch and nothing else. Combat runs on it, only the update test of the release needs 7c3aec8f4fc7 back: `komp_restore.py` with `.work/water_menu/backup042`, afterwards `komp_switch.ps1 -Pack .work/pack050/water1 …` again. 🔴 After the release of 0.4.3 his game takes 0.4.3 WITH the water, never without: the launcher refuses a lower number, so the agent does it. His settings before: `.work/water_menu/settings_before`. Open: W6 to W15.
- [ ] 🎯 **SECOND: combat joins 0.4.3.** The commands stand in the next section: `go c6`, `control c6off`, `english c6en`. When they pass, its step goes into the composer of 0.4.3 like the soul gems, with dossiers, credits, guide and notes. What fails and is no quick repair is told to him with the choice: wait or release without it. Open with him: which of the approved foreign combat mods it replaces, bug 255.
- [ ] 🎯 **THIRD: release pack 0.4.3,** [epic 175](../OblivionRemastered/plans/175_EPIC_komp043.md), [cases](testcases/TC_komp043.md), folder `.work/ft_build43`, private branch `0.4.3-build` 90bda6d, public branch `0.4.3-build` 13f2fe8 in its `github`, local only. In this order:
  1. **Soul gems, then combat, into the composer** `tools/pack043/build.py`. Model: `souls` in `tools/pack050/build.py` of `feature/soul-wear` (`.work/ft_soul_wear`, c2838b0 and 5a7e401). Take the files, do not merge that branch, it holds all of 0.5.0: `tools/pack050/souls.py`, `soul_sentence.py`, `test_soul_sentence.py`, `github/mods/KrinikOblivionSmartSoulGems`. Module 0.3.1, the DLL seen in the game is `_work/dll31`. 🔴 The soul sentence and `strings.py` of 0.4.3 write the SAME container, MagicLoader_P.utoc and .ucas: the second step has to start from the bytes of the first, else the Russian texts or the charge are lost. The English window was never looked at.
  2. **The guide into the pack,** all four editions, `Krinik_Oblivion_Mod_Pack_0.4.3_guide.pdf` in the root of the game, because the one inside launcher 0.5.2 has the old line about the frame limit. Case G5 of `komp052_guide.py`.
  3. **Texts for the soul gems:** a row in `docs/guide/mods.json`, the counts (124 mods, 14 of ours, also on the cover), guide, README, the three pages of the release, credits. PDF by `node docs/guide/render.cjs` with `KUIPS_ROOT=D:/work/ai_sandbox/KUIPS`, the cover has to stay one page. The other texts are approved, 12:38.
  4. **Compose** with `--english --voices`, tests of the composer, one independent reviewer for the whole batch ([rule 31](HOUSE_RULES.md)). Stage as in the [delivery run](testcases/reports/2026-12-23_komp043_delivery.md), update and clean installation by the released launcher, commands in runs 17 and 18 of the launcher report.
  5. **The whole pack in the game:** T1, the soul gems, combat, one talk, a series of loads, both languages. **P3,** an update with too little space. **V8,** the sound of the intro film: neither the Russian nor the English sound was found in our recording.
  6. **Show him the completed notes,** then publish on his word by the [checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска). `main` takes `0.4.3`, tag v0.4.3 is Latest, public issue 5 is closed with a link, `0.5.0` takes `main` the same day.
- [ ] **After 0.4.3:** soul gems and combat into `0.5.0` · water by rays goes on with his word after he has played, top of [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) · the mockup of plan 166 waits for four pictures of the water run · **his own game faster,** [OWNER] 10:47 Minsk · «а ты сможешь потом мне настройки графики оптимизировать? чтобы FPS поднять немного в моей копии игры?»: keep a copy of his settings, measure each setting at two or three places, show pairs, he decides · plates behind the names in dialogues, Better Dialogue Menu 3289, [candidate](ideas/oblivion/nexus-3289.md).
- [x] ✅ **Disk D is clean,** [OWNER] 12:40 Minsk · «диск Д от мусора почисти мне, плиз». Free 93 GB. Kept: `voice_lipsync` and `komp043` until 0.4.3 is out · `komp_research` (film 3) · `komp041/_work/full05` and `pack050/base042` (update tests, composer) · `launcher_old` (the four older EXE, two tests read them) · `souls_runs` · `komp112` without its pictures, the creature generator reads it · `launcher052`: `testcases/tools/komp_launcher_tree.py` names it as the source of every launcher test, point it at `.work/ft_build43/github`, then `git worktree remove`.
- The game holds the trial pack with the water since 23 December 13:18, see above, lock free. No other session runs. The seat on the board was `release043`, the row `coordinator` belongs to the closed chat 5e55c007 and cannot be freed by another one.
- KNOWLEDGE: a person without a running quest opens an empty talk, EXP-0765 and the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · before deleting a work folder count its readers over all tools, EXP-0767 · one launcher window per Windows session, a leftover test process blocks every launcher, EXP-0766 · tools of a launcher release, `komp_launcher_pages.py`, `komp_defender.ps1`, `komp052_guide.py`, house rules reference, section 6.
- **Not done in this closing:** a separate judge pass. The digest of the released EXE, his shortcut, the receipt of the game and issue 125 were looked up once more at the end. The texts of the guide had no independent reader but Nikolai.

## 23 December 2026 · handover of the seat combat, session 0774a9, closed at the owner's word

[OWNER] 23 December 2026 11:51 Minsk · «закрывай твой чат»

- [x] **Bug 202:** 10 of 10 loads of the pack with the voices reached the world, 11:37 to 11:56, the least memory Windows had left was 0.27 to 0.52 GB, no fault of the driver, no window. [Report](testcases/reports/2026-12-23_komp202_loads.md), [bug](bugs/202_komp_load_hang.md). One hang in 17 loads, cause not proven, nothing points at the voices. The main agent decides whether it still holds 0.4.3. The [draft for LTSharpe](bugs/202_ltsharpe_issue_draft.md) is complete, **not sent, it waits for Nikolai's word.**
- [ ] 🎯 **Combat goes on in a new chat, nothing of the new cases has run in the game.** When the turn comes, 0.4.2 installed, from KUMM, one command after the other: `python -B -X utf8 testcases/tools/komp-combat/run.py go c6 .work/combat_src/run3 beast spells tools posture rat message again cost` · `… run.py control c6off .work/combat_src/run3 plain cost arrows_of_the_body` · `… run.py english c6en .work/combat_src/run3 message`. The runner takes the lock kumm-combat itself, reports a step that breaks and goes on. A broken step can be a silent remote, EXP-0763: play the rest again under a new run name. Cases C4, C6 to C13, C15, C16, C18, K1 in [TC_komp_combat](testcases/TC_komp_combat.md).
- [ ] **After the rat:** `python -X utf8 testcases/tools/komp-combat/stealth_page.py D:/work/ai_sandbox/OblivionRemastered/releases/0.5.0/comparison/stealth .work/combat_src/runs/c6/rat.json` puts the measured marks on the page Nikolai asked for at 11:21. He has the page without them. Tell him the measured distances.
- [ ] **Then the merge of combat:** a row in `tools/pack050/build.py` as soon as `feature/soul-wear` has brought the third argument `read`, dossiers 2745, 4498, 1921, bug 255, credits and guide.
- [ ] **Difficulty, marks, camera:** first runs, commands in the section of 23 December below. The branches hold `0.5.0` and are pushed. The offline tests of combat and difficulty pass, those of the camera and the marks were not run after the merge.
- KNOWLEDGE: shaders, the garbage collector and the end of a load, values of light and sight, all on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · the stealth numbers in metres in `plans/NEW_combat_mods.md` of `feature/combat-mods` · EXP-0761 · the newest LTSharpe is 2.0.2 and the newest UORP 1.0.9, both are in the pack, looked up on 23 December 11:50.
- Kept on disk: `.work/hang_0835` (14 MB) until bug 202 is closed, `.work/combat_src`, `.work/ft_combat_mods`, `ft_difficulty_scale`, `ft_camera_wheel`, `ft_ssr_marks`.

## 23 December 2026 · the works and their state

[OWNER] 22 December 23:41 Minsk to the coordinator · «0.4.3 будет посвящена русской локализации + то, что еще успеем сделать» · 23:34 «Приоритеты: русская озвучка, боевой мод и камни душ, отражения на воде». [Handover of session 2beffd and the table of the night](PROJECT_HISTORY.md#23-december-2026--the-handover-of-session-2beffd-and-of-the-seat-ssr_marks-moved-by-the-coordinator-1b5a33).

- **0.4.3:** T1 to T11, V1, V4, V5, V7, V10, P1, P4 and P5 pass, V2, V3, V6 and V9 in part, V8 and V11 are open, [cases](testcases/TC_komp043.md), [epic 175](../OblivionRemastered/plans/175_EPIC_komp043.md). On 23 December 08:17 the prison scene spoke Russian from the first taunt to the secret door with every line whole, [run](testcases/reports/2026-12-23_komp043_prison.md). The update by the players' launcher holds, broken off too, [run](testcases/reports/2026-12-23_komp043_delivery.md). Both candidates are `.work/ft_build43/_work/cand3` without and `cand4` with the voices. **Open:** P2 (removal, on a copy by `--clean-voice`, command in the case file) · P3 (too little space) · the sound of the film (V8), `.work/komp043/prison_0802/movie.wav` · Sheogorath in his palace · a line that the author's archives really cut · the public notes, local branch `0.4.3-build`, d2c2fbe, not pushed. The release waits for Nikolai's words, see the run block.
- [x] ✅ **A player who cuts a line short with E does not bring the game down,** 23 December 11:02 to 11:31, 55 lines of eleven people on the pack with the voices, the Emperor among them, [run](testcases/reports/2026-12-23_komp043_skip274.md), [bug 274](bugs/274_komp_voice_demo_crashes.md). The crash of 04:42:52 came from our own script. Not covered: a gamepad, an attack in the middle of a talk.
- [x] **A hang while loading, once, 23 December 08:35,** on the pack with the voices: ten counted loads went well after it, see the handover of the seat combat above.
- **Souls** are in `0.5.0`. Wear of gems, module 0.3.0, holds in the game, [run](testcases/reports/2026-12-23_komp_soul_wear.md) of 23 December 07:33: E1, E3, E4, E5, E7 pass, E9 too, the numbers survive a restart. Open: the sentence of the window («Заключена: 450/1600 душа», a line of the language tables), E6 at the altar, the row and the details of the inventory, then the merge.
- **Combat, the seat is free since 23 December 11:56,** then difficulty, the marks and the camera. The open cases are steps of `testcases/tools/komp-combat/more.py`: `run.py go c6 .work/combat_src/run3 beast spells tools posture rat message again cost`, then `run.py control c6off .work/combat_src/run3 plain cost arrows_of_the_body`, then `run.py english c6en .work/combat_src/run3 message`. None has run yet. All four branches hold `0.5.0`, the offline tests of combat and difficulty pass. Page about stealth for Nikolai: `../OblivionRemastered/releases/0.5.0/comparison/stealth/index.html`.
- **Combat** build 3: head shots 40 of 40, from hiding the head takes twice the body and the sneak bonus holds, a hidden spell x2.5 and x3, arrows stay in the head and every one reaches the pockets, [run c4](testcases/reports/2026-12-23_komp_combat_c4.md), 07:11 to 07:28. Open before the merge: C4, C6 to C13, the controls without the module, listed in the verdict of the report. Nobody holds the seat.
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
