# KUMM — Current Status

## 26 December 2026 · Ninth coordinator, Full 0.5.0

- **t12 installed and verified**, Full RU ce11a27500d2, 850 files. Private b768e7b. The Spire and castle round trips passed. Refusal at 49 gold and a new trip at 50 passed. The first castle setup left the ground unloaded. The actual trip from Chorrol loaded the gate, road, horse and coachman. M7 passed with one bottle. [Report](testcases/reports/2026-12-26_komp050_t12.md).
- [Interview 068, Q1](interviews/interview_068_komp_old_map.md). [OWNER] 26 December 2026 12:42 Minsk · «А». Keep first-visit travel for everyone and warn existing players in both languages. Recorded in plan 187 and the 0.5.0 release draft.
- [Icon review](plans/komp050_icons.md) resumed on the owner's tailnet. Pages 5 and 6 have separate decision files. The helper was working when checked at 13:41 Minsk. Items 1–13 are in `.work/travel9/progress.md`. Item 14 has drafts in `.work/travel9/put7.py` and `.work/travel9/test_put7.py`. Check the live progress file before integration. The earlier correction for item 489 is already in 4fbf57e.
- The [private review pages](testcases/reports/2026-12-26_komp050_remote_icons.md) now load one nearby item at a time. Page 6 complete. Choice А for the Mysterium Xarxes is in fc961c3 after t12. Reconcile further answers with `put7.py look` before the next build. Public draft d2bf39e is local only.
- [First-person equipment shadows](bugs/312_komp_first_person_bow_shadow.md) reproduced after coach travel. [Interview 069](interviews/interview_069_komp_first_person_shadow.md) awaits the desired appearance. The guide accepted a paid trip after both recommendations, the groom offered no journey and [the boat refused the locked route](testcases/reports/2026-12-26_komp050_shadows.md). Check the English cases separately. The camera, slider and roadmap proposals in `.work/travel9` are drafts.
- Private 5930961 includes 23 further approved armor shots after the book. Private 10f4a7e updates six helmets and gems, two were revisions. Through 4fbf57e the 13:32:41 Minsk snapshot has 490 changed pictures plus 21 rings and 203 undecided. The review remains live. Installed t12 contains the original 457 changes. See [the reconciliation note](plans/komp050_icons.md) before applying more.
- [Shadow control](testcases/reports/2026-12-26_komp050_shadows.md). Eight meshes start casting before the coach receives payment. Cancelling leaves them casting. First person after a POV cycle clears them. Next isolate greeting and ordinary NPC exit before choosing a repair. Helper evidence and candidate probes are under `.work/travel9/shadow_sources.md`.

