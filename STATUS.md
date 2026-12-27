# KUMM — Current Status

## 27 December 2026 · Handover of coordinator 16

Coordinator 16 (Claude) closes at the word of Nikolai, [OWNER] 27 December 2026 01:34 Minsk · «Закрывай твой чат, и открой новый - финальный на сегодняшную ночь. В нем путь ты координатор сделаешь то, что успеешь до переполнения контекста по сборке 0.5.0, а выпустим её уже завтра. Ну и перфоманс фикс хорошенько погонять, отчет автору написать, и понять, как его поставлять в сборке нашей, не конфликтует ли, ничего ли не ломает. И может он креш фиксит, который мы ему подсветили.»

**Coordinator 17 is a Claude chat, the last of this night,** task .work/coord16/prompt17.txt. It owns the plan, this file, commits, voice, publications and the talk with him. **No release this night.** **It opens no chat behind itself,** [OWNER] 27 December 2026 01:38 Minsk · «Новых не поднимай после твоей работы, продолжим завтра. Работай автономно». The next coordinator is opened by Nikolai. 01:39 · «Включай в этом чате режим строгих ревью. И работай автономно. Все тебе разрешаю самостоятельно делать». Reviews are strict in this chat, and the release stays with tomorrow.

**Seat of the game and the shooting:** closed at 01:51 at his word, coordinator 17 works alone since then. Its handover with every command of the visible stand: .work/handovers/5261c7a0-b7b0-491a-877a-62cbdd28797e/STATUS.md. Coordinator 17 holds the lock under the same name, kumm-pack15, so the stands .work/pack15 and .work/shoot16 work. 🖥️ The screen is ours until he says otherwise, [OWNER] 27 December 2026 01:00 Minsk · «Играй, комп твой».

### Where to continue

- [ ] 1. **OblivionPerfFix 2.1.0,** released on 26 December 23:40, taken into both editions by rule 46h, private 0133561, `tools/pack050/perffix.py`.
  - ✅ **In the game since 01:33:** candidate p16, .work/trial047/p16, catalogue 25817fa7c890, Full RU SynthVoiceRu, 861 files verified. Main menu, no box, no new dump, no fix without its place. The front goes from «Играть» to the game by itself, 1.1 s behind its window, the launcher closes 0.8 s later, film .work/sliders8/runs/r1/play.mp4, private, his desktop is on it.
  - ✅ **The crash we showed him is repaired in it,** issue 128, our pull request 129 merged, by his notes. ✅ **Proven by us at 01:54:** the main thread held for 4.03 s, the world came, no dump, [report](testcases/reports/2026-12-27_komp_perf210.md). Of issue 125, the load that never ends, his own part is repaired, the message «Out of video memory» of the driver is not, he keeps it open.
  - [ ] a. **Does it stand beside our mods?** Line I of [plan 187](../OblivionRemastered/plans/187_epic186_phase1_trial_run.md) and parts B and C of [TC_komp_perf210](testcases/TC_komp_perf210.md). The leaves of the trees in water are repaired twice, by our WaterRays.lua and by his RayTracedLeavesFix, one of them leaves.
  - [ ] b. **How the pack ships it, to be decided from a:** his two files as released, that is how p16 has them. If one of his keys breaks a menu or a mod of ours, the key goes to 0 by `OblivionPerfFixCustom.ini`, his own new file for settings beside the INI. The players' changed INI is saved by the launcher at the update, tell them of the new file in the guide if we use it.
  - [ ] c. **Flights and experiments,** his words of 01:17 and 01:24, parts A and E. `testcases/tools/komp_perffix_bench.py`, a fresh kit needs its `patch`, EXP-0894. ✅ Full: stock 57.0, 2.1.0 70.9 FPS, hitches 104 to 6. ✅ Full with his water by rays: 53.7 without what 2.1.0 has added, 57.8 with it. Fixed Vanilla flies since 03:00, `.work/coord17/fixed.sh`.
  - [ ] d. **The extended report to LTSharpe,** part D, one issue with both kit reports, pictures and logs by links into our public repository. Sending it is ordered by him, no private path, account name or his desktop in it. He gets the link.
