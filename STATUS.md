# KUMM — Current Status

## 27 December 2026 · Coordinator 22 on duty since 15:16, chat a2b7ba79-0c8a-45ae-8b1d-fafd9c9abd67

🧭 **Decided by him at 15:16,** [interview 071](interviews/interview_071_komp_next_steps.md), all eight answers, carried into plans 189, 176, 183, 184, GOAL and bug 312: **0.6.0 is the thirteen approved mods, the generator and the quality of things go to 0.7.0,** «Генератор и качество переезжают дальше, на 0.7.0. 0.6.0 посвящаем наполнению игры согласованными модами». The next skills are the bow and the cold weapons, by graphs together with him. Quality everywhere but in things of the story. The shadow of the bow is hidden. The test of NordVPN waits.

🎯 **His word of today for the order of work,** 14:50 to the helper db1cc21d: «Есть много других более важных модов!», «И из партии, что я одобрил», «И наше качество предметов, и наш генератор NPC». [Plan 189](../OblivionRemastered/plans/189_EPIC_next_versions.md), first chapter. Small repairs of 0.5.1 never hold the big work.

👥 **The team,** `.work/team21/ROSTER.md`, seven chats, new works since 15:22. The liaison db1cc21d commits for the Codex chats and makes the button «Удалить» with quality_p. wild21: the seven mods of nature, `.work/ft_wild21`. people21: Outer Suburbs and Empire Heart, `.work/ft_060_suburbs`. life21: the two crashes of 13 December, [bug 09](../OblivionRemastered/bugs/09_world96_stand_crashes.md), and a check of the forms without a model. quality_m: the numbers of the bow and the cold weapons, `.work/ft_060_combat`. The coordinator: Pell's Gate, Elven Gardens, Wither's Lodge, Unmarked Locations, `.work/ft_060_places`, and the merge into the branch `0.6.0`, which grows from `0.5.1` in both repositories. Generator and quality stand at a clean cut: life21 d71c809 and e53ae81, people21 d78b834 and 5fc04d4, quality_m bb54972, quality_p a59a965. Only the coordinator starts the game, the order is 0.5.1, then 0.6.0, then the wishes for 0.7.0 in `.work/team21/RUNS.md`. The film chat is 5a3ba1e2-5dcd-4ae0-a496-8a2d45dd125c.

**In his game:** own1, catalogue ee17791b2270, `.work/komp051/own1`: 0.5.0 with KrinikOblivionCombat build 5 and KrinikOblivionGraphics build 40, the label says 0.5.0. **The film chat has the game since 15:07 for 75 minutes,** lock `kumm-film4`, it writes to coordinator 22 at its end.

### Where to continue

- [x] 1. ✅ **The team is greeted** and has its new works, 27 December 15:26.
- [ ] 2. 🖼 **The English half of two pictures.** He took A and G at 15:10, the sign of Skingrad and the porch of the inn at the Imperial Bridge. They stand in the Russian half of the notes and on the page of the release, public main d79fa47. The plates are Russian, so the English half wants a run of Full EN: `.work/coord21/shoot.py`, `go "-20000 28200 2880"`, `cam 3840 "sign -20143 27857 2765 328 420 130 66 10"`, `go "134500 -21500 1050"`, `cam 3840 "inn 134975 -21963 887 95 950 210 140 20.2"`, the crop 2400x1350 at 300,500. Then every other picture of 0.5.0 by his question, does it face the viewer, `sliders_*.webp` first: a wall of an inn.
- [ ] 3. **The next run of the game, one start,** `. .work/pack15/env.sh` (BASE is the base f17, the recipe is own1): Q8, Q9 and English of [the quick key](testcases/TC_komp_quick_weapon.md), saves `.work/coord21/saves_q` · the skeletons, `.work/ft_delspell_probe/spines.lua` with `spines.md` · W17, W10 of bug 315 · C3, C4 of [bug 303](bugs/303_komp_first_start_mark_before_numbers.md) · names of a spell, a staff and a potion, [bug 173](bugs/173_komp_altar_name.md), the way of naming is `altarNameBox` of actions.lua and the Create input, never `RegisterSendClickedCreate`. Then the wishes of the five.
- [ ] 4. **0.6.0,** [plan 189](../OblivionRemastered/plans/189_EPIC_next_versions.md): every approved mod becomes a row of the composer, by the model of `tools/pack050/roads.py`. Then one run of the game for the whole batch. Row 6 of 0.5.1 (charge of a gem in the bag) and row 13 (the shadow) come before the release of 0.5.1.
- [ ] 5. **The button «Удалить» of the menu of magic** is made by db1cc21d in `feature/051-magic-delete`, `.work/ft_delspell`: a native mod of our own with a question before it deletes, his wish of 14:59, the old Delete Spells does not suit him.
- [ ] 6. 🔴 **NordVPN is not to be touched without his word.** The watch lies ready in `D:/work/ai_sandbox/_tools/nordvpn/nordvpn_watch.ps1`, not installed, its repair NOT-TESTED, EXP-0903. His answer of 15:16: «Пока откладываем эти работы».
- [ ] 7. **Row 8, the list of mods:** the still is there, `.work/sliders8/runs/q0a/modlist.webp`, nobody has read it yet, [bug 02](../OblivionRemastered/bugs/02_own_mods_no_meta_in_mod_list.md).
- [ ] 8. **Epic 186, phase 7:** answer players, `node testcases/tools/komp_player_watch.mjs` in the background, nobody has written until 14:51. 0.5.0 proves itself until 10 January 2027, then the list of old releases goes to him.
- [ ] 9. ⚠️ **No judge pass at this closing,** owed with the one reader of the batch of 0.5.1: bug 206 (combat.cpp, its tests), the two rows of `build.py`, `mod_versions.py stamp`, `komp_saves_back.ps1`, `komp_exe_find.py`, and what coordinator 20 named: `media-gate.mjs`, `komp043_publish.py` upload, `komp_draft_look.cjs`, `private_pages.mjs`.
- [ ] 10. **LTSharpe:** no answer yet in issues 123 and 131. The branches `docs/ssr-report`, `docs/perffix-2.1.0`, `feature/ssr-fix`, `feature/ssr-marks`, `docs/media-0.5.0` of the public repository are never deleted.
- [ ] 11. **Named to him and open:** a full chest, frames with the game in front (L4, A6), the camera on horseback, the voice of the atronach by ear.

