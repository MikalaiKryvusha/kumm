# KUMM — Current Status

## 22 December 2026 · 22:04 Minsk · three agents on 0.5.0, priorities of the owner

[OWNER] 22 December 2026 22:02 Minsk · «ТЫ ГЛАВНЫЙ АГЕНТ - КОАРДИНАТОР» · «Вас будет трое агентов. Два тебе в помощь по фичам. Ты ведешь архидектуру и приоритеты». 22:04 · «сейчас будет важно - руссская озвучка - тесты камней душ, боевых модов - SSR доделать, если его возможно доделать».

**State at 23:17.** Four windows work, the board shows them. The coordinator's chat is at 80 % and closes at its next cut, the works go on without it.

| Priority | Work | Seat | State |
|---|---|---|---|
| 1 | Russian voices | voices, eae4e8 | The talk with the Emperor is put together with voices and lips from the pack of GarikGrea, without his installer. It waits for the game. Nikolai: «Я буду слушать короля и смотреть на губы. Фразы не скипай». **Preliminary decision,** [OWNER] 23:18 Minsk to the seat voices · «1 Новая озвучка заменяет старую, такой вариант пока предварительно.»: the pack replaces SynthVoiceRu through the ordinary update of the launcher. He decides after the Emperor and named 0.4.3 himself without fixing it. By the files 358 lines stay English instead of 43,629, our compressed lips take 28 % of the author's size. Not run in the game yet |
| 1 | English speech in the Russian edition, [bug 273](bugs/273_komp_ru_alt_voice.md) | voices | Step one, 236 people, is committed (f3660f9). Step two, seven names and two rewards, is written, its commit was refused by the automatic check and waits for Nikolai's word in that window |
| 2 | Souls, then combat | runs, 8e85e7, its chat is at 81 %, a fresh window takes over | **Souls are in `0.5.0` since 23:28** (88118a2 private, cd45163 public), the plugin built from the merge equals the tested one. Next there: the owner's rule of 23:15, a gem is spent and worn by what was taken out of it, verbatim at the top of [plan 101](../OblivionRemastered/plans/101_smart_soul_gems.md). Combat: build 2 doubles a head hit exactly, in 5 of 23 shots the damage leaves one frame earlier. Way on: `plans/NEW_combat_mods.md` of `feature/combat-mods`, f92e513. Difficulty not started |
| 3 | Reflections on water, [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) | ssr_marks, fb0b67, all of it since 23:16 | [Run far1](testcases/reports/2026-12-22_ssrfar267.md): the far forest is back below a held bow. Flicker repaired on the stand (a1993da), not seen in the game. Open: ghost of a moving bow, third person, cost 1.0 ms |
| later | Camera on the wheel, ready for its run · difficulty | ssr_marks · free | |

**Order of the game:** combat until 23:39, the Emperor, `python -B -X utf8 .work/ssr267/go_far.py far2 quick steady smooth`, `go_far.py third1 record`, the marks, the camera.

**The installation holds a trial catalogue of the voices, 2997bf217660,** 681 files, the menu reads 0.4.2. The seat voices puts the published 7c3aec8f4fc7 back, Nikolai plays on it. Check it before the day ends.

- [ ] **The game crashed at 23:27:50 in the talk with M'aiq,** 139 s after the start, read of address 8, report `UECC-Windows-26D9955C…`. Pack 0.4.2 with the repaired Bashed Patch, no new voices and no lips yet: the files `KOMP_TEST_*` were copied two seconds later. The last actions were of the remote, close the talk menu, then `prid` 0.3 s later, before that DisableMovement on the person. Cause not proven, the seat voices does not repeat that chain. An earlier version of this line and the coordinator's message to Nikolai blamed the trial voices, that was wrong.
- [x] **The repair of the English voices is heard in the game,** M'aiq answered in Russian at 23:27, the recording fits the Russian file. The scene with the Emperor runs since 23:29 with voices and lips. The seat puts 7c3aec8f4fc7 back afterwards.
- [ ] **Merges into 0.5.0** wait for reports: `feature/voices` next. Every branch still open takes `0.5.0` once more. The coordinator merges, or the next one ([constitution](TEAM_CONSTITUTION.md), section 5). `feature/ssr-marks` needs `KrinikHeroMarks.lua` in the build step, without the file the whole effect repair fails.
- [ ] **Questions to Nikolai:** the sentence «not more than twice» about the difficulty slider in the README of 0.4.2, asked at 22:29, no answer · the version of the voice repair, a quick 0.4.3 or 0.5.0, ask when it was heard in the game · may the hero lose his own reflection in the water, he gets frames of case G14.

