# KUMM — Current Status

## 22 December 2026 · 18:08 · several agents work at the same time

[OWNER] 22 December 2026 18:07 Minsk · «я поднимать буду еще агентов в помощь, найдешь их, напишешь им сообщения, работайте совместно, делите работу, создавайте фича ветки».

- [ ] **A new helper starts here:** read [TEAM_CONSTITUTION.md](TEAM_CONSTITUTION.md) in full, look at the board with `node tools/team-board.mjs show`, pick a free work in [plan 173](../OblivionRemastered/plans/173_team050.md) and write to the coordinator, the session «Незавершённые работы к 0.4.2». Pack 0.4.2 belongs to its own session, see the next section.

### Handover of the coordinator, 18:42

The coordinator's chat is at 80 % of its window. Whoever takes over runs `node tools/team-board.mjs clear coordinator` from a new seat or asks Nikolai, then joins as `coordinator` and tells the four sessions.

- **Game order:** camera (376fc5), then the run of the 0.4.2 candidate 711e5202f989 with poison and sliders (3f8fe6, [cases](testcases/TC_komp042_options.md)), then the combat module (3f8fe6), then the rest.
- [ ] **Difficulty scale**, branch `feature/difficulty-scale`. The module is proven on the damage code of the game. Next: one slider instead of the first two rows of `DT_Modern_Settings_GameplayGeneral` (extracted in `.work/ft_difficulty_scale/_work/t`), then the [game cases](testcases/TC_komp_difficulty191.md).
- [ ] **Russian voices with lip sync**, the owner wants to see the talk with the Emperor in the prison with it and with ours. No free seat has it yet. [Notes](ideas/oblivion/russian-voice-coverage.md), files in `.work/voice_lipsync`, the download runs from this chat and has to be started again if the chat closes.
- [ ] **Water reflections:** the picture first, top of [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md). Nikolai was asked on 22 December 18:42 whether to film the trail of the bow before 0.4.2 is out.
- [ ] Nikolai was asked whether our combat module replaces the three approved mods.
- KrinikOblivionSlowMotion has no source in `0.5.0`, only in 0.4.x and main. Bring it over at the next merge.
- [ ] The stop hook test-after-code shows files of all sessions to everybody (EXP-0729). [OWNER] 22 December 18:46 «Каждый судит свое». Session 376fc5 makes the list separate for every session.

## 22 December 2026 · handover · build pack 0.4.2

[OWNER] 22 December 2026 15:45 Minsk · «Сейчас важно доделать по сборке 0.4.2 дела» · «Фиксить ССР будем потом». Another session continues SSR at the same time by his word of 15:56, see its section. · 16:00 «Режим строгого ревью для сборки 0.4.2»: the strict-code-review skill applies to this release, one independent reviewer once for the whole batch, phase 4 of the epic.

[OWNER] 22 December 2026 17:03 Minsk · «в новом чате продолжим 0.4.2 готовить к релизу».

[OWNER] 22 December 2026 17:21 Minsk · «пора закрывать чат, в новом чате продолжим собирать 0.4.2 в релизу, а ССР потом продолжим, в 0.4.2 сср не берем». KrinikOblivionSSRFix stays out of 0.4.2. SSR waits until 0.4.2 is released.

