# KUMM — Current Status

## 26 December 2026 · Coordinator 13 (Claude), Full 0.5.0

2026-12-26 20:46 +03:00 Minsk. [OWNER] 26 December 2026 20:42 Minsk · «Ты новый координатор сборки Обливион. Выполни resume, и бери на себя руководство разработкой.» · «Пусть работают качественно и отчитываются тебе.» Coordinator 13 owns the plan, STATUS.md, commits, acceptance and the talk with Nikolai. Both Codex chats stay as helpers and report to coordinator 13. No new helper, no publication.

- **8562dd0a, former coordinator 12, the game seat.** Holds the machine lock kumm-coordinator12. 1. The two failed starts of t24. 2. The 13 new pictures in the inventory at full size. 3. Owner's debt: the Bruma house for sale before and after (statue 002629, chair 001EE2, table), day and night, and one looping sprint comparison. 4. Then the open cases of phase 1: V6, V8, V9 film, A5, M8, M9.
- **b05612bc, audit11, composition and independent checks, no game.** 1. The combined Full with 384 and 2727 on the base of t24, in .work/audit11/approved_full. 2. The five refused pictures and six comments, with the resolution of cup 1015. 3. A rehearsal of phase 5 on a copy, standalone format 1.
- **The failed starts, read from the logs, cause not proven.** art12a was started at 20:28:13, UE4SS.log ends at 20:29:28 on FNameConstructorVerificationHook, exit −1 at 20:35:49. In art12b UE4SS.log did not change, the launcher showed «Oblivion Remastered уже запущена» and Play was acknowledged after 461 s. Probably two causes: a hang of the start, then a refusal of the launcher. t24 differs from t22 in three ItemArt files.
- **The combined candidate b1866ce84ae0 is composed, not accepted yet,** 2026-12-26 20:49 +03:00, [note](.work/audit11/approved_full/README.md). t24 plus six files of 384 and one plugin of 2727 in each Full variant, two rows of their own (nexus384, cluttered_bruma), Fixed unchanged. Coordinator 13 read the source diff, both digests match, combined.patch applies to .work/ft_047 (`git apply --check` 0), it is not applied. Open before acceptance: 1. test_build.py, run by coordinator 13, because a Codex chat cannot take the machine lock (EPERM, [t13](testcases/reports/2026-12-26_komp050_t13.md)). It only reads the game folder, so it runs in a window without a game, an overlay or a switch of the pack. BASE is .work/ft_fixed_ru/_work/cand5/Krinik_Oblivion_Mod_Pack_0_4_4, the converter as in .work/coord10/compose.py, about 15 minutes. 2. Rows with authors: owners.check misses AltSprint_Animations_P, AltSprint_Resources_P, ClutteredBruma and both KrinikOblivionItemArt, audit11 prepares owners.json and mods.json. The author of 384 is miken1ke by a secondary source, [card](ideas/oblivion/nexus-384.md). 3. The archive intersection test is red on t24 too: three chunks of glass in ClutterGlareFix and 0000_KrinikOblivionTweaks_Glass. The overlap is meant (tools/pack050/glass.py) and ours wins in the game ([t11](testcases/reports/2026-12-26_komp050_t11.md)), so the test has to name these three and check the winner. 4. Records of 2727 against the pack are compared in all four orders, no lost field found (.work/audit11/approved_full/bruma_conflicts.csv, read by coordinator 13 at 20:54). Not proven: the way to the door of the house for sale, benches in the way of people, an old save made in Bruma. The game seat walks there on the candidate, with a save and a load. 5. The guide rows of both mods are drafted (guide_draft.patch), the Russian text is edited by coordinator 13.
- **Uncommitted in the private worktree .work/ft_047, read by coordinator 13 at 2026-12-26 20:47 +03:00:** the 13 new pictures with their routes in item_art.json, and arrows.py, tweaks.py, design/sprint_film.py with its test. All 13 pictures looked at on a sheet (.work/coord13/new13.webp), test_sprint_film 15 of 15. Commit them after the pictures are seen in the inventory of the game, not before.
- **Waiting for Nikolai:** [the shadow in first person](interviews/interview_069_komp_first_person_shadow.md), shown on 26 December.

## 26 December 2026 · Coordinator 12, Full 0.5.0

