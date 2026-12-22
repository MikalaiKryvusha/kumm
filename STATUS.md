# KUMM — Current Status

## 22 December 2026 · 18:08 · several agents work at the same time

[OWNER] 22 December 2026 18:07 Minsk · «я поднимать буду еще агентов в помощь, найдешь их, напишешь им сообщения, работайте совместно, делите работу, создавайте фича ветки».

- [ ] **A new helper starts here:** read [TEAM_CONSTITUTION.md](TEAM_CONSTITUTION.md) in full, look at the board with `node tools/team-board.mjs show`, pick a free work in [plan 173](../OblivionRemastered/plans/173_team050.md) and write to the coordinator, the seat `coordinator` on the board. Pack 0.4.2 belongs to its own session, see the next section.

### Handover of the coordinator, 19:45

[OWNER] 22 December 2026 19:39 Minsk · «Закрывай чат, в новом продолжим готовить релиз 0.4.2», said to the session c7a433, coordinator and chief of 0.4.2 since 18:53. **The new chat takes both roles:** `/resume`, the [constitution](TEAM_CONSTITUTION.md), `node tools/team-board.mjs join coordinator …`, then the section «handover · build pack 0.4.2» below. No other window works, all the others are closed.

- **Order of the owner** (18:46, [constitution](TEAM_CONSTITUTION.md), section 5): every seat judges its own work, the branch is merged, who merged judges the upstream branch, one chief tests everything together.
- **Game order:** 0.4.2 first (delivery D1 to D10, frames for the texts), then the combat module, the camera, souls and the difficulty scale. All four are free, handovers below. The game and the lock are free.
- [ ] **Difficulty scale**, branch `feature/difficulty-scale`, folder `.work/ft_difficulty_scale`. The module is proven on the damage code of the game, 24 checks. Next: one slider instead of the first two rows of `DT_Modern_Settings_GameplayGeneral` (extracted in `_work/t`, the way of [graphics_sliders.py](../OblivionRemastered/tools/pack050/graphics_sliders.py)), UI −100 to 100 over the stored 0 to 5, then the [game cases](testcases/TC_komp_difficulty191.md). No seat has it now.
- [ ] **Russian voices with lip sync.** Nikolai wants to see the talk with the Emperor in the prison with it and with ours. No seat has it. [Notes](ideas/oblivion/russian-voice-coverage.md). The download in `.work/voice_lipsync` stopped with this chat: the installer and Voices_Legacy are complete, Voices_Main is partial. Go on with `python -I -X utf8 get.py <id> <name> <sha256 or -> files` for the rest of `want.txt`, one at a time, it continues a partial file.
- [ ] **Water reflections:** the picture first, top of [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md).
- [x] **Guard test-after-code.** Every session is stopped for its own code only, [OWNER] 22 December 2026 18:49 «Правьте как лучше для вашей работы», said to 376fc5. Ten cases in `tools/guard-sessions-cases.mjs`, eight of them red on the old guard. Entries written before 18:50 have no owner: they stay in `--status` and stop nobody.
- [ ] **Unanswered questions to Nikolai:** film the trail of the bow before 0.4.2 is out or after it · does our combat module replace the three approved mods · who takes the voices.
- KrinikOblivionSlowMotion has no source in `0.5.0`, only in 0.4.x and main. Bring it over at the next merge.

KNOWLEDGE (22 December, 18:50): the difficulty tables and the formula are in [bug 191](bugs/191_komp_damage_scale.md), the soul capture event in [plan 101](../OblivionRemastered/plans/101_smart_soul_gems.md), the camera lengths and the lessons of Conan in [plan 139](../OblivionRemastered/plans/139_EPIC_komp050.md), the voice pack in the notes above. EXP-0729 and EXP-0732.

### Handover of the seat camera, session 376fc5, 18:56

[OWNER] 22 December 2026 18:55 Minsk · «Закрывай свой чат». The works below are free.