- [ ] 2. **[Bug 314](bugs/314_komp_russian_words_on_english_icons.md), three English pictures,** beer, flour, newspaper. ✅ Done and looked at, only the word differs, private 704d1de. The row `english_words` of the composer is still uncommitted in build.py and owners.json, test_english_words.py has not run on them. The English gallery on GitHub and the pictures of ale, mead and the coin for him hang on it.
- [ ] 3. **What is left before the last composition,** plan 187: D (arrows behind a load, M7, M9), E (wells, bridge lamps, signs), G (voices, on the visible desktop), V11, H (frames with the game in front, on p16), six films and stills for the notes, ten views for README and guide. The English rest of F, guild R8 and R9, coach, eight signs, is walked on the last composition, first thing there.
- [ ] 4. **The last composition:** pictures in, guide printed anew with the views (`KUIPS_ROOT=D:/work/ai_sandbox/KUIPS node docs/guide/render.cjs`, komp_guide_check.py), then `. ../pack15/env.sh; python ../pack15/compose.py build <name>` in .work/ft_047, 14 to 22 minutes, and `compose.py test`, which p16 has NOT had. Nobody switches the installed pack meanwhile. komp_perffix_latest.py on the day of the release.
- [ ] 5. **Phase 5 of [epic 186](../OblivionRemastered/plans/186_EPIC_komp050_release.md):** ✅ rehearsed, 155 files, 14.5 GB, eight published launchers take the whole release, 89 of 89, [report](testcases/reports/2026-12-27_komp050_whole_release.md). [ ] the installation itself, `komp_updates_real.py` with a whole release, KOMP_UPDATE_LIMIT and KOMP_LAUNCHER_TREE=.work/launcher057, never run, the game has to be closed, from 0.4.6, 0.4.5, 0.4.4, 0.4.1 and clean. [ ] the marks `draft:` and `media:` in the notes, 12 gaps by komp_notes_media.py. [ ] the draft on GitHub. Publication by his word alone.
- [ ] 6. **To show him on one page:** the ten views out of .work/ft_047/art/screenshots/0.5.0, three so far, his favourite is the hero at the stairs in Bruma, and the pictures of ale, mead (both show the beer) and the coin. The page is opened by us at his word, a direct HTTPS link for his phone.
- [ ] 7. **Told to him, he has not objected:** the guide lost its list «Известные проблемы», 358 English lines of the voices and the panel of Resource HUD. His own sentence about freezes and crashes in the head of the README stays.
- [ ] 8. **Waiting for his answer:** [the shadow in first person](interviews/interview_069_komp_first_person_shadow.md), no hurry.

**Both halves of the pack,** .work/ft_047, branch 0.4.7: private 0133561, pushed at this closing. Public 9f7a92b in .work/ft_047/github, main with launcher 0.6.0 is merged into it, NOT pushed on purpose, it holds the notes of 0.5.0. Texts of the notes, README and guide tell what the player gets, [OWNER] rule of 27 December 00:21 in the [checklist](researches/oblivion/KOMP_RELEASE_NOTES.md).

**The drive D:** 39 GB free became 105, EXP-0892, house rule 54. 🔴 **To delete right behind the release of 0.5.0,** [OWNER] 27 December 2026 00:54 Minsk · «После релиза удалишь, хорошо»: the packs 0.4.1, 0.4.4, 0.4.5 and 0.4.6 kept for the update tests, komp041/_work, komp045, komp046, komp047, ft_fixed_ru with cand5, the base of the composer. Of mine to delete when done: .work/release050 (hard links), .work/trial047/p15a when p16 is accepted, .work/coord16 except prompt17.txt, prompt_game.txt and kept. Films and comparisons stay. A deletion he has ordered is carried out, [OWNER] 27 December 2026 00:53 Minsk · «Не надо обходить! Надо блять делать по моему прямому приказу УДАЛИТЬ»: a refusal of the auto mode is told to him in the same minute with the exact list.

**To keep alive:** the private pages HTTPS 50974 (to 50988), 50975, 50985, 50986, 50987, 50989, 50990 and their servers, never a second writer to a file of decisions. The working tree carries about 950 changes of other sessions, never `git add -A`: HOUSE_RULES.md and its reference are staged as HEAD plus one's own lines, the way of .work/coord16/know1.py.

**The debt of coordinator 16 is read,** 27 December 01:57, one independent reviewer for his work and the new stands of the night: eight findings, all in the stands, none in the pack, the launcher or the merge. Repaired in 8ef8653c. Open of them: a clean Full in Russian has never been installed by the rehearsal, epic 186 asks for it. Not run: komp_updates_real.py on a whole release, bench.ps1, test_build.py on p16. From coordinator 15: 7cfcbba, the repairs of the launcher behind its last review.

KNOWLEDGE: a pack in pieces and a whole one are asked by two stands, HOUSE_RULES_REFERENCE.md · the leaves of trees are repaired by two mods, plan 187 I5 · raw shots leave with the accepted picture, house rule 54 and EXP-0892 · komp_notes_media.py reads a draft. The block of the coordinators 15 and 16 as it stood is [in the history](PROJECT_HISTORY.md#27-december-2026--the-blocks-of-the-coordinators-15-and-16).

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
