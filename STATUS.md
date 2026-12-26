# KUMM — Current Status

## 26 December 2026 · Ninth coordinator, Full 0.5.0

[Owner order, 26 December 2026 13:53 Minsk](PROJECT_HISTORY.md#26-december-2026--ninth-coordinator-handover). The next coordinator continues 0.5.0 with the existing helper. Use the current status below and `.work/travel9/progress.md`. At 13:54 the helper had reached 16, after static checks for 15. The RemoteLLM developer has the two event numbers and the timing of the uninterrupted helper task.

- **t12 installed and verified**, Full RU ce11a27500d2, 850 files. Private b768e7b. The Spire and castle round trips passed. Refusal at 49 gold and a new trip at 50 passed. The first castle setup left the ground unloaded. The actual trip from Chorrol loaded the gate, road, horse and coachman. M7 passed with one bottle. [Report](testcases/reports/2026-12-26_komp050_t12.md).
- [Interview 068, Q1](interviews/interview_068_komp_old_map.md). [OWNER] 26 December 2026 12:42 Minsk · «А». Keep first-visit travel for everyone and warn existing players in both languages. Recorded in plan 187 and the 0.5.0 release draft.
- [Icon review](plans/komp050_icons.md) resumed on the owner's tailnet. Pages 5 and 6 have separate decision files. The helper finished the item 14 proposal in `.work/travel9/put7.py` and `.work/travel9/test_put7.py`, tested only with temporary files. At 13:50 Minsk the helper was on point 15. Check `.work/travel9/progress.md` before assigning or integrating. The earlier correction for item 489 is already in 4fbf57e.
- The [private review pages](testcases/reports/2026-12-26_komp050_remote_icons.md) now load one nearby item at a time. Page 6 complete. Choice А for the Mysterium Xarxes is in fc961c3 after t12. Reconcile further answers with `put7.py look` before the next build. Public draft d2bf39e is local only.
- [First-person equipment shadows](bugs/312_komp_first_person_bow_shadow.md) reproduced after coach travel. [Interview 069](interviews/interview_069_komp_first_person_shadow.md) awaits the desired appearance. The guide accepted a paid trip after both recommendations, the groom offered no journey and [the boat refused the locked route](testcases/reports/2026-12-26_komp050_shadows.md). Check the English cases separately. The camera, slider and roadmap proposals in `.work/travel9` are drafts.
- Private 5930961 includes 23 further approved armor shots after the book. Private 10f4a7e updates six helmets and gems, two were revisions. Through 4fbf57e the 13:32:41 Minsk snapshot has 490 changed pictures plus 21 rings and 203 undecided. The review remains live. Installed t12 contains the original 457 changes. See [the reconciliation note](plans/komp050_icons.md) before applying more.
- [Shadow control](testcases/reports/2026-12-26_komp050_shadows.md). Eight meshes start casting before the coach receives payment. Cancelling leaves them casting. First person after a POV cycle clears them. Next isolate greeting and ordinary NPC exit before choosing a repair. Helper evidence and candidate probes are under `.work/travel9/shadow_sources.md`.

[Owner assignment and communication rule](PROJECT_HISTORY.md#26-december-2026--team-communication-in-remotellm). RemoteLLM chat `KOMP 0.5.0 | Travel | 9` covered the castle, guild, groom and boat offline. The coordinator handles [the crash when leaving Frostcrag Spire](bugs/311_komp_spire_coach_crash.md), integration and all live runs. [Correction to the earlier stop report](PROJECT_HISTORY.md#26-december-2026--delayed-remotellm-notifications).

### Where to continue

The measured context reached 82% on 26 December 2026 at 13:47 Minsk. The ninth coordinator is handing over. Start with this section. The [eighth coordinator's history](PROJECT_HISTORY.md#26-december-2026--historical-handover-of-the-eighth-coordinator-t11) contains the former questions and the remaining review debt. The earlier prompt for coordinator 9 is obsolete. Use `.work/team047/prompt_coordinator11.md` for the next chat.

- [ ] **First check the owner's [shadow decision](interviews/interview_069_komp_first_person_shadow.md)** with `node .kaif/tools/contour/review.mjs --queue --list`. The unanswered local page expired. The owner was asked in chat and can answer there. The proposed A hides floating equipment shadows in first person, B keeps both, C investigates a complete body shadow. No change to appearance was authorized. The next control is the ordinary greeting in the stable. Read `.work/travel9/shadow_sources.md` and use the fresh-ID command there after checking `node D:/work/ai_sandbox/_tools/machine-lock.mjs status`. Test with the installed Full RU t12, preserve all saves, hold still for 30 s, verify the film, flags, actual POV and release the lock when the game closes.
- [ ] **Check the helper and live icon answers.** Read `.work/travel9/progress.md` and check RemoteLLM `list_chats` before assigning work. The helper delivered the offline proposal for point 14 and synthetic tests. It has not been applied. Verify `.work/travel9/put7.diff`, especially restoration from 8c825ee and migration from 4fbf57e, against disposable copies before using new live choices. The main review had 67 decisions out of 267 at 13:48, books 3/3. Do not copy the live JSON files into Git. Keep both Tailscale pages running. Confirm the next queued points 15–17 with the helper (guild 99/100 and 199/200, return to Anvil with a cell check, sprint 384 speed and skeleton). Delayed replies concern older turns. Do not infer a stopped agent or a user's action from a no-reply notice. The RemoteLLM team has the evidence. Only the coordinator speaks. Use the required project introduction and verify delivery for every voice comment.
- [ ] **Finish [epic 186](../OblivionRemastered/plans/186_EPIC_komp050_release.md) phase 1**, [plan 187](../OblivionRemastered/plans/187_epic186_phase1_trial_run.md). Refresh the old `.work/team047/QUEUE.md` using `.work/travel9/phase1.md`, the [t12 report](testcases/reports/2026-12-26_komp050_t12.md) and [dock1](testcases/reports/2026-12-26_komp050_shadows.md). The successful dock placement supersedes the failed combined run. The updated west wrapper still needs a direct replay. The apparent third widget in M7 did not display a third line. Recheck with the repair window absent. A capture failure now stays in the queue summary, independent of gameplay status.
- [ ] Full English runs are in `.work/travel9/english.md`. Check the guide's discount and actual destination, both language variants, the manual controls, signs, bridge lamps and remaining visual cases. Do not seize the foreground without the owner's word. The old 200 arrow cap did not hold. The glass comparison `.work/glass188/glass_before_after.webp` still awaits his eye. The [launcher 0.6.0 plan](plans/84_EPIC_launcher060.md) is a separate release. The published launcher 0.5.6 used for switching sits under `.work/launcher056/KrinikOblivionLauncher/bin`.
- [ ] Phase 2 drafts are `.work/travel9/phase2.md`, `phase2.diff`, `phase2_commands.md`, `trials.md`, `achievements.md` and `roadmap.md`. Check each against the release worktree before adopting. No Steam unlock was observed. The slow wheel is covered on t11. Keep sprint 384 and Bruma 2727 separate until the owner sees them. Plan 186 uses the standalone format 1 workflow. Do not publish, delete previous releases, or push the public release branch without the owner's word.
- [ ] The actual pack **0.5.0** lives in `.work/ft_047` and its `github`, branch **0.4.7**. The other branch named 0.5.0 has the later generator and project notes. Never merge its code here. The test game has t12, and `.work/trial047/back_t11` is the fallback. Rebuild the whole candidate and rerun `test_build.py` and the real installation checks after integrating new art. Tested t12 was incremental. Keep water by rays, 4 rings and all approved changes. A single independent batch review is pending, including the eighth coordinator's work and the changes here.
- [ ] At closure `node .kaif/hooks/test-after-code.mjs --status` listed 115 paths across sessions. Preserve the debt, including unverified older tools. Use the real end-to-end paths named in the three 26 December reports before clearing anything. The strict team launch sequence has only the local test server and live preview. Confirm the actual mode at the next authorized launch. The queue correction has replay evidence only. Keep unrelated pending edits in KAIF, HOUSE_RULES.md, MASTER_PLAN.md, the maps, RESEARCH_INDEX_ru.md and older interviews intact.

KNOWLEDGE: [Dialogue and travel](researches/oblivion/KOMP_COACH_RETURNS.md), [equipment shadows](testcases/reports/2026-12-26_komp050_shadows.md), [icon loading](testcases/reports/2026-12-26_komp050_remote_icons.md), [RemoteLLM timing](PROJECT_HISTORY.md#26-december-2026--delayed-remotellm-notifications), EXP-0881 and EXP-0882. House rule 5 and TEAM_CONSTITUTION.md cover communication and active coordination.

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