- [ ] **Camera distance on the wheel, first run in the game.** The module is written and passes its check without the game, it has never run in the game and nothing loads it yet. Everything is ready as commands: branch `feature/camera-wheel` of the pack, `plans/NEW_camera_wheel.md`, section «Next step, ready to run» (pushed, 527bb8f). The module lies in the branch of the same name of the public repository, be1d774, only on this disk in `.work/ft_camera_wheel/github`. Keep `.work/ft_camera_wheel` and `.work/camera_recon` until it is merged. The way was found in the first look, [report](testcases/reports/2026-12-22_camera_wheel_look.md). The owner turns the wheel himself and picks the ends, the step and the speed before the merge.
- [x] **Cost of the effect repair for 0.4.2:** merged as cf49933, measured in runs e5 and e6. Open for 0.5.0: Lua's garbage collector takes up to 2.5 ms about once per run, and the Chameleon pass of the hero takes 0.7 to 2.2 ms each time (notebook, entry of 18:22). An armed person under invisibility was not seen in either run.
- [x] **Guard test-after-code** answers for each session alone, d5bbb045. Seen live in one window. Two entries from before the change stay without an owner in `--status`, they stop nobody.
- The page with the looks of the Chameleon was not started, no frames had come. It went to the coordinator.

KNOWLEDGE: how the native effect component keeps its material data and what the collector costs are in the [engine notebook](../OblivionRemastered/researches/132_instances.md), 22 December 18:22, and EXP-0731. How the camera states hold their lengths and which event sees the wheel is in `researches/NEW_camera_wheel.md` of the camera branch, its place on the game map comes with the merge.

### Handover of the seat souls, session fa1728, 18:49

[OWNER] 22 December 2026 18:48 Minsk · «Пора закрывать твой чат, передавай работу главному». The coordinator is the seat `coordinator` on the board. The works below are free.

- [ ] **Delivery of 0.4.2, first.** [Plan 172](../OblivionRemastered/plans/172_epic169_3_delivery.md), section «State and ready commands». The package is staged in `.work/ft_042_delivery/c08`: 23 files, 61,901,985 bytes to upload. D1 and D2 have NOT run: the launcher refuses while any Oblivion runs, the lock was busy. My waiting queue is stopped. When the lock is free: `bash .work/ft_042_delivery/queue.sh`, it takes the lock itself, runs eight updates and releases it. D3 to D10 and step 5 need changes named in the plan.
- [ ] **Texts of 0.4.2.** Drafts in `.work/ft_042_notes`, commit 8bcec44, local on purpose: the repository is public and Nikolai has not read them. Generator and the source of every sentence: `tools/pack042/notes.py` and `plans/NEW_epic169_5_texts.md` in branch `feature/042-fonts` of the private pack. After the last build run notes.py with the new ledger (Tweaks is build 10 now), then komp042_stage.py again, the text is part of the package.
- [ ] **Combat mods, the seat is free.** Branch `feature/combat-mods` of both Oblivion repositories, pushed, folder `.work/ft_combat_mods`. One Mainspring module of our own, [KrinikOblivionCombat](games/OblivionRemastered/mods/KrinikOblivionCombat.md), replaces the three approved mods. Written, builds, 52 handler checks and 20000 pairs against the code of the game passed offline. **Never run in the game.** Next: merge 0.5.0 into the branch, lock kumm-combat, `python testcases/tools/komp-combat/stand.py build <SDK include> <module> .work/combat_src/run1`, `stand.py install`, `komp_run.ps1 -Who kumm-combat`, `komp_enter.py`, then C0 and C1 of [TC_komp_combat](testcases/TC_komp_combat.md) with `komp-combat/cases.py`. After the run `stand.py remove`, /fable-judge on the own claims, then tell the coordinator the branch is ready.
  - The SDK headers are in `.work/komp112/manager215/sdk/src/include`. `cases.py` has not run yet. Seen on 22 December: `placeatme` puts the target about 800 units away and `prid` with `setav health` does not reach it, so step up to it as in `NEAR` of `testcases/tools/komp-options/p6.py` and raise its health another way. First `tcai`, `tai`, `player.setav strength 200`.
  - To learn in the game: which posture flags a standing hero has (MSPR_DETECT_RUNNING without MOVING), whether a target still counts as unaware when a spell lands, whether the red crosshair shows with BetterReticle.
- [ ] **Souls in gems**, branch `feature/soul-gems` of both Oblivion repositories, folder `.work/ft_soul_gems`. The module passes [offline](testcases/reports/2026-12-22_komp_souls101_offline.md), 15 broken versions are caught. **Not ready for the merge.** Next: a build step like `tools/pack050/names.py`, a log line per capture with its time, find where the five capacities of the pack are set, then the [game cases](testcases/TC_komp_souls101.md), A1 to A4 first: if the charge does not survive a save, the design falls. Queue for the game: after 0.4.2, combat and camera.
- [x] Russian names in English Full: in the candidate, [bug 253](bugs/253_komp_class_name.md).