- [x] **`main` is the trunk, version branches grow from it.** [OWNER] 22:04 «у нас должен быть MAIN», the rule stands in the [constitution](TEAM_CONSTITUTION.md), section 5. The private repository got its `main` at the released 0.4.2 and shows it by default. `0.5.0` took `main` in both repositories, ebe01fb and 9fb03eb, so HideUI, SlowMotion, the final graphics sliders and the steps of pack042 are in it now. The 49 cases that need built packs were skipped, the first build of 0.5.0 has to run them. The old branch `master` of the private repository lies completely inside `main`.
- [x] The site with the voices answers again since 22:10, the seat voices continues the download, about 3.1 GB.

## 22 December 2026 · 22:00 Minsk · resume here · pack 0.4.2 is released, on with 0.5.0

[OWNER] 22 December 2026 20:45 Minsk · «ты главный агент, в помощь в фоне будет работать ещё несколько» · 21:26 «Релиз делаем» · 21:58 «и пора закрывать чат, в новом чате продолжим разрабатывать сборку».

- [x] **[Pack 0.4.2](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.2) is public since 21:45**, candidate 7c3aec8f4fc7, tag and public main 9e403f5, private 0.4.2 at c897366. [Final report](testcases/reports/2026-12-22_komp042_final.md). Issues 2 and 6 closed.
- [x] **The owner's game holds the published 0.4.2 since 22:14.** [OWNER] 22:11 «и мне 0.4.2 поставьте. чего у меня 0.4.1 написано». Full RU 7c3aec8f4fc7, 681 files equal, the main menu reads 0.4.2 (seen at 22:16). The development build d88877e75c2e is not needed any more, its 15 replaced files wait in `.work/install042/dev_backup`. The remote KompScene stays beside the pack.
- [ ] **Issue 4** waits for the player's answer to the owner's reply. A Russian hero name and a loading save close it, [bug 205](bugs/205_komp_load_1509.md).
- [x] **Metadata of the issues.** [OWNER] 21:58 «было бы хорошо еще мету заполнять в багах». Labels, assignee and the milestone Mod Pack 0.4.2 are set on issues 2, 4 and 6, labels and assignee on 3 and 5. The rule is in HOUSE_RULES.md. **Issue 5, the Russian voices, has no milestone:** the version is his decision.
- [ ] **Gallery of the README.** Frames without the interface come from Delete, `testcases/tools/komp-hideui/gallery.py`. His rule of 21:25: wide open space, a street at an angle, from afar, [checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска). Good so far: Market District at night, `rel14/market0.webp` with the moon, and `hide1/d1.webp`, statue and crates by day, 1920 wide. Shoot the lake from his save, more of the Market District, then the page `gallery042.py`. He picks.
- [ ] **README line «Difficulty Slider Fixed»** promises at most a factor of two. The plugin sets only fDifficultyDamageMultiplier, a measurement of 15 December gave 3.5 between two steps, [bug 191](bugs/191_komp_damage_scale.md). [OWNER] 21:45 to the other window: «чужие моды исправления переключателя сложности убираем, останется наш мод». The mod leaves with 0.5.0, whether the line changes before that is his answer.
- [ ] **The first build of 0.5.0 gets its own composer** `tools/pack050/build.py` from the published 0.4.2, it does not exist yet. Decided on 22 December 22:30: its check compares EVERY added or changed file with the bytes its step produced from the sources, not a selection. The check of pack042 accepted swapped language tables, an emptied Lua module, a wrong DLL and lines missing in mods.txt. These four become its broken test packs. Reset can lose one own slider number. Both in [bug 272](bugs/272_DONE_komp_slider_defaults.md).
- Deleted after the publication: candidates full04 to full15, the stages c08 to c15b, the switch backups. Kept: runs with frames and logs, `dev14_before` and `back15`, the worktrees komp041 and komp042, and `Krinik_Oblivion_Mod_Pack_0_4_2` in the game root, so the launcher can switch to 0.4.2 at once.
- [ ] Bug 264, a creature vanishing once under Soul Trap, was not reproduced with all our mods, [bug](bugs/264_komp_soul_trap_vanish.md).

KNOWLEDGE: layers of the interface and saved settings on the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), EXP-0736 to 0738 and EXP-0741.

## 22 December 2026 · 18:08 · several agents work at the same time

[OWNER] 22 December 2026 18:07 Minsk · «я поднимать буду еще агентов в помощь, найдешь их, напишешь им сообщения, работайте совместно, делите работу, создавайте фича ветки».

- [ ] **A new helper starts here:** read [TEAM_CONSTITUTION.md](TEAM_CONSTITUTION.md) in full, look at the board with `node tools/team-board.mjs show`, pick a free work in [plan 173](../OblivionRemastered/plans/173_team050.md) and write to the coordinator, the seat `coordinator` on the board.