- [ ] **Start here.** [Epic 169](../OblivionRemastered/plans/169_EPIC_komp042.md), rows A to H. Final candidate **711e5202f989** in `.work/komp042/_work/full08`, built twice alike, 16 checks. Rows A to E passed in the game: [RU](testcases/reports/2026-12-22_komp042_game.md), [EN](testcases/reports/2026-12-22_komp042_game_en.md), [second round](testcases/reports/2026-12-22_komp042_round2.md). Running in other sessions since 18:41: the game cases of the poison and the sliders ([list](testcases/TC_komp042_options.md), session 3f8fe6) and the delivery, step 3 with D1 and D2 ([plan 172](../OblivionRemastered/plans/172_epic169_3_delivery.md), session fa1728). Left after them: D3 to D10, one independent review of the whole batch, notes from the local branch feature/042-notes of the public repository (not pushed, the owner has not read them), beautiful frames, publication on his word.
- [ ] **The contents are decided, do not ask again.** [OWNER] 22 December 18:32 «Я давно ответил, что да, войдут.» · «И яд и ползунки», said to session fa1728. Rows F, G and H of the epic.
- [ ] How to run: lock as kumm-komp042, `.work/komp042/_work/rebuild.sh <new name> <installed recipe> <backup name>` rebuilds, checks and installs the candidate (from the development build give d88877e75c2e). Then `komp_run.ps1 -Name <run>` in the background, `komp_enter.py`, cases through `komp_live.py`. For English use `komp_switch.ps1 -Lang en`. Back to the development build only with `komp_restore.py … .work/komp042/_work/dev_backup/installation.json`, the launcher refuses a lower number.
- [ ] **The look of the Chameleon, first thing to show him.** [OWNER] 18:45 «Как я на основании только вида 22 должен принять шкалу?». One strength is not enough, he chooses a whole curve. `.work/komp042/_work/game/cham_levels.py <run folder>` shoots strength 10, 22, 50 and 100 in three looks and two weathers, session 3f8fe6 was asked to run it inside its run `runs/o1`. When 26 files level_*.webp are there: `cham_levels_page.py <run folder> ../OblivionRemastered/releases/0.4.2/comparison/chameleon_levels`, look at it, open it in his browser, ask for a row. Looks 2 and 3 are the curves b and c in cham_levels.py. A chosen one goes into KrinikOblivionChameleon.lua, then a new build, the notes and the package again.
- [ ] Waiting for the owner: the reply in issue 4 ([draft](bugs/205_komp_load_1509.md)), the two translations ([sheet](../OblivionRemastered/researches/KrinikOblivionRussianLocalisation/SkillDescriptions.md)), and the push of the public branch 0.4.2 (three commits, a544211 to cf49933): auto mode refused it at 18:42 as a possible leak, he was asked. Publication of 0.4.2 needs his separate word.
- [ ] Delivery, session fa1728: the package of 711e5202f989 is built in `.work/ft_042_delivery/c08`, 23 new files, 61,901,985 bytes, 93 units come from v0.4.0. D1 and D2 wait for the game lock until 20:46. A new candidate needs notes.py and komp042_stage.py again.
- [x] Merges of 0.4.2 checked as a whole on 22 December 18:47 (order of work: [TEAM_CONSTITUTION](TEAM_CONSTITUTION.md), section 5). Private branch at 65005cc and public at cf49933 hold every file of 0.4.2-graphics, feature/042-fonts up to 1f93fa6 and feature/042-status-cost. Known differences: build 10 of Tweaks in the ledger, the input name BEFORE042 in test_fonts.py. Not merged on purpose until the notes are read: a4d7d2d, 145ab44 and c849fca of feature/042-fonts, feature/042-notes of the public repository. The release session also leads the common test, the run of 3f8fe6 is part of it. The strict review ordered at 16:00 stays.
- [ ] [Bug 205](bugs/205_komp_load_1509.md) is fixed and verified, on 22 December also with an autosave, a named save and a quicksave written by the plugin and loaded after a restart. Full EN is open.
- [ ] [OWNER] 22 December 16:25 «кадры красивые, можно было бы для релиз ноутсов набрать» · «или даже для РИДМИ страницы». Shoot 4K views without HUD on the candidate, show him one page to choose from, phase 5 of the epic. Show there the Chameleon at 22 and at 100 as well: without the old flash the steady look at 22 is faint, he should confirm it.
- [ ] A folder `Krinik_Oblivion_Mod_Pack_0_4_2` is left in the game root, hard links of the first candidates. Deleting it was refused by the permission rules, the owner has to allow it. rebuild.sh reuses it.
- [ ] Development Full RU: 678 receipt files, recipe d88877e75c2e, returned and verified at 16:57 after the 0.4.2 runs. It supersedes 677 and 1121be3e below. The SSR session may add KrinikOblivionSSRFix.dll beside them.
- [ ] A second session works on SSR in the same tree. Agree on the game through SendMessage and the machine lock. The guarded run scripts `.work/issue4/run.ps1` and `enter.py` need Windows PowerShell 5.1 and the lock taken as kumm-crash. Loading a chosen save from the menu is described in [REMOTE.md](testcases/tools/komp-scene/REMOTE.md).
- [ ] [Virtual gamepad for the remote](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · the owner's request, ViGEmBus runs on this machine, no client yet. That plan, MASTER_PLAN.md and HOUSE_RULES_REFERENCE.md carry new lines of this chat inside uncommitted edits of earlier sessions.

KNOWLEDGE (22 December, 17:10): the two dissolves under the Chameleon are in the [engine notebook](../OblivionRemastered/researches/132_instances.md), entry of 16:06, and EXP-0727. The builder and the build counters are on the [internal map](PROJECT_ARCHITECTURE_INTERNAL_MAP.md). Guarded runs of a candidate are in [REMOTE.md](testcases/tools/komp-scene/REMOTE.md#guarded-run-of-a-pack-candidate).

KNOWLEDGE: how a loaded save is matched to the save list and why a Russian name broke it, in the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) and the engine notebook. EXP-0725, with EXP-0702 corrected. Typed names travel as Latin keys. The skill texts of bug 254 come from the 2006 game.

## 22 December 2026 · 17:25 · parked until 0.4.2 is released · SSR, the reflection under the bow works in the game

[OWNER] 22 December 2026 · 15:56 «Пока соседний агент делает сборку 0.4.2, ты продолжай работать над фиксом ССР» · 16:54 «НАКОНЕЦ-ТО! Ты нашел то, про что я говорил, небольшая хитрость в изменении порядка рендерера» · 17:10 «ничего себе. у тебя что-то получается?!»

- [ ] **When SSR resumes, start with the picture.** On 22 December 18:40 the owner still saw an artifact, and he is right: right of the island the reflection of the far forest is still torn, see the top of [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md). The statement below about the island holds only for the water under the island.
- [ ] Then the cost. 65 instead of 70 frames per second while the bow is raised near water. The module's own lists take 0.4 of 1.2 ms. How to find the rest is in [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md). Then cases H6 to H10 and H13 of the [case list](testcases/TC_komp_ssrlayer267.md): other gear, NPC with the same bow, sun, night, town, interior.
- [x] Proven at one place in overcast weather: the island stays in the water below the bow in its own colors, bow and hands unchanged, no flicker. [Report](testcases/reports/2026-12-22_ssrlayer267.md) · [page for the owner](../OblivionRemastered/releases/0.5.0/comparison/ssr267/index.html), opened for him at 17:13. His verdict on the frames is open.
- [ ] Before players: the mod has to mark the models itself (events OnShieldChanged, OnWeaponChanged, SwitchPOV, load, see KrinikOblivionTweaks), one independent code review (house rule 31), frame generation and other resolutions.
- [ ] Nothing of SSR is installed, the lock is released, 64 saves equal after both runs. For a run: lock as kumm-ssr, `.work/ssr267/diag.ps1` builds, copy the DLL to OBSE/Plugins, `start_b.ps1` with a new folder name in Windows PowerShell 5.1, `session.py <folder> load|truth|still|clips|fps|log`, `scene.py quit`, remove the DLL and its log. Stand: `.work/ssr267/stand.ps1`, broken versions: `mutants*.ps1`.

KNOWLEDGE: transient custom depth, list order, the driver's copy hazard and the two failed fillings are in the [engine notebook](../OblivionRemastered/researches/132_instances.md#22-december--water-trace-without-the-first-person-models-results). EXP-0726. A statement of 14:22 about readable custom depth is corrected there.

## 22 December 2026 · 12:28 Minsk · KrinikOblivionDevTools installed

[OWNER] 11:57 «диагностический мод делай не временный, а полноценный» · «KrinikOblivionDevTools». [Source](../OblivionRemastered/github/mods/KrinikOblivionDevTools/) · [report](testcases/reports/2026-12-22_devtools265.md) · [interactive submission order](../OblivionRemastered/releases/0.5.0/comparison/devtools265/index.html). Local development plugin alongside KompScene, disabled on normal launch. Four clean guarded exits. Last quicksave C9839383, reservation released, no .once marker. No public release. Earlier 11:53 task now resolved for four first-person component signatures in 18 complete spans. Lumen receives the closest-depth chain from the main depth and reads the previous color copy. Next [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md). SSR fix remains open. Do not repeat the control matrix.

## 21 December 2026 21:52 Minsk · Quality selectors · next

[Owner direction](../OblivionRemastered/plans/166_krinik_oblivion_graphics.md#five-positions-per-existing-group) · [paired rows and live commands](../OblivionRemastered/researches/166_quality.html#pairs) · [run evidence](testcases/reports/2026-12-21_komp_fps259.md#fifth-command-and-reader-recovery). Keep broad groups, target five positions for existing quality selectors and only expose clearly visible independent effects. Global presets stay deferred. The live desktop menu still has four quality steps. The alternate data is unsafe to expose unchanged. Five groups retained changed values after the 0 → 4 → 0 round trip. Both foliage discard flags stayed on even at Ultra. No visual difference established for Hair or Cloth at 4. All ten commands were accepted via the developer remote. Do not equate this with a working fifth menu step.

- [ ] Design a reversible desktop Minimum for each group. Verify direct transitions, reactivation and the first load after a saved minimum on copies. Keep ordinary values 0–3 and their saved identities. Resolve parent changes versus manual overrides. Do not assume raw code 4 gives a fifth distinct result on PC.
- [x] Tested remote read recovery after brief Windows denial. See [252](bugs/252_komp_remote_menu.md). Last game exit 0. All 64 protected files and 693 installed entries matched, lock free.

## 21 December 2026 16:56 Minsk · parked · creature generation in Full 0.5.0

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

- [ ] [Soul accumulation in gems](../OblivionRemastered/plans/101_smart_soul_gems.md) · the owner called it important on 22 December 17:46. Static reading is done on 22 December: the size of the soul and the field chosen for the exact charge lie in the gem's own data, both go into the save (`researches/NEW_soul_gems.md`, branch `feature/soul-gems` of the private pack). The module is written (63b550e in the local branch `feature/soul-gems` of the public repository, not pushed) and passes an offline replay on the game's own code, [stand](testcases/tools/komp_souls101.py): 610 inventories as the rules model. It has not run in the game. Next: the build step, log lines, where the five capacities of the pack are set, then one game run with the case list of plan 101.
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
