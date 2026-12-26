# KUMM — Current Status

## 26 December 2026 · Handover of coordinator 13 to coordinator 14 (Claude)

21:43 Minsk. [OWNER] 26 December 2026 21:42 Minsk · «Закрывай твой чат, поднимай нового координатора Клод с полным авто режимом». It runs as RemoteLLM chat 7b6be160, mode auto confirmed. Coordinator 14 owns the plan, this file, commits, acceptance and the talk with Nikolai. One helper, the game seat 8562dd0a (Codex, still titled «Координатор 12»). audit11 is closed by him, never write to it. No new chat without his word, nothing is published without his word. [The handovers before this one](PROJECT_HISTORY.md#26-december-2026--handovers-of-coordinators-11-to-13).

### Where to continue

[OWNER] 26 December 2026 22:32 Minsk · «Закрывай твой чат, новый не открывай. Сообщи координатору 14». Game seat 8562dd0a closed without a successor. Coordinator 14 received the instruction and results. Do not reopen this seat or create a replacement on its behalf.

**Game seat handover, 26 December 2026 22:31 Minsk.** Coordinator 14 remains in charge. The former coordinator 12 game thread 8562dd0a is closing at the measured 82% limit. No second helper or new chat started. Do not send further work to a closed seat. Recheck the live board, installation receipt and active instructions before continuing. Older queued messages from coordinator 13 predate the installation below.

- [ ] First coordinate the launcher work below with 14. The real slow start used 0.6.0 7BC6D983 and t24. [Evidence, 03fe5da9](testcases/reports/2026-12-26_launcher060_slow_world.md). The deliberate hold was 65.000 s, console at 71.607 s, loader exit 0 at about 76 s. This did not test a newer build keeping its window open. The 0.5.6 control and the one-press exit were not run here. Verify authorization before any intentional crash on the installed game.
- [ ] [Plan 187 B, a1e7e90a](testcases/reports/2026-12-26_komp050_B.md) is partial. Start the next guarded test on combined25 using the new save fixture .work/coord12/bruma_combined25, expect BrumaWorld (37935, -211877, 36765). The earlier t24 Bruma fixture already loaded correctly. Check the center of the street past Nord Winds, moving NPCs at the chapel benches, and ordinary sprint input with and without a staff. The last Nord Winds wall-side approach stopped at a wooden step. See newB12/nord1.webp. The unpublished .work/coord12/sprintB.py is untested and uses input actions. It cannot certify physical keyboard input. Keep the desktop hidden and the save guard, wait at least 30 s after loading, verify both ray settings. Do not take the foreground.
- [ ] Keep the private services and .work evidence. HTTPS 50974 forwards to 50988. The 12 rounds use the existing writers, including 50986 and 50987. Port 50985 serves the private previews. 50989 is a separate inclination choice for 1018. Its approved A was reproduced byte for byte. Check existing answers and listeners before any action. Never start a second writer to a decision file.
- [ ] Closing debt from the shared tracker: 182 entries at 22:30, not all from this thread. Reconcile with the game reports, then run remaining untested paths rather than waiving the whole list. No pending work-area knowledge at closure. Do not overwrite another session's changes or send a release branch.

KNOWLEDGE: The door beside the statue and chair is **Baenlin's House**, exterior 030406. House for Sale is the separate door 030405. The actual interaction prompt and master records agree. The two private album headings and the [line B report](testcases/reports/2026-12-26_komp050_B.md) are corrected. Check both language captions and the older plan 187 label before publication. The owner accepted the porch stills and rejected the first two camera moves. See [filming notes](manuals/cinematography/NOTES.md).

- [ ] 1. 🔴 **Launcher 0.6.0 ready for release, before everything else.** [Epic 84](plans/84_EPIC_launcher060.md), his words of 21:26: he believed it published. Branch feature/launcher-dead-ends 5a620b6 (local, not pushed), folder .work/launcher057, EXE in KrinikOblivionLauncher/bin. It hands the switch `-notimeout` from the pack to the loader of OBSE ([bug 304](bugs/304_komp_ue4ss_fault_at_start.md)), closes the box of a loader that failed, takes crash reports into «Отзыв». Stands passed today: komp060_failed_start 8 of 8, komp-feedback-report 61 of 61, komp060_manifest, komp056_settings.
  - ✅ **His word for the publication:** [OWNER] 26 December 2026 21:53 Minsk · «Добро на решил лаунчера 0.6.0 после ревью» · «Чините ошибки, тестируйте, повторное ревью». So: repair, test, a second independent review, then publish without another question.
  - **The first review is done,** .work/review060/REPORT.md, 21:48: no blocker, three important findings, all three true. What is repaired and what is left: the table in epic 84. Repairs c0f160a, local, EXE 7bc6d983, all stands green. The second review of them was started at 22:08 out of this chat, brief .work/coord14/review_brief2.md, report .work/review060b/REPORT.md.
  - 🔧 **New, his word of 22:14, chosen at 22:29:** the launcher stays open after «Играть» until the window of the game is there, variant A, one line of 300 about Cyrodiil for one start, «Отмена». Epic 84, «Chosen» and «To build now». Mockup and all lines on his phone at HTTPS 50990, server `node .work/coord14/serve.cjs 50990`. **Not built yet, it is the next work.** It goes into 0.6.0 before the publication, needs its own stands and a review.
  - The notes of the release stand as a draft in docs/releases/launcher-0.6.0.md of the branch, uncommitted, with PENDING for the digest. Owed: the film of the start instead of question_*.webp (`testcases/tools/komp060_film.py`, never run), README, Defender, merge of public main, `komp_launcher_publish.py`.
  - ✅ **The real slow start has passed,** 22:05 to 22:09, t24, EXE 7bc6d983, .work/coord12/slow060: the loader held the game for 76 s, menu and world reached, 854 digests whole. All that time the launcher knew the start as held. Asked of the game seat: the control with the published 0.5.6, then the way out by one press in 0.6.0.
  - Then notes in both languages after docs/releases/launcher-0.5.6.md, Defender, the [release checklist](researches/oblivion/KOMP_RELEASE_NOTES.md), publication after the second review.
- [x] 2. **Five pictures installed and seen in the live inventory.** Round 11 silver 839 and 1013. Round 12, [OWNER] 26 December 2026 21:43 Minsk · «Теперь керамика понравилась, принял». Ceramics 1012, 1019 and 1020 all use А. All seven form destinations including the Wedding Gift and Flawless Silver Goblet passed. The gallery confirms 1,038 accepted and installed. [Evidence](testcases/reports/2026-12-26_komp050_B.md). Coordinator 14 handles private build commits. Continue to show pictures through tools/icon_review.mjs after reading the earlier decisions.
- [ ] 3. **[Bug 314](bugs/314_komp_russian_words_on_english_icons.md), found by him:** «МУКА» and «Пиво» on the pictures of the English edition. Decided by him at 21:45: every picture with Russian words is shot again in English with exactly the same light, English text takes the English set, Russian text the Russian one. Before the pack.
- [ ] 4. **The pack 0.5.0.** Both release worktrees under .work/ft_047 use 0.4.7. No public push. At 22:28 the installed Full RU SynthVoiceRu is .work/coord12/combined25 bf1faf29d40e including 384, 2727 and the five accepted pictures. All 861 digests and 64 restored profile files verified, game closed, machine lock free. Backup .work/coord12/beforeCombined25. Neither t24 nor b1866ce84ae0 is current. [Plan 187](../OblivionRemastered/plans/187_epic186_phase1_trial_run.md#open-before-the-gate-by-start-of-the-game) B remains partial. H needs the owner's word for the screen.
- [ ] 5. **The words of 0.5.0** stand in both languages, notes, README and guide, his decisions of 21:04 to 21:10 in plan 186, epic 176 and KOMP_RELEASE_NOTES.md. He reads the notes at HTTPS 50985 /notes050.html, rendered by .work/coord13/page.py. Owed: six pictures from the game seat (.work/coord12/release), the marks `draft:` and `media:` go with the candidate, nobody but coordinator 13 has compared the texts with the evidence. The water in the wells has to be seen or its sentence leaves. The guide 0.5.0 is printed and not committed.
- [x] 6. **Filming guide and hook** in Claude and Codex, 1453b795. [Tests](testcases/TC_filming_manual.md) exercise both registered commands on isolated client events. They do not prove hot reload in a running chat. Shared relay work in tools/open_chat.mjs and .claude/auto-relay/next-chat.mjs is separate. Preserve other sessions' changes.
- [ ] 7. **Waiting for his answer:** [the shadow in first person](interviews/interview_069_komp_first_person_shadow.md).

Technique for starts, ports of the galleries that have to stay alive and folders to keep: the handover of coordinator 11 in the history, points 2, 5 and 6. To delete when the candidate is accepted: .work/coord13/tree, 1.1 GB.

**Debt of this closing:** no judge pass over the texts and tools of this chat beyond their own stands, epic of the launcher aside. 🔴 Learned today: say «made here» and «published» apart in every report, he had taken the one for the other for two days.

KNOWLEDGE: the cause of the hang (bug 304, second table) · a loader left behind locks the launcher (bug 304) · our mods in the common table and the word «мод» (KOMP_RELEASE_NOTES.md) · the red thread of endless growth (epic 176) · one tool for pictures (plans/komp050_icons.md) · the cause of the coarse cup 1015 (plans/komp050_icons.md) · Russian words on English pictures (bug 314).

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