[Owner assignment and communication rule](PROJECT_HISTORY.md#26-december-2026--team-communication-in-remotellm). RemoteLLM chat `KOMP 0.5.0 | Travel | 9` covered the castle, guild, groom and boat offline. The coordinator handles [the crash when leaving Frostcrag Spire](bugs/311_komp_spire_coach_crash.md), integration and all live runs. [Correction to the earlier stop report](PROJECT_HISTORY.md#26-december-2026--delayed-remotellm-notifications).

## 26 December 2026 · Historical handover of the eighth coordinator, t11

**The handover, step by step: `.work/team047/HANDOVER_COORDINATOR.md`,** a text for the next chat: `.work/team047/prompt_coordinator10.md`, it is opened by his word alone. The eighth coordinator, session 6d1e25ca, began on 26 December at 01:57. [OWNER] 02:11 Minsk · «И давай продолжим программирование и тестирование сборки». Handover of the seventh: `.work/team047/HANDOVER_COORDINATOR.md`. 🔴 [OWNER] 26 December 2026 02:51 Minsk · «Твой чат на сегодня будет заключительным, работай автономно до переполнения контекста, а затем закрывай чат и новый не открывай». So: the loop `/dayloop` in queue mode until the window is full, then `/end-chat-soft`, and no new chat is opened. No helper is raised today.

### Where to continue, the newest first

- [ ] 1. 🎯 **t11 stands in his game since 26 December 03:29,** catalogue d8d842005b4a, 850 files, back to t10: `.work/trial047/back_t10`. It has 457 of his pictures and the glass. `test_build.py` 30 of 30, first start clean, water by rays 34 of 34, 52 pictures in the bag. **The common run:** green are `guild`, `chimekept`, `chime` but for one place, `fire`, `arrows`, `flowers` but for the brew. Since then green on t11: five journeys by coach, the look of the whole land, seven signs, the lanterns, six inns, and of phase 2 the slow wheel W1 to W8. 🔴 **[Bug 311](bugs/311_komp_spire_coach_crash.md): the game falls when the coachman of Frostcrag Spire drives the hero back, two of two. It comes first in the next chat, the release waits for it.** Open: the coachman of the castle and the guide of the guild offer a member no journey, the groom, the boat, M7, some cases by eye, list in the handover, part 3. [Report of t10](testcases/reports/2026-12-26_komp050_t10.md), [of t11](testcases/reports/2026-12-26_komp050_t11.md).
- [ ] 2. ❓ **The glass of the game as on the pictures, done, his eye is asked.** [OWNER] 26 December 2026 00:29 Minsk · «то, как у тебя получилось стекло алхимических приборов, хрустального шара, часов - так нужно чтобы их модели выглядели и в игре» · 02:44 «ClutterGlareFix можно отказаться, если он тебе мешает». That mod had hidden the glass. Two numbers in three materials of the game, `glass.py`, private 334c2d6, seen in t11 out of the archive. Before and after: `.work/glass188/glass_before_after.webp`. The mod keeps dishes, silver and bottles. [Idea 41](ideas/oblivion/41_glass_like_on_the_pictures.md).
- [ ] 3. **His choice of pictures goes on,** when he likes: page 5, port 50974, 243 open, and page 6, port 50975, three books, one of them open. [OWNER] 26 December 2026 02:10 Minsk · «У тебя многие книги уже были правильно сняты»: 16 of 17 stay as they are, only the Mysterium Xarxes was wrong. After each batch: `put7.py go part`, test, commit, push. [Plan](plans/komp050_icons.md).
- [ ] 3a. ❓ **Two answers of his are wanted.** A hero of 0.4.6 loses the fast travel to the towns, 1 of 43 places stays open: our advice is to accept it and to say it in the notes, the coaches take him there. And whether a helper is raised. Told, no question: the game does not keep the limit of 200 arrows, 210 lay, harmless.
- [ ] 4. Then his order: phase 2 of [epic 186](../OblivionRemastered/plans/186_EPIC_komp050_release.md), the trials 384 and 2727 for his eye.

KNOWLEDGE of the eighth: the shadow of clouds in a shoot, how dense glass is, how long an arrow lies, in the game map · clocks of an actor, `tgm` and the quiver, how a run is ended early, in REMOTE.md · books, the steady sun, in the guide of the pictures · EXP-0879, EXP-0880.

⚠️ Owed by the eighth: nobody else has read `glass.py`, `test_glass.py`, the changes of `komp_items_shoot.py`, `komp_common047.py`, `komp_travel047.py`, `komp_trials.py` of this night, nor the scripts of the pictures in `.work/redo050`, they go to the one reader of the batch behind phase 1. Old trial packs in `.work/trial047`, t3 to t9_chosen, may go then.

[What the seventh coordinator had done](PROJECT_HISTORY.md#26-december-2026--what-the-seventh-coordinator-had-done-moved-out-of-statusmd-by-the-eighth).

⚠️ Owed: nobody but the coordinator himself has read the scripts of this night, `.work/redo050`, they are not in git · the claymore 892 is thin and dark in the list of the game, for his eye · from the evening before, [moved to the history](PROJECT_HISTORY.md#26-december-2026--blocks-of-three-coordinators-of-25-december-moved-out-of-statusmd-by-the-seventh): Full EN of the four rings once, a sentence on achievements in the notes · 20 older stands always end with code 0, listed in review 4.

## 25 December 2026, 16:27 · KOMP 0.5.0, handover of the second coordinator

[OWNER] 25 December 2026 16:25 Minsk · «Закрывай твой чат». No new coordinator was named, the prompt for one lies ready, `.work/team047/prompt_coordinator3.md`. [What this seat has closed](PROJECT_HISTORY.md#25-december-2026-1501-to-1640--closed-points-of-the-second-coordinator).



### Where to continue

- [ ] 1. 🎯 **[Epic 186](../OblivionRemastered/plans/186_EPIC_komp050_release.md), the release 0.5.0.** Where it stands and what comes next: the section at the top and `.work/team047/HANDOVER_COORDINATOR.md`. Closed points of this list: [in the history](PROJECT_HISTORY.md#25-december-2026-1922-to-2030--closed-points-of-the-fourth-coordinator).
- [ ] 4. **He looks at the fight of mod 2792 himself,** 14:53, ours is only that it is loaded and its numbers stand in the memory. The new sprint 384 and the dressed-up Bruma 2727 are shown to him before they are taken.
- [ ] 4d. **Interview 065 is answered,** 25 December 15:40 to 15:42, all of it is carried into the plans: 197 pictures, robes larger, a picture for every kind of ring, the conditions for deleting old releases, 0.6.0 for the generator for the time being. **Later for him,** when the start `seen` has shown it: a hero of 0.4.6 may have to visit every town once more. An issue on GitHub for bug 308 is not filed.
- [ ] 4a. 🔴 **The water by rays belongs to 0.5.0,** [OWNER] 25 December 2026 15:02 Minsk · «и отражение лучами - это же часть поставки сборки». [AI] His decision of 23 December 10:24, interview 060: a row in the graphics menu, off by default. His word of 24 December 15:57, «Наш фикс SSR пока не реализован, его в сборку не берем», spoke of the repair of SSR alone. An agent had stretched it over the water by rays, so 0.4.6 went out without it. [/AI] So `feature/water-rays`, private 021622f, public a28924b, is merged into `.work/ft_047` before the next composition, it meets the sliders in main.lua and graphics_menu.py. t2 does not have it. **Pictures and GIFs for the notes are taken along the way and only with his graphics settings, water by rays, never SSR,** his word of 15:01, rule 4, plan 187 step 10a.


- [ ] 🔴 **The release is 0.5.0 and no longer 0.4.7.** [OWNER] 25 December 2026 14:54 Minsk · «давай это будет версия 0.5.0, а то, что мы делали - генератор NPC, качетсво предметов, переносится дальше». The number stands in build.py, the label, chapters.json and docs/releases/0.5.0.md of `.work/ft_047`. The branch keeps its name `0.4.7`: **the branch `0.5.0` is NOT this release,** it holds the generator. Owed with it: the PDF of the guide under the new name and the old one out, the public pages `docs/releases/roadmap-0.5.0.*.md` with their links in README and guide, they promise the generator for 0.5.0, the tables of versions in `reports/komp_approved_mods_versions_ru.md` and `ideas/oblivion/40_approved_mods_by_version.md`. ❓ The number behind it, 0.6.0 is our proposal.
- [ ] 🔴 **0.5.0 goes out whole, with every file, translation and voice,** [OWNER] 25 December 2026 14:56 Minsk · «И она будет полная, со всеми файлами, переводами, озвучками, и после релиза 0.5.0 можно будет удалить прошлые релизы сборки, когда докажем, что 0.5.0 стабильна». No piece of it may name an older release, see plan 182 and the checklist KOMP_RELEASE_NOTES.md. Nothing is deleted before 0.5.0 has proven itself and he has seen the list.
- [ ] 🎯 **The scope is decided,** [OWNER] 25 December 2026 13:13 Minsk · «делаем это всё. Это будет скоупом выпуска  0.4.7 + фикс по обращению юзера». Camera, own slow wheel, four sliders, 197 icons, Alchemy, the three measurements for the quality of things, the repair of bug 307. [Plan 182](../OblivionRemastered/plans/182_komp047.md). Alchemy has all its answers since 13:20, [interview 062](interviews/interview_062_komp_alchemy.md), the module is written and holds beside the code of the game, [plan 185](../OblivionRemastered/plans/185_epic176_alchemy.md), the game is next.
- [ ] **Camera controls first.** [Plan 87](plans/87_camera_wheel.md) and [parent plan 182](../OblivionRemastered/plans/182_komp047.md). Books and riding are regression situations for the camera, not separate gameplay features. The question at 01:13 was «Книги? Верховая езда???». Check first how the game handles a book, then prove that using the wheel there does not change the stored camera distance. On horseback a near distance on foot must not produce dead steps or enter first person. Keep current tuning provisional. Real middle click with Enemy Threat, gamepad, sprint, aiming, swimming, death, in-process reload and foreground frame time are open. Do not seize the user's monitor.
- [ ] Both camera worktrees are in `.work/ft_camera_wheel` and its `github`, branch `feature/camera-wheel-047`, private c1f13fb, public c46dbc3. The feature is ahead of the internal pack snapshot. Run `python -B -X utf8 testcases/tools/komp_queue047.py check`. The [wheel checks](testcases/reports/2026-12-25_camera_wheel.md) intentionally report PARTIAL for K5/K9. [K14–K16](testcases/reports/2026-12-25_camera_continuity.md) passed twice across four game processes. Reproduce with `python -B -X utf8 testcases/tools/komp-camera/continuity.py go persist3` using a fresh prefix, the script takes the lock. Check for any existing player preset before running. From pwsh ensure the child Windows PowerShell module path contains its own system modules, as in the [owner run](testcases/reports/2026-12-24_komp_owner_rays.md).
- [ ] **Launcher 0.6.0**, `.work/launcher057`, branch `feature/launcher-dead-ends`, 13be06e. [Epic 84](plans/84_EPIC_launcher060.md), [plan 86](plans/86_epic84_integration.md), [first phase](testcases/reports/2026-12-24_launcher060_manifest.md), [integration](testcases/reports/2026-12-25_launcher060_integration.md). The pack owns launch flags and config policy. [Bug 305](bugs/305_komp_orphan_receipt.md) fixed on the development branch. [Bug 304](bugs/304_komp_ue4ss_fault_at_start.md) still needs evidence of the real menu after a slow start. The Windows timer used the OBSE parser, not the live loader. [Bug 306](bugs/306_komp_camera_notch_cost.md) stays open for end-to-end measurements.
- [ ] **Inherited test debt.** `node .kaif/hooks/test-after-code.mjs --status` still reports 100 items from earlier work, starting with face_variant.ps1, komp-capture.cjs and ui-manual.mjs. Group by owner and run the matching real workflows before claiming those checks. Do not waive the list. Current changes have separate evidence in the reports above.

KNOWLEDGE: A saved setting has to be read again after restart. A camera arm target and physical view distance differ near a wall. See [engine map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), [launcher path](PROJECT_ARCHITECTURE_INTERNAL_MAP.md) and EXP-0858. The three integrated batches and the later camera continuity batch had independent reviews. The strict-review mode was requested for this chat.

KNOWLEDGE, 25 December 16:27: a door that waits for a fade and what the console does to it, markers behind the gates, who can speak a spell, in the game map · the mark of achievements in every save, in `plans/komp050_achievements.md` · how a ring and an amulet are turned for a picture and how every kind of ring gets its own, in `researches/oblivion/KOMP_CLOTHES_ICONS.md` · the whole release has its tool, `KOMP_RELEASE_050.md` · lessons EXP-0864 to EXP-0867.

KNOWLEDGE, 25 December 15:02: where a raised skill stands in the hero, when the game counts the needs anew, marks of the map and compiled script lines are in the game map. Who does what for Alchemy is in the internal map. Whom 2792 changes is in its card. That 0.4.0, 0.4.1 and 0.4.4 are still leaned on, is in `researches/oblivion/KOMP_RELEASE_050.md`. The whole 0.5.0 is made by `pack/cumulative.py` without `--base`, decided and written on 23 December, plan 179. Lesson EXP-0863. MASTER_PLAN.md has the sentence about 0.5.0 in the working copy alone, beside the uncommitted rework of 21 December.

KNOWLEDGE: how the game reads Alchemy, the slots of the record of the hero and the lines of the potion on the page stand in the game map and in research 201. Two lessons, EXP-0860 and EXP-0861. Helpers as chats: rule 5.

⚠️ Owed by the coordinator of 25 December, 15:01 to 16:40: nobody else has read what was written after the review: `WaterRays.lua` build 36, `guide()` in travel.py, `ring_pictures.py`, the merge of the water, the repairs of the stands, `komp_queue050.py`. They go to the one reader together with the mod of the rings.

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