### Open works of 0.5.0, handed over by the coordinator


- **Order of the owner** (18:46, [constitution](TEAM_CONSTITUTION.md), section 5): every seat judges its own work, the branch is merged, who merged judges the upstream branch, one chief tests everything together.
- [ ] **Three works of 0.5.0 wait for one game window after 0.4.2.** Each command takes its own lock, starts the game, runs its cases and cleans up. In this order, from KUMM:
  1. Souls, two games: `python -X utf8 testcases/tools/komp-souls/souls.py go s2 .work/ft_soul_gems/_work/dll`. A3, the charge after a restart, decides about the design.
  2. Combat, one game: `python -X utf8 testcases/tools/komp-combat/run.py go c1 .work/combat_src/run1`.
  3. Difficulty, one game: `python -X utf8 testcases/tools/komp-difficulty/run.py go d1 .work/ft_difficulty_scale`. It stays open for the menu, end with `run.py stop d1 .work/ft_difficulty_scale`.
  When a case fails the game stays open and the lock stays taken: look, then the runner's own `stop`.
  **State on 22 December 23:05, seat runs:** souls passed A1 to A4, the spill and C1, [report](testcases/reports/2026-12-22_komp_souls101_game2.md), the branch goes to the coordinator for the merge. **Next for souls, the owner's rule of 23:15:** a gem is spent and worn by what is taken out of it, its charge is shown in the recharge window, a worn out gem breaks, top of [plan 101](../OblivionRemastered/plans/101_smart_soul_gems.md) in `feature/soul-gems`. Combat build 1 did not recognise head shots, [report](testcases/reports/2026-12-22_komp_combat_c1.md), build 2 doubles a head shot exactly, but misses about one in five because the damage comes a frame earlier, [run c2](testcases/reports/2026-12-22_komp_combat_c2.md). The next step is written in `plans/NEW_combat_mods.md` of `feature/combat-mods`, «Open after run c2». `begin_c2.sh` in `.work/combat_src` starts the game with the modules, take a new run name. Difficulty waits, nothing of it has been in the game.
- [ ] **Difficulty**, module KrinikOblivionDifficultySettings, branch `feature/difficulty-scale`, folder `.work/ft_difficulty_scale`. One slider −100 to 100, module, menu of both languages and build step are there, the step takes the foreign «Difficulty Slider Fixed» out of Full. Proven on the damage code of the game, never in the game. [Bug 191](bugs/191_komp_damage_scale.md), [cases](testcases/TC_komp_difficulty191.md).
- [ ] **Russian voices with lip sync, the FIRST work after the release of 0.4.2.** [OWNER] 22 December 2026 20:59 Minsk · «Так же важно с русской озвучкой разобраться. После релиза 0.4.2 - будет первым приоритетом попробовать ту озвучку с Плейграундн». Nikolai wants to see the talk with the Emperor in the prison with it and with ours. [Notes](ideas/oblivion/russian-voice-coverage.md). The seat `souls` runs the rest of the download in `.work/voice_lipsync` since 20:59, see `download.log`. If it stops, go on with `python -I -X utf8 get.py <id> <name> <sha256 or -> files` for the rest of `want.txt`, one at a time, it continues a partial file.
- [ ] **Water reflections:** the picture first, top of [plan 143](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md).
- [ ] **Unanswered questions to Nikolai:** the line of the README about difficulty, now or with 0.5.0 · the version for the Russian voices, issue 5 · film the trail of the bow · does our combat module replace the three approved mods.

KNOWLEDGE (22 December, 18:50): the difficulty tables and the formula are in [bug 191](bugs/191_komp_damage_scale.md), the soul capture event in [plan 101](../OblivionRemastered/plans/101_smart_soul_gems.md), the camera lengths and the lessons of Conan in [plan 139](../OblivionRemastered/plans/139_EPIC_komp050.md), the voice pack in the notes above. EXP-0729 and EXP-0732.

### Handover of the seat camera, session 376fc5, 18:56

[OWNER] 22 December 2026 18:55 Minsk · «Закрывай свой чат». The works below are free.

- [ ] **Camera distance on the wheel, first run in the game.** The module is written and passes its check without the game, it has never run in the game and nothing loads it yet. Everything is ready as commands: branch `feature/camera-wheel` of the pack, `plans/NEW_camera_wheel.md`, section «Next step, ready to run» (pushed, 527bb8f). The module lies in the branch of the same name of the public repository, be1d774, only on this disk in `.work/ft_camera_wheel/github`. Keep `.work/ft_camera_wheel` and `.work/camera_recon` until it is merged. The way was found in the first look, [report](testcases/reports/2026-12-22_camera_wheel_look.md). The owner turns the wheel himself and picks the ends, the step and the speed before the merge.