✅ **Done by coordinator 21:** the quick key puts the worn weapon away and draws it, seen in the game and filmed, [report](testcases/reports/2026-12-27_komp051_quick_key.md) · the notes of 0.5.0 speak of what a player gets, both languages, 14:55 · the composer gives changed modules their number · a tool brings the saves back after a crash of the computer.

**Both halves of the pack,** .work/ft_047, branch `0.5.1`, private ca47a19, public 12c15e4, pushed. The public main has gone on with the notes of 0.5.0, take it into `0.5.1` before the next notes. **The drive D:** never below 120 GB. Keep `.work/trial047/f17`, `.work/komp051/own1`, `.work/film4`, `.work/komp_research`, `.work/pack15`, `.work/coord21/shots`. After a restart of the computer: `node tools/private_pages.mjs start` and `.work/team21/phone.mjs`. Several chats write into one tree: commit with paths, `git commit -F <file> -- <paths>`, never `git add -A`.

KNOWLEDGE: F belongs to Unreal, the quick key on the game map · NordDNS stands up 18 s behind the connection, EXP-0903 · what the notes never say, the checklist of releases · `komp_exe_find.py`. The block of coordinator 20 stands [in the history](PROJECT_HISTORY.md#27-december-2026--the-second-block-of-coordinator-20).

### Other open work

- [ ] 4b. **Film 4,** [plan 188](../OblivionRemastered/plans/188_film_4_wow.md), left to the judgment of the agent, [OWNER] 27 December 2026 11:03 Minsk · «Давай со мной не будем согласовывать, давай на твоё усмотрение». One hero, a mage with a torch, from the dark to the dawn, twenty-five shots cut on the bar. Two windows are filmed, runs f4a and f4b of 27 December, by the chat afb1e063, closed at 80 %. Its successor «Рекламный ролик сборки · третье окно», chat 5a3ba1e2, open since 14:30, goes on alone, coordinator 21 (d01243d3) only gives the game and looks at the finished cut before Nikolai. [The stage](testcases/tools/komp-film4/README.md) works. **Accepted:** bars 1 to 4 (fire in his hand, the arches, the capital), 16 to 18 (the arch at the bridge, the statue of Kynareth), 21 to 28 (the whole Arena, four mages, frost, violet gates, the slow blast with two daedra). A `.json` with the verdict lies beside every take. **Drafts:** `film4/rough/animatic_theme_bare.mp4` and in 4K `film4/master/film4_ru_theme_draft.mp4`. **Next, the third window:** the road with the three who follow him (13 to 15), the hall (9 to 12), the ruins (7, 8), Cheydinhal and Bruma (5, 6), the hill (19, 20), the end of the battle with the hero in the frame (29), the dawn (30, 31). Their places were found anew by the land of the plugins, `sight.py`, seen in the game by nobody yet, `bash .work/film4/kit/scout1.sh` scouts four of them in one chain. Bars 3 and 16 are dark on a phone, lift them by the hour or by light in the frame, coordinator 21 at 14:26. [The sounds](testcases/tools/komp-film4/SOUND.md) are laid by `mix.py` out of the archives of the game, no visible start, heard by nobody yet. Then `master.py`. His words of 12:39 and 12:40: the hero has no face, nothing is compared with the original game, «это не эпик, а словно мы пытаемся что-то даказать и в чем-то оправдаться». Owed: a judge pass over the stage. KNOWLEDGE: what the stand can do and its traps in EPIC.md, EXP-0898 and EXP-0899. The game is asked of the coordinator, the lock is `kumm-film4`. Every take, sound and cut of it lies in `F:/ai_sandbox/KUMM_TEMP/film4`, [OWNER] 27 December 2026 11:16 Minsk · «Можно наше видео черновое на F вести, например. На D и без этого от сборки много мусора копится». Keep `.work/film4` (scripts alone) and `.work/komp_research`, its folder film3 has moved to F.
- [ ] 4a. Film 3 and the original voice archives remain. Since 27 December 2026 the films of 0.4.0 and their sources lie in `F:/ai_sandbox/KUMM_TEMP/film3`, 976 files compared by SHA-256, the raw takes of film 2 beside them in `film2`, 166 files. Two redundant voice extracts were deleted after archive verification.
- [ ] 5a. 🧱 **How a thing keeps its properties is decided by the team** and told to him at 22:33, [the decision](reports/komp_item_storage_2026_12_24_ru.md): fields in the thing itself, the record of its quality in memory alone. Final after three measurements in the game, no module before them.
- [ ] 5b. 📋 **What he has asked for and has not got,** [the list](reports/komp_wishes_2026_12_24_ru.md) of `care047`, he has the link. The mods in it have their versions since 25 December, point 4.
- [ ] 5c. ❓ Without an answer: one ring drawing for 225 rings, `icons047`, the records could be split.
- [ ] 6. ⚖️ **[Epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3:** [verdicts](ideas/oblivion/VERDICTS.md), 57 keep, 13 repair, 2 take out, 84 open, `komp_verdicts.py` checks it. tour_1002 has no still, the game fell before the first one.
- [ ] 7. 🎬 **The page of 0.4.5:** the Russian map with the cursor, blocks docs056 and game045d. Four promises wait for a run: `sounds`, `unvoiced`, `guard`, `noise`.
- [ ] 10. **Open points of two closed seats,** [in the history](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046i-and-game045d-moved-out-of-statusmd-by-main045j): pictures and films for the page of 0.4.5, five settings of Better Enchanting, folders to clean, `.work/sliders8` and `.work/icons293` among them.
- [ ] 9. Keep launcher056 for komp_candidate.py, OblivionRemastered/_work and .work/m166/fonts for current work. Review pending run folders when the corresponding reports close. Keep original media and archive sources.

🔴 **His game always holds the newest build with every work in it,** rule 47 of HOUSE_RULES_REFERENCE.md, and on his screen only a build with his water by rays. `turn.py back` to an older pack is never the end of a run.

❓ **For Nikolai, no hurry:** the repair of the dungeons, [bug 290](bugs/290_DONE_komp_threat_level_of_dungeons.md), is in 0.4.6, he may take it out · may TesSyncMapInjector leave, [card](ideas/oblivion/nexus-1272.md), may AAA_EOBHookPad, may DisplayDateTimeLocation, [bug 181](bugs/181_komp_clock_widget.md), the advice is yes three times · Enemy Threat has an enabled target lock on the middle button, the physical interaction with camera switching is unverified · «Исправленная ваниль» gets one thing in 0.4.6, the button «Отзыв» off the second thread · the ear: 5720, 5728, 5689, 4957, 5874 · horses in the generator, the advice is to leave them out · the weather in the launcher, [idea 38](ideas/oblivion/38_launcher_snow.md) · whether the skills go into 0.5.0 · Russian names for spells and potions, [bug 173](bugs/173_komp_altar_name.md). · in the menu «Графика» the long names of rows are cut two letters earlier than on the page of the game, does it disturb him.

**After it, agreed with him, no code begun:** 🎨 [the quality of things](ideas/oblivion/37_item_level_and_quality.md), it needs an epic plan · 🧠 [skills without an end](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), one skill in a version from 0.4.7 on. 🔴 Every mechanic of a skill is talked over with him before any code, his word of 24 December 17:48.

⚗️ **Alchemy, the first skill, is decided** in all its numbers since 25 December 2026 13:20, [plan 185](../OblivionRemastered/plans/185_epic176_alchemy.md), first chapter. How the game counts a potion and what stops Alchemy at 100 in Full: [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md). The price of a level is proven in the game, case A1 of [the cases](testcases/TC_komp_alchemy.md). To be read before the code: who reads the skill for the known effects and for the brew of one herb.

⚠️ Owed: the judge pass over the works of 24 December outside of 0.4.6, the seats `main045f` to `main045i`. The works of `main045j` after 20:03, the repair of bug 301 and the joins of `feature/water-rays`, have been read by nobody else.

⚠️ Owed by `main045k`: the judge pass over its own work after 21:50, the cause and build 32 of bug 301 and the merge into `feature/water-rays`, asked of `care047` · the case L5 of bug 301 · `.work/g46k/k` (films, sheets, `release.sh`), `.work/g46k/back_*`, `.work/own046`, `.work/own046b` go after the release, `own046b` was never in his game.
⚠️ Owed by `main045l`: nobody else has read KrinikOblivionSlowMotion 1.1.0 and its stand `komp_wheel_slow.py`, they go to the one reader of the batch of 0.4.7.
- [The blocks of the seats game046k and build046k](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046k-and-build046k-moved-out-of-statusmd-by-main045k): what they left open is in the orders of game046l and build046l, the folders to clean are named there.

## Creature generation, deferred beyond Full 0.5.0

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