20:34 Minsk. [Media selection for the release notes](../OblivionRemastered/plans/186_EPIC_komp050_release.md#accepted-when). One looping sprint comparison and visibly different Bruma shots only. T24 installation checks passed. First art12a entry timed out waiting for the remote during UE4SS startup. Check actual process, guard and log state before retrying.

20:29 Minsk. Current installation Full RU SynthVoiceRu t24 28537dfa20c5, all 854 files verified. [Coordinator 12 evidence](testcases/reports/2026-12-26_komp050_coordinator12.md). Separate demos completed at HTTPS 50985, /sprint.html and /bruma.html. Both preview overlays restored. Audit 11 is preparing an independent combined trial on copies. No second helper. The coordinator holds the lock for art12a.

[OWNER] 26 December 2026 20:25 Minsk · «Бег отсмотрел, нравится. Бруму отсмотрел, нравится.» Both separate visual reviews passed. Include 384 and the adapted 2727 in the integration plan. Neither belongs to the already composed t24. Preserve the 18 other changes as their own scope. No authorization to publish. Both temporary previews are out, 64 files restored after each and 854 original hashes matched. [Evidence](testcases/reports/2026-12-26_komp050_coordinator12.md). The release remains in phase 1.

20:11 Minsk. Sprint overlay restored and all 854 digests matched. Eight real comparisons shown at HTTPS 50985 /sprint.html. Temporary bruma12 active for show12c. Exit through .work/coord12/session12.py close show12c, then overlay.py restore bruma12. Still no publication.

20:02 Minsk. [OWNER] 19:59 «А сравнение спринтов сделаешь?» Show synchronized side-by-side footage on the phone. [Run notes](testcases/reports/2026-12-26_komp050_coordinator12.md). Access active for coordinator12 and audit11. Private worktree only, t24 prepared. The control show12a ended with exit 0, verified 64 and 854 checked digests. Machine lock kumm-coordinator12. Temporary sprint12 overlay is active on t22 for show12b. Restore with .work/coord12/overlay.py restore sprint12 only after guarded exit and save receipt. Do not combine with Bruma. Port 50985 is a separate private, read-only preview. Never start a second listener. No approval of either mod.

19:30 Minsk. [OWNER] «Выбрал». RemoteLLM confirmed pending fullAccess=true for coordinator12 (8562dd0a) between turns. Verify active permissions before the next game operation. Audit11 remains the sole helper, checking the 13 approvals and materials on copies. No new chat. Project mode denied the Silero queue, t23/catalog.json and inputs23/item_art.json. No game start, install, service change or publication. The 19:20 handover below remains current.

Read-only collection snapshot .work/coord12/votes.json, 1038 answers, 1033 yes, 5 no, six comments. Re-fetch before applying. Card 523 chose Д, 1015 chose А (revision 18). The split8 reuse table still directs T_KI1947f967d1594d49_ to 523. Resolve the distinct destination before filtering existing paths. Check the original file and 0104C1. Bruma unit suite passed 4/4 on t18. No footage yet. Start with a short input and sprint flag probe, then independent Bruma controls and matching reshoots. Keep the hidden desktop and save guard.

## 26 December 2026 · Eleventh coordinator, Full 0.5.0

[OWNER] 26 December 2026 16:47 Minsk · «Resume, ты новый координатор, работай ты и поднимай себе помощника кодекс. Делаем сборку 0.5.0, ведем к релизу». This supersedes the solo instruction at 15:47. Coordinator 11 owns the installed game, phone reviews, artwork and integration. One new Codex helper (audit11) checks the previous batch independently and reconciles the remaining phase 1 evidence. No publication.

### Where to continue

[OWNER] 26 December 2026 19:21 Minsk · «Пора этот чат закрывать и новый открывать». Coordinator 11 hands over to one new coordinator. Keep the existing audit11 (b05612bc) as the sole helper. Use the root status and the new coordinator briefing. No new helper and no publication. The 19:20 state below supersedes all previous trial notes.

**19:20 Minsk.** [Current handover with commands](testcases/reports/2026-12-26_komp050_collection.md). Game closed normally, 64 files restored, 854 installed digests matched, lock free. Installed Full RU SynthVoiceRu is still t22 935e9cd235f6. Private worktree .work/ft_047 on 0.4.7 at cb39799 has 415 changed routes. Keep its github unchanged. Never mix with the unrelated 0.5.0 branch. Main KUMM tools 212ca6cf and 70c12a19. Preserve other sessions' uncommitted changes. Earlier handovers moved to [history](PROJECT_HISTORY.md#26-december-2026--superseded-inventory-handovers).

1. [OWNER] 26 December 19:03 Minsk «А чего не показываешь?» Show the actual comparison of Alternative Sprint 384 and Cluttered Bruma 2727. They are separate previews only. No permission to include or publish either. The current guide lists 169 entries across variants. Of 35 positive decisions, 18 changes in testing, two previews and 15 future proposals. See .work/audit11/plans/README.md. Never add 18 to 169.
2. Start with .work/travel9/trials.md, .work/team047/QUEUE.md, .work/coord11/show_sprint.py and the eight rejected readings in .work/sliders8/runs/show11a/before.txt. Zero sprint frames in every clip despite positive speed. The side view stayed behind. Do not retry the same driver. Check the game input and running flag first. Check if audit11 supplied sprint notes. The attempt to contact audit11 at the closure boundary was blocked. The game used the installed launcher 0.5.4. For guarded starts through Python set PSModulePath to the Windows PowerShell 5.1 Modules directory and OBLIVION_GAME_DIR to the actual installed folder. Obtain the machine lock, use a fresh name, keep 30 s holds, verify rays, restore every save and profile file and release the lock. A long normal exit once took 113 s. Do not kill on the outer timeout alone.
3. No Bruma footage yet. The initial creation of show_bruma.py was blocked at the handover boundary. Read B1–B9 in QUEUE.md and use the existing bruma.py adapter in a disposable copy. Test the same cameras at noon and night in both variants. Keep the two changes separate, and take no foreground performance run until Nikolai authorizes the screen.
4. [OWNER] 19:19 Minsk «Видишь комментарии мои?» All 1,038 reviews are recorded, 1,033 yes, 5 no, six comments checked. [Actions by item](plans/komp050_icons.md#complete-working-collection). Use accepted soft-light controls for the vase, silver glass, ceramic cup and both pitchers. Investigate resolution on the accepted second pewter cup. Leave 523 intact, use the separate 1015 target from .work/audit11/round7.md. Check 0104C1 and the Varla material. Do not turn a comment into an unrecorded vote.
5. Keep the complete collection on private HTTPS 50974 routed to 50984, and all its old sources alive. Keep .work/coord11, .work/audit11, .work/redo050, .work/ki050 and .work/sliders8/runs. The current gallery reads /collection/decisions. Use the five original writers including loopback 50976, not two copies of them. All 2,374 bundles and 1,038 tiles decoded. Sixteen new assets and 86 earlier references verified in t22. T23 cee91c6edfc2 is staged only under .work/trial047/t23 with .work/coord11/inputs23. It adds the two newly approved soft-lit objects. It predates the 11 accepted answers from round 7. Total awaiting installation at last check 13. Reconcile all current votes and application paths, cook and verify before installing. Only after an actual install update .work/coord11/installed_icons.json by SHA and letter. No t20 or t21 pilots for release.
6. Continue the [review findings](testcases/reports/2026-12-26_komp050_distinct_art.md) with .work/audit11/phase1.md, pending.md, armor.md and apparel.md when available. Resolve ICON and ICO2 independently even if the old paths are identical. Avoid automatic assignment by gender folder alone. Audit11 is the only helper. Check live status before dispatch, ignore old duplicated replies. Never restart Travel 9. On closing, 131 test debt entries across sessions were visible. Keep them pending, no blanket waiver. Verify the actual sprint and gallery paths before clearing any. No outstanding work-area notice.

KNOWLEDGE: [Combined service and current receipt limits](testcases/reports/2026-12-26_komp050_collection.md), [prior trial, capture and actual record routes](testcases/reports/2026-12-26_komp050_distinct_art.md), EXP-0884 and EXP-0885. No release, no public branch push, no deletion.

- [ ] **First check the owner's [shadow decision](interviews/interview_069_komp_first_person_shadow.md)** with `node .kaif/tools/contour/review.mjs --queue --list`. The unanswered local page expired. The owner was asked in chat and can answer there. The proposed A hides floating equipment shadows in first person, B keeps both, C investigates a complete body shadow. No change to appearance was authorized. The next control is the ordinary greeting in the stable. Read `.work/travel9/shadow_sources.md` and use the fresh-ID command there after checking `node D:/work/ai_sandbox/_tools/machine-lock.mjs status`. Revalidate the case on installed Full RU t22, preserve all saves, hold still for 30 s, verify the film, flags, actual POV and release the lock when the game closes.
- [ ] **Finish [epic 186](../OblivionRemastered/plans/186_EPIC_komp050_release.md) phase 1**, [plan 187](../OblivionRemastered/plans/187_epic186_phase1_trial_run.md). The revised `.work/team047/QUEUE.md` draws on `.work/travel9/phase1.md`, the [t12 report](testcases/reports/2026-12-26_komp050_t12.md) and [dock1](testcases/reports/2026-12-26_komp050_shadows.md). The successful dock placement supersedes the failed combined run. The updated west wrapper passed replay and still needs a live run. The apparent third widget in M7 did not display a third line. Recheck with the repair window absent. A capture failure now stays in the queue summary, independent of gameplay status.
- [ ] Full English runs are in `.work/travel9/english.md`. Check the guide's discount and actual destination, both language variants, the manual controls, signs, bridge lamps and remaining visual cases. Do not seize the foreground without the owner's word. The old 200 arrow cap did not hold. The glass comparison `.work/glass188/glass_before_after.webp` still awaits his eye. The [launcher 0.6.0 plan](plans/84_EPIC_launcher060.md) is a separate release. The published launcher 0.5.6 used for switching sits under `.work/launcher056/KrinikOblivionLauncher/bin`.
- [ ] Phase 2 drafts are `.work/travel9/phase2.md`, `phase2.diff`, `phase2_commands.md`, `trials.md`, `achievements.md` and `roadmap.md`. Check each against the release worktree before adopting. No Steam unlock was observed. The slow wheel is covered on t11. Keep sprint 384 and Bruma 2727 separate until the owner sees them. Plan 186 uses the standalone format 1 workflow. Do not publish, delete previous releases, or push the public release branch without the owner's word.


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