KNOWLEDGE: how gems keep a soul, the font files of the translation and the rule of UE4SS for a removed mod are in the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) and in `researches/NEW_soul_gems.md` of the branch. EXP-0730. Tools komp_exe_refs.py, komp_extra_users.py, komp_souls101.py and komp042_stage.py carry their usage in the first lines, the row in HOUSE_RULES_REFERENCE.md is not committed, that file holds older edits.

## 22 December 2026 · handover · build pack 0.4.2

[OWNER] 22 December 2026 18:59 Minsk · «Коардинируй релиз 0.4.2», said to the session c7a433, the coordinator.

[OWNER] The orders in force: 15:45 «Сейчас важно доделать по сборке 0.4.2 дела» · 16:00 «Режим строгого ревью для сборки 0.4.2», one independent reviewer once for the whole batch · 17:21 «в 0.4.2 сср не берем» · 18:32 «Я давно ответил, что да, войдут.» · «И яд и ползунки», the contents are decided, do not ask again.

**Where it stands.** [Epic 169](../OblivionRemastered/plans/169_EPIC_komp042.md), rows A to H. **Candidate cd5a8feb0185** in `.work/komp042/_work/full12`, private branch 0.4.2 at 47f3d42, public at 958f6c3. All offline tests passed. The rows of the epic were seen in the game: A to E [RU](testcases/reports/2026-12-22_komp042_game.md), [EN](testcases/reports/2026-12-22_komp042_game_en.md), [second round](testcases/reports/2026-12-22_komp042_round2.md), poison and sliders [first run](testcases/reports/2026-12-22_komp042_options_game.md) and [second run](testcases/reports/2026-12-22_komp042_levels_game.md). The contents are complete, nothing more goes in. **Next: 4, 7, then 6.**

