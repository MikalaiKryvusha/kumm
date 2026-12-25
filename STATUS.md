# KUMM — Current Status

## 25 December 2026, 14:16 · KOMP, the coordinator «Координатор Krinik Oblivion 0.4.7» since 14:04

[OWNER] 25 December 2026 13:57 Minsk «и через 5 минут свой чат закрывай, начинай новый чат нового координатора». [What the night left](PROJECT_HISTORY.md#25-december-2026--closed-points-of-the-coordinators-chat).


**Keep the installed game on personal Full RU 0.4.6 with ray-traced water.** Recipe `392dc2dc78ee`, source `.work/own046c`. Both the saved preference and the real renderer were on. All 828 files matched again after the last run. No pending swap, game or machine lock. Windows volume was set to 10% on request. The speech recognition job was stopped by request. The [published 0.4.6](testcases/reports/2026-12-24_komp046_release.md) has different water. The [published launcher](testcases/reports/2026-12-24_launcher056_release.md) is 0.5.6. Use the existing desktop Play path and save guard, hidden desktop and rule 47.

### Where to continue

- [ ] 1. ✅ **The marks of the alchemy menu are two flowers around the name,** [OWNER] 25 December 2026 14:16 Minsk · «2. Цветки», way 2 of `.work/team047/alchemy_marks.html`. The seat «пишем сами» writes the code, mod 2954. ❓ Asked again at 14:17, open: whether a master who brews from one herb sees them on every effect a single herb gives, our advice is yes · how many arrows may lie in the world, 15 today, our advice is 50, `SETTINGS` of `arrows.py`, mod 3787.
- [ ] 2. **Alchemy works in the game** at 50, 100, 200 and 400, [report](testcases/reports/2026-12-25_komp_brew_module.md). C3 is explained and repaired in the source, not committed yet: the script of the uncapped skills sets the own skill back before it raises the part beyond, and the game counts the need of a level in between, [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md). The module puts the hero in order itself around a brew. The stand `komp_alchemy_dll.py` was red on the old build and holds on the new one, `.work/alchemy047/dll2`, 99dee2d25f30. The rest of the cases runs in the game since 14:11: `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_brew_rest.py old|low|high|back <lock name> .work/alchemy047/dll2`, results in `.work/brew_module/rest`, `old` has passed. Then the commit in `.work/ft_alchemy`, both halves.
- [ ] 3. **Merge into `.work/ft_047`:** rules, own and roads are merged in the private half, d8bb6b0, not pushed. Still to come: alchemy, the tail (495bfd3 arrows, then the wells), `tower_key` of roads, and the public halves. Then the rows for FEATURES out of `.work/team047/HANDOVER_*.md` and the letters of the seats, build.py and test_build.py are the coordinator's. The base of the composition is `.work/ft_fixed_ru/_work/cand5/Krinik_Oblivion_Mod_Pack_0_4_4`, no other folder is taken. After the arrows `tweaks.py stamp`. The words of 0.4.7, README, guide, mods.json and owners.json, are written by «пишем сами» on their branch.
- [ ] 4. **One trial pack, one common run** of `.work/team047/QUEUE.md` on the hidden desktop, with it the camera, the slow wheel W1 to W8, the four sliders, the icons and the measurements of things.
- [ ] 5. 🔧 **[Bug 308](bugs/308_komp_spire_key_nobody_gives.md), nobody gives the key of Frostcrag Spire** in every published Full. Read by «дороги» and by the coordinator in the records, not seen in the game. Row `tower_key` is being written by «дороги». Its class, what else our private plugins gave to others before they left the pack, waits for a fresh chat in the place of the tail: catalogue of the private 0.4.0 in `OblivionRemastered/releases/0.4.0-rc1`, reader `tools/pack050/plugin_file.py`. An issue on GitHub after the game has shown the closed door.

- [ ] **Two chats since 25 December 13:09.** The coordinator «Фичи сборки и координация агентов» talks over the next features with Nikolai and keeps this file. The second chat has the report of a player, [bug 307](bugs/307_komp_perffix_names_before_the_game.md), [issue 7](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/7). A thread of OblivionPerfFix 2.0.2 makes engine names for `CloudEmptyLayerFix` about 1.9 s after its set-up and does not wait for the main thread of the game. 9 of 12 starts of the player left a dump. The installed 0.4.6 holds the same file, 0.4.7 inherits it. Read in our dump and in the logs, not reproduced on purpose, `CloudEmptyLayerFix=0` as a cure is a guess. The repair keeps the clouds: the tick waits for the name table of the game, it holds in the self-test of the author. Two starts in the game passed at 13:37, one with the main thread 4 s late, no crash was provoked, [report](testcases/reports/2026-12-25_komp_late_start307.md). [Pull request 129](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/pull/129) lies with the author. Keep `.work/perffix_src`, it holds the built DLL. ✅ [OWNER] 25 December 2026 13:53 Minsk · «нашу сборку мода пока что берем»: 0.4.7 holds our build in both editions until a release of the author has the repair, row `perffix` of the composer.
- [ ] 🎯 **The scope of 0.4.7 is decided,** [OWNER] 25 December 2026 13:13 Minsk · «делаем это всё. Это будет скоупом выпуска  0.4.7 + фикс по обращению юзера». Camera, own slow wheel, four sliders, 197 icons, Alchemy, the three measurements for the quality of things, the repair of bug 307. [Plan 182](../OblivionRemastered/plans/182_komp047.md). Alchemy has all its answers since 13:20, [interview 062](interviews/interview_062_komp_alchemy.md), the module is written and holds beside the code of the game, [plan 185](../OblivionRemastered/plans/185_epic176_alchemy.md), the game is next.
- [ ] 👥 **Helpers are chats of their own in RemoteLLM,** [OWNER] 25 December 2026 13:56 Minsk · «нужно отдельными чатами поднимать внутри RemouteLLM» · «запиши правило», rule 5 of HOUSE_RULES.md, `node tools/open_chat.mjs`. The order of 13:31 stands: · «Поднимай трех помощников, наризай им работы по этим модам. в 0.4.7 постараемся взять как можно больше того, что легко и быстро делается» · «регулярно списывайтесь ты и помощники». Open since 14:04: «Моды дорог Krinik Oblivion 0.4.7» (1496 with 259, then 2727), «Пишем сами Krinik Oblivion 0.4.7» (384, then the words of 0.4.7), the chat of bug 307, «Архив KOMP-feedback…», as the tail (wells 5505, then it closes, its window is full). 5672 has gone to 0.4.9, the cause is not in the files. BOARD.md, BRIEF.md and QUEUE.md in the same folder hold seats, order of work and the cases for the one common run.
- [ ] **Camera controls first.** [Plan 87](plans/87_camera_wheel.md) and [parent plan 182](../OblivionRemastered/plans/182_komp047.md). Books and riding are regression situations for the camera, not separate gameplay features. The question at 01:13 was «Книги? Верховая езда???». Check first how the game handles a book, then prove that using the wheel there does not change the stored camera distance. On horseback a near distance on foot must not produce dead steps or enter first person. Keep current tuning provisional. Real middle click with Enemy Threat, gamepad, sprint, aiming, swimming, death, in-process reload and foreground frame time are open. Do not seize the user's monitor.
- [ ] Both camera worktrees are in `.work/ft_camera_wheel` and its `github`, branch `feature/camera-wheel-047`, private c1f13fb, public c46dbc3. The feature is ahead of the internal pack snapshot. Run `python -B -X utf8 testcases/tools/komp_queue047.py check`. The [wheel checks](testcases/reports/2026-12-25_camera_wheel.md) intentionally report PARTIAL for K5/K9. [K14–K16](testcases/reports/2026-12-25_camera_continuity.md) passed twice across four game processes. Reproduce with `python -B -X utf8 testcases/tools/komp-camera/continuity.py go persist3` using a fresh prefix, the script takes the lock. Check for any existing player preset before running. From pwsh ensure the child Windows PowerShell module path contains its own system modules, as in the [owner run](testcases/reports/2026-12-24_komp_owner_rays.md).
- [ ] **0.4.7 remains in development.** `.work/ft_047` private a227bbd, public f0dacd7 plus a local test-only metadata commit 3d98aa6. Keep the latter local. The c1 folder is an internal test package for the launcher, never a release candidate. Open work includes the four graphics controls, clothing and jewellery icons, quick wheel slow motion W1–W8, gameplay evidence and item research. Use [the queue](testcases/tools/komp_queue047.md) one feature at a time. Alchemy still awaits the owner's decisions. No release or publication order.
- [ ] **Launcher 0.6.0**, `.work/launcher057`, branch `feature/launcher-dead-ends`, 13be06e. [Epic 84](plans/84_EPIC_launcher060.md), [plan 86](plans/86_epic84_integration.md), [first phase](testcases/reports/2026-12-24_launcher060_manifest.md), [integration](testcases/reports/2026-12-25_launcher060_integration.md). The pack owns launch flags and config policy. [Bug 305](bugs/305_komp_orphan_receipt.md) fixed on the development branch. [Bug 304](bugs/304_komp_ue4ss_fault_at_start.md) still needs evidence of the real menu after a slow start. The Windows timer used the OBSE parser, not the live loader. [Bug 306](bugs/306_komp_camera_notch_cost.md) stays open for end-to-end measurements.
- [ ] **Inherited test debt.** `node .kaif/hooks/test-after-code.mjs --status` still reports 100 items from earlier work, starting with face_variant.ps1, komp-capture.cjs and ui-manual.mjs. Group by owner and run the matching real workflows before claiming those checks. Do not waive the list. Current changes have separate evidence in the reports above.

KNOWLEDGE: A saved setting has to be read again after restart. A camera arm target and physical view distance differ near a wall. See [engine map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), [launcher path](PROJECT_ARCHITECTURE_INTERNAL_MAP.md) and EXP-0858. The three integrated batches and the later camera continuity batch had independent reviews. The strict-review mode was requested for this chat.

KNOWLEDGE: how the game reads Alchemy, the slots of the record of the hero and the lines of the potion on the page stand in the game map and in research 201. Two lessons, EXP-0860 and EXP-0861. Helpers as chats: rule 5.

⚠️ Owed by the coordinator of 25 December, 10:09 to 14:05: the judge pass and one independent reader over KrinikOblivionHeroLeveling 0.1.0, its stands, mod_choice.mjs and komp_mod_issues.mjs, together with the batch of the helpers. HOUSE_RULES.md holds two new sentences, rules 5 and 46h, and the paragraph about the issues, uncommitted beside the older rework of that file.

### Other open work

- [ ] 4a. Film 3 and the original voice archives remain. Two redundant voice extracts were deleted after archive verification.
- [ ] 5a. 🧱 **How a thing keeps its properties is decided by the team** and told to him at 22:33, [the decision](reports/komp_item_storage_2026_12_24_ru.md): fields in the thing itself, the record of its quality in memory alone. Final after three measurements in the game, no module before them.
- [ ] 5b. 📋 **What he has asked for and has not got,** [the list](reports/komp_wishes_2026_12_24_ru.md) of `care047`, he has the link. The mods in it have their versions since 25 December, point 4.
- [ ] 5c. ❓ Without an answer: one ring drawing for 225 rings, `icons047`, the records could be split.
- [ ] 6. ⚖️ **[Epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3:** [verdicts](ideas/oblivion/VERDICTS.md), 57 keep, 13 repair, 2 take out, 84 open, `komp_verdicts.py` checks it. tour_1002 has no still, the game fell before the first one.
- [ ] 7. 🎬 **The page of 0.4.5:** the Russian map with the cursor, blocks docs056 and game045d. Four promises wait for a run: `sounds`, `unvoiced`, `guard`, `noise`.
- [ ] 10. **Open points of two closed seats,** [in the history](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046i-and-game045d-moved-out-of-statusmd-by-main045j): pictures and films for the page of 0.4.5, five settings of Better Enchanting, folders to clean, `.work/sliders8` and `.work/icons293` among them.
- [ ] 9. Keep launcher056 for komp_candidate.py, cand5 and komp041/_work/full05 for baselines, OblivionRemastered/_work and .work/m166/fonts for current work. Review pending run folders when the corresponding reports close. Keep original media and archive sources.

🔴 **His game always holds the newest build with every work in it,** rule 47 of HOUSE_RULES_REFERENCE.md, and on his screen only a build with his water by rays. `turn.py back` to an older pack is never the end of a run.

❓ **For Nikolai, no hurry:** the repair of the dungeons, [bug 290](bugs/290_DONE_komp_threat_level_of_dungeons.md), is in 0.4.6, he may take it out · may TesSyncMapInjector leave, [card](ideas/oblivion/nexus-1272.md), may AAA_EOBHookPad, may DisplayDateTimeLocation, [bug 181](bugs/181_komp_clock_widget.md), the advice is yes three times · Enemy Threat has an enabled target lock on the middle button, the physical interaction with camera switching is unverified · «Исправленная ваниль» gets one thing in 0.4.6, the button «Отзыв» off the second thread · the ear: 5720, 5728, 5689, 4957, 5874 · horses in the generator, the advice is to leave them out · the weather in the launcher, [idea 38](ideas/oblivion/38_launcher_snow.md) · whether the skills go into 0.5.0 · Russian names for spells and potions, [bug 173](bugs/173_komp_altar_name.md). · in the menu «Графика» the long names of rows are cut two letters earlier than on the page of the game, does it disturb him.

**After it, agreed with him, no code begun:** 🎨 [the quality of things](ideas/oblivion/37_item_level_and_quality.md), it needs an epic plan · 🧠 [skills without an end](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), one skill in a version from 0.4.7 on. 🔴 Every mechanic of a skill is talked over with him before any code, his word of 24 December 17:48.

⚗️ **Alchemy, the first skill, is decided** in all its numbers since 25 December 2026 13:20, [plan 185](../OblivionRemastered/plans/185_epic176_alchemy.md), first chapter. How the game counts a potion and what stops Alchemy at 100 in Full: [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md). The price of a level is proven in the game, case A1 of [the cases](testcases/TC_komp_alchemy.md). To be read before the code: who reads the skill for the known effects and for the brew of one herb.

⚠️ Owed: the judge pass over the works of 24 December outside of 0.4.6, the seats `main045f` to `main045i`. The works of `main045j` after 20:03, the repair of bug 301 and the joins of `feature/water-rays`, have been read by nobody else.

⚠️ Owed by `main045k`: the judge pass over its own work after 21:50, the cause and build 32 of bug 301 and the merge into `feature/water-rays`, asked of `care047` · the case L5 of bug 301 · `.work/g46k/k` (films, sheets, `release.sh`), `.work/g46k/back_*`, `.work/own046`, `.work/own046b` go after the release, `own046b` was never in his game.
⚠️ Owed by `main045l`: nobody else has read KrinikOblivionSlowMotion 1.1.0 and its stand `komp_wheel_slow.py`, they go to the one reader of the batch of 0.4.7.
- [The blocks of the seats game046k and build046k](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046k-and-build046k-moved-out-of-statusmd-by-main045k): what they left open is in the orders of game046l and build046l, the folders to clean are named there.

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