KNOWLEDGE: how the native effect component keeps its material data and what the collector costs are in the [engine notebook](../OblivionRemastered/researches/132_instances.md), 22 December 18:22, and EXP-0731. How the camera states hold their lengths and which event sees the wheel is in `researches/NEW_camera_wheel.md` of the camera branch, its place on the game map comes with the merge.

### Handover of the seat runs, session 0dd33602, closed 22 December 23:35

[OWNER] 22 December 2026 23:28 Minsk · «Закрывай твой чат.» The works below are free. The game, the lock and the installation hold nothing of mine.

- [x] **Souls in gems,** `feature/soul-gems` 703fd58 and b72c3f9: all smoke cases passed in the game, handed to the coordinator for the merge at 23:27.
- [ ] **Souls, next: a gem is worn by what is taken out of it.** Top of plan 101 of that branch, his words and examples stand there. First step: find where the save keeps a second number for a gem. **Question to him, asked at 23:27 and not answered:** does the wear hold at the altar of enchanting and for Azura's Star. My advice: altar yes, the star stays reusable.
- [ ] **Combat, `feature/combat-mods`: build 2 is late on one head shot in five.** First step: a build that logs EVERY call of `onArrowSent` with shooter, flags, arrow and return address, then twenty arrows, `.work/combat_src/order.py` shows the order (put the new run name into it). Details in `plans/NEW_combat_mods.md`, «Open after run c2». After that C2, C3 and C5 (hidden: more than 400 units or Sneak 100), C14 with a picture of an arrow in a HEAD, C15 and C16 against `stand.py off`.
- [ ] His words for the arrows, 22:32: they stay stuck in the head and get into the enemy's inventory as in the game. 22:47: the headshots are entirely our own mod. 23:24: «Ты низко берешь», aim 8 to 10 above the bone.
- [ ] **Not answered by him:** do the numbers of Better Sneak and SpellSneak become our own too.
- [ ] **Difficulty** has not been in the game. Aim, view and timing of the stand are corrected, its runner uses them.

KNOWLEDGE: arrows, bones and the time of an arrow in a head in the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · view, crouching and timing of the stand in [REMOTE.md](testcases/tools/komp-scene/REMOTE.md) · who is the coordinator in the [constitution](TEAM_CONSTITUTION.md), section 9 · EXP-0747.

### Handover of the seat souls, session e61fadc1, 21:50

[OWNER] 22 December 2026 21:49 Minsk · «пора чат закрывать». The [previous section of this seat](PROJECT_HISTORY.md#22-december-2026--handover-of-the-seat-souls-1849) lies in the history. Souls, combat and difficulty are free. Their branches are pushed in both Oblivion repositories, none is ready for the merge before its game run. No game, no lock and no file of mine is left in the installation.

- [ ] **The game is free since the release of 0.4.2 at 21:45, the coordinator gave the window at 21:49.** Start with the list «Three works of 0.5.0» above, souls first: A3, the charge after a restart, decides about the design. Difficulty stays open after its damage cases for a look at the slider.
- [ ] **Russian voices, the owner's first priority after the release.** The download runs only while the window of this chat is open, at most until about 23:25. Look at the end of `.work/voice_lipsync/download.log` and go on with `get.py` for the rest of `want.txt`, it continues a partial file. The installer is encrypted, the [notes](ideas/oblivion/russian-voice-coverage.md) name the two ways left. The pack takes 34 GB on the player's disk.
- [x] **Shape of the difficulty scale:** every 50 marks double the damage, 2 at 50, 4 at 100. He saw the chart and the table with the other way and answered at 21:49 «да, суппер». [Bug 191](bugs/191_komp_damage_scale.md).
- [ ] **Growth of the world by the same slider**, 100 at −100, 80 in the middle, 60 at 100: plan 132 in `feature/difficulty-scale`, belongs to the creature generator.
- [ ] **Texts of 0.5.0:** the chart in both languages, `docs/releases/images_0_5_0` of the public branch, [bug 191](bugs/191_komp_damage_scale.md) lists the places. The line of the README about «Difficulty Slider Fixed» promises what our measurement contradicts, the coordinator takes it to Nikolai.
- [ ] [Bug 264](bugs/264_komp_soul_trap_vanish.md), the rat: seen once, not reproduced. Sheep faint, the cause is open too.

KNOWLEDGE: the charge of a soul, gems born with a soul and the effect form in the [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · how to aim, record and choose targets in [REMOTE.md](testcases/tools/komp-scene/REMOTE.md) · EXP-0739, EXP-0740.

## 22 December 2026 · 17:25 · parked, free since the release of 0.4.2 · SSR, the reflection under the bow works in the game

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