- [x] **1. The look of the Chameleon.** [OWNER] 22 December 2026 19:01 Minsk · «Хамелион Вид 1 одобрен и принят» · «Это будет версия мода 1.0.0». In the candidate.
- [x] **2. The sign ∞ and the sliders under quality levels.** [Bug 257](bugs/257_komp_slider_after_preset.md) and the sign for both languages, KrinikOblivionGraphics build 9, passed in the game. [OWNER] on the sign, 19:23 «Меньше символ бесконечности» · «С равными петлями слева справа» · 19:24 «Во, хорошо» · «Вот сейчас хорошо стоит»: Roboto Bold, 1.2 of the size. A level moves the sliders of its group, his question about it and the answer are in the bug.
- [x] **3. The run of 711e5202f989** ended on 22 December at 19:13, [report](testcases/reports/2026-12-22_komp042_options_game.md), [cases](testcases/TC_komp042_options.md). Everything passed but two: G5 in English, the sign ∞ is not drawn at all, and G7, [bug 257](bugs/257_komp_slider_after_preset.md). Not run: G8 in English. The development build d88877e75c2e is back, 678 files equal, the lock is free. Keep `.work/komp042/_work/runs/o1` and `o3` for these two.
- [ ] **4. Delivery,** [plan 172](../OblivionRemastered/plans/172_epic169_3_delivery.md), section «State and ready commands». The package `.work/ft_042_delivery/c08` belongs to the old candidate 711e5202f989: first notes.py with the ledger of `.work/komp042` (branch feature/042-fonts), then `komp042_stage.py` twice with the pack folder of full12 into a new folder, then put that folder into `run.sh` and start `queue.sh` for D1 and D2. The launcher refuses while any Oblivion runs, the queue takes the lock itself. Then D3 to D10. Nothing of the delivery has run yet.
- [x] **5. The candidate** cd5a8feb0185 is built and tested, the earlier folders are deleted. Only if one more is needed: The builder reads the two committed HEADs, uncommitted edits are left out without a word. Order: changed mod code gets its number first (`plan` and `save` of tools/pack041/mod_versions.py over mod_builds.json, then test_mod_versions.py), commit both trees, then from `.work/komp042` with Git Bash, TEMP and TMP on `.work/tmp` and the Visual Studio Installer folder in PATH: `python -B -X utf8 -u tools/pack042/build.py ../komp041/_work/full05/Krinik_Oblivion_Mod_Pack_0_4_1 D:/Games/Oblivion/Oblivion_Remastered _work/<name>` (about 2.5 minutes, one UAssetGUI at a time). Tests: test_build.py with PACK041 and PACK042, test_fonts.py with BEFORE042 on full04, test_options.py with BASE on full04 and PACK on a fresh trial (`python tools/pack042/options.py <full04 pack folder> <game root> <new folder>`, one minute, the old trial is deleted), pack041/test_mod_versions.py. Into the game: `python .work/komp042/_work/game/put_candidate.py <name>`, then komp_switch.ps1. The traps are in [REMOTE.md](testcases/tools/komp-scene/REMOTE.md), end of «Guarded run of a pack candidate».
- [ ] **6. One strict independent review** of the batch: epic, exact diff of both branches against 3708771 and 1f25007 and the 0.4.1 tags, entry points, reports. The authors do not review.
- [ ] **Gallery of the README, a standing wish.** [OWNER] 22 December 2026 19:06 Minsk, about the frames of the run: «Кадры красивые. Очень надеюсь, что ты будешь постепенно наполнять нашу галерею в Readme GitHub красивыми кадрами». In every game run take a few 4K views without HUD, show them to him on one page, only the frames he picks go to the README. [OWNER] 19:07 «И в релизноутсах кадры и гифки, которые показывают значимые красивые изменения в сборке»: every release note shows its visible changes with frames and short GIFs. First candidate: Market District at night, `coc ICMarketDistrict01`, hour 23, clear weather.
- [ ] **7. Texts and frames.** Free, only the list of mods was begun. Notes in two languages: feature/042-notes of the public repository, the owner has not read them. `.work/ft_042_notes_modlist.py <repository> <notes.py>` is to write the new list (126 mods become 124) into mods.json and the README. It still stops on README rows with a suffix «· только с русским текстом» or a link without the last slash, nothing was written. Merge a4d7d2d, 145ab44 and c849fca of feature/042-fonts with them. **State on 22 December 18:51, asked by the owner «Релиз ноутсы написали? Скриншотов и гифок наделали? Обновили мануал? Ридми?»:** the notes are a draft, the README does not name 0.4.2, the guide is still the one of 0.4.0, there is no release screenshot and no GIF, only nine comparison frames of the Chameleon. All four are to be made: README, guide, credits, GIFs. Beautiful 4K frames without HUD for one page, [OWNER] 16:25 «кадры красивые, можно было бы для релиз ноутсов набрать» · «или даже для РИДМИ страницы».
- [ ] **8. Publication on his separate word,** with komp042_base.py right before it. Then the trees komp041 and komp042 go.
- [ ] **His answers still open:** the push of the branches 0.4.2, 9 commits in the public repository and 4 in the private one. Auto mode refused the first three public ones at 18:42 as a possible leak and named no detail, the coordinator looked them through at 18:54 and found only code of our mods and nothing personal. Asked in the chat at 18:56 and 19:09, no answer. A push is a call of its own: `git -C <folder> push origin <branch>`; the reply in issue 4 ([draft](bugs/205_komp_load_1509.md)); the two translations ([sheet](../OblivionRemastered/researches/KrinikOblivionRussianLocalisation/SkillDescriptions.md)). From the coordinator: films of the bow's trail on the water before 0.4.2, our combat module instead of the three approved mods, who takes the Russian voices with lip sync.
- [ ] Issues at the release: 2 closes, 4 closes if the hero of the player has a Russian name, 5 waits in [the voice idea](ideas/oblivion/russian-voice-coverage.md).
- [ ] The way back to the owner's development build: d88877e75c2e, 678 files, `komp_restore.py` with `.work/komp042/_work/dev_backup/installation.json` from Full RU 0.4.2, then `game/check_installed.ps1`. A folder `Krinik_Oblivion_Mod_Pack_0_4_2` stays in the game root for the switch.

KNOWLEDGE (22 December, 18:50): text language key, class page command and autosaves in the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md); what effects do to the materials of creatures and why Lua garbage collection gives the spikes in the [engine notebook](../OblivionRemastered/researches/132_instances.md) and the second-round report; traps of the stand in REMOTE.md; the rule about the remote in HOUSE_RULES 48c. Earlier today: the dissolves under the Chameleon (EXP-0727), how a save is matched to its list (EXP-0725), the builder on the [internal map](PROJECT_ARCHITECTURE_INTERNAL_MAP.md).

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
