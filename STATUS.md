# KUMM — Current Status

## 31 December 2026 · Start here after coordinator 53

[OWNER] 31 December 2026, 09:44 Minsk · «Ты новый ведущий разработчик и координатор KOMP. Продолжаем делать версию 0.6.0 и готовить её к релизу.» [His words of the day](PROJECT_HISTORY.md#31-december-2026--coordinators-52-and-53). The Codex of coord52 stands still until 6 January 09:43. One coordinator, no other seat. Preparation only: no publication, no answer to players, no tag, no merge to main of the two pack repositories without his word. Aim: 31 December or 1 January.

1. **Installed is the trial build named in the verdict of [the shift report](testcases/reports/2026-12-31_coord53.md#verdict),** Full RU SynthVoiceRu, lease free. d20 stays the recovery point, D20 in trial.sh, `trial.sh start RUN FROM TO` switches from what is installed.
2. ✅ M33, the ten starting gates, and ✅ M31, KrinikOblivionAI, are written, proven offline and seen in the game. What is left of them for the candidate stands in [the plan](testcases/TC_komp060_release.md#release-decision).
3. **Next: M32, KrinikOblivionDaedraEncounters.** [The design in four steps](testcases/reports/2026-12-31_coord53.md#the-design-of-m32-no-code-yet), the files are tools/pack050/wild21_crisis.py, wild21_stage.cpp and wild21_stage.lua of the private pack. Its row goes beside gates_update.py and ai_update.py, `.work/coord53/build_trial.py NAME gates_update ai_update …` composes on d20.
4. Then one candidate with all three, its look for M31 and M33, PERF against 0.5.0 and PAGE. Chosen new pictures: the lighthouse and the chapel, Traces of the report. The roster, the guide and owners.json still name Nexus 2228 and 309.
5. **Sources.** Private worktree .work/ft_060_d16 at d2bc804, pushed to the branch 0.6.0: the gates, the totem and the animals are commits now. What the section below says of 13 staged and seven unstaged files is over, its patches are not applied again. Player watch from 2026-12-28T21:00:00+03:00.

KNOWLEDGE: EXP-0953, EXP-0954, [the animals](researches/oblivion/krinik_ai.md), [the gates](researches/oblivion/krinik_gates.md), first lines of the [routes](games/OblivionRemastered/ROUTES.md).

## 31 December 2026 · Start here after coordinator 51

[OWNER] 30 December 22:25:35 Minsk · «Закрывай чат, сейчас». This supersedes the timed close below. No relay, no active seat. [Two equal coordinators, one reviewer of each run](TEAM_CONSTITUTION.md#one-owner-per-observation). [Release timing](PROJECT_HISTORY.md#release-1-january). No publication, replies to players, tags, merges to pack main or network changes. Restart player watch from 2026-12-28T21:00:00+03:00 and check the phone pages at entry.

1. D20 Full RU SynthVoiceRu restored 22:26:47 Minsk. Verified 901 hashes, both receipts a4b65ad4c3a1, settings 51/7 and free lease. D24 exited normally with 64 originals restored. No automatic successor. [Run and recovery](testcases/reports/2026-12-30_coord51.md).
2. **First fix the ten starting sites.** [332](bugs/332_komp_gate_reopening.md). D23 reopened 18884F with visible fire, real entry and return. D24 fixed the MQ03 count 10 → 9 → 10 in game, but 188742 was broken at the successful return, op048. Keep the 80 independent markers on the proven path. Inspect the extra 014F01 parent link and real enabled/reset events, never switch the common ancestor. No force-close. Start with GATE_START, GATE_SEEDED, .work/coord51/approach.play, GATE_SEEDED_ENTRY and .work/coord51/seed_return.play. Update issue 33 after checking its full thread. Preserve [333](bugs/333_komp_shutdown_cell.md). D22, d23 and d24 exited normally.
3. Keep .work/ft_060_d16 private HEAD f55c666, its 13 staged files AND seven unstaged changes, local art/screenshots/0.6.0/gate_return_4k.webp, github at 7cef409 with three guide edits. Private changes are local. .work/coord51/private_all.patch covers tracked sources against f55c666, private_delta.patch only the unstaged layer. Never apply both. Original d20/d21 and d22–24 with their receipt pairs, settings and backups stay. D24 f39f061c, d23 6ba2c5ef, d22 e6780046. D25 or later for a new build. Totem media debt paid by f55c666, raid retry passed. [Gameplay coordinator](testcases/reports/2026-12-30_coord063.md) owns the AI and Daedra designs. Continue those, matched performance, changed delivery checks and bilingual page as below. Preserve unrelated work.

KNOWLEDGE: [story isolation](researches/oblivion/krinik_gates.md#story-isolation), [trial PowerShell fix](testcases/GAME_AUTOMATION.md), [d24 limitation](testcases/reports/2026-12-30_coord51.md#d24-starting-site). No outstanding knowledge hook at close. Shared test ledger snapshot .work/coord51/debt.txt lists 1288 entries. Retain all, no blanket waiver. Reconcile against current session runs and recheck changed game scripts using cs_compile.py and the protected route.

⚠️ Срочное закрытие 30 декабря 2026 года в 22:25 по Минску. При первом /end-chat-soft выполнить оставшиеся проверки, независимый разбор, сокращение документов, сверку README, проверку витрины и уборку.

Исправленное утверждение. Оба координатора равноправны. Повторное открытие проверено для обычной точки, на стартовой точке остались руины. Вопрос о сюжетных вратах разобран по связям и стадиям, полное прохождение не проверено.

## Earlier instructions · Coordinator 50 to 51, superseded by the section above

**Soft close at 22:26:23 Minsk, 30 December.** [OWNER] 22:16:23 Minsk · «Через 10 минут начинай мягкое закрытие чата и передачу дел на завтра. Завтра продолжим.» No successor. D23 passed reopening, entry and return. D24 checks MQ03 initial accounting on a disposable save.

**21:40 Minsk · Coord063 handed the stand to coord51 after recovery.** [OWNER] 21:39 Minsk via coord063 · «Передай по вратам кодексу. Пусть сегодня исправит и тестирует исправление». For this new test only coord51 owns the game, selection, report and recovery. No other session runs the route. D22 is the gate and raid trial from d20. Reserve the combined candidate for a later number. [Release timing](PROJECT_HISTORY.md#release-1-january).

**21:33 Minsk · [One owner per observation](TEAM_CONSTITUTION.md#one-owner-per-observation).** Coord063 owns the run, its logs, media selection, recovery and gameplay report. Coord51 owns exit diagnosis, gate and goblin code, integration, issues and release materials. Use the gameplay coordinator's [verdict and selected file](testcases/reports/2026-12-30_coord063.md) directly. Do not repeat the run review.

**21:23 Minsk · Coord51 accepted.** Coord063 retains the game and recovery. [D21 early and late visits](testcases/reports/2026-12-30_coord51.md#gate) reproduced [the empty portal](bugs/332_komp_gate_reopening.md) despite the Open action. Do not use d21 as the release candidate. Keep the AI and Daedra implementations and combined d22 on tomorrow's list. No successor tonight.

**Launched at 21:16 Minsk.** Coord51 844e307c-f5c4-4156-a5b8-e76378ef4e5b is the one authorized successor. RemoteLLM confirmed gpt-6.3-astra, xhigh and full-access. [OWNER] 21:16 Minsk · «Не максимальный, а очень высокий!!!» Use «Очень высокий» for xhigh. The launch settings already matched. [Handover](testcases/reports/2026-12-30_coord50.md#handover).

**Coord51 is the final worker today. No successor for either seat.** [OWNER] 30 December 2026, 21:14 Minsk · «Поднимай нового Кодекс координатора, передавай ему дела. Он будет на сегодня финальным работником. Остальное продолжаем завтра.» This supersedes [the earlier stop at coord50](PROJECT_HISTORY.md#30-december-2026--coordinator-50). The 90/94 instruction concerned coord50 only. Do not start coord52 or additional chats. Keep the remaining queue for 31 December. No publication, tags, merges to pack main, player reply or network change. Launcher 0.6.0 and pack 0.5.0 are public.

0. Accept the primary shift and send one line to coord50 f3194713-6a7b-41ef-9abf-c8de71175b7b. Join coord51 [komp_integration] in main. Contact coord063 immediately. He knows the handoff. Restart player watch from 2026-12-28T21:00:00+03:00 and check the phone pages. Finish today's active trial and integration work with him. Confirm restoration and leave the outstanding work for tomorrow. Follow the [shift procedure](AGENT_GUIDE.md#the-coordinators-shift) except for automatic succession.

1. **Check with the gameplay coordinator first.** [Coord063](testcases/reports/2026-12-30_coord063.md) ea54b8b6-45f4-4095-add6-04fd6bcbffb2 owns the game, stand and recovery. Second d21 run d21rugate63b began 21:11:10 Minsk, lease kumm-pack15 to 22:41:04. Check the actual desk limit and his latest report. Do not start a parallel game, installation or heavy task. [Screen until 7 January](PROJECT_HISTORY.md#screen-until-7-january). First run d21rugate63a reached the burning gate. Another move during a load was refused. Coord063 closed the still running game and recovered it. No game crash. [Settings comparison and safety copies](testcases/reports/2026-12-30_coord50.md#d21-stand).
2. **[Current order](PROJECT_HISTORY.md#own-gates-daedra-animals)** and [release decisions](testcases/TC_komp060_release.md#release-decision). D21 is a trial with KrinikOblivionGates and the [totem fix](bugs/331_komp_totem_return.md). Verify initial and repeat opening with a usable portal on the first successful visit. No forced closure. Check a stolen totem stays at the enemy lair until an actual party retrieves and returns it. [Compiler and comparison](testcases/reports/2026-12-30_coord50.md#gate-compiler). Coord063 has the AI and Daedra work below. No Nexus 4040, 2228 or 309 content in the new candidate. NPCManager alone manages encounter lists.
3. **Sources.** .work/ft_060_d16 and github on feature/060-integration. Remote 0.6.0 tips d0bbaf6 and 7cef409. Keep 13 staged files in the private worktree and three unstaged guide source changes in github. Verified fallback patches .work/coord50/private_50.patch and guide_50.patch match those tips. Do not apply twice. Resolve the media debt below with real footage. Keep original d20 db5d9137, d21 5e7552ac, .work/coord50/gates_trial, both receipt pairs, the kept settings and coord063's backups. [Exact inputs and retained material](PROJECT_HISTORY.md#30-december-2026--coordinator-50). Keep D above 120 GiB and more than 122 before Play.
4. **D22.** Add coord063's outputs to d20 alongside the feature returned by tools/pack050/gates_update.py register on build.__globals__. See test_gates_update.py and testcases/tools/komp_gates50.py. Reconcile all eight variants, full language tables, unchanged Fixed, real script references and current launcher delivery. Use `python -B -I -X utf8 testcases/tools/komp_evidence.py status .work/komp051/d21` with the actual candidate. Thirteen profile keys changed through text containers. Keep d20 observations labeled. Retest the affected inputs. Preserve deferred English issue 49 and the owner's [uninstall decision](PROJECT_HISTORY.md#after-uninstall).
5. **Before release** confirm the four mechanics, matched 0.5.0 performance pair on the final candidate and the [bilingual page](testcases/reports/2026-12-30_coord50.md#release-media-and-tables). Rebind the comparison to fresh receipts and check the seed and position before each save. The release page has 29 missing placements. Regenerate the guide, badges and .work/coord50/media/README-at-release.patch after updating the roster. Both language buttons and downloads must be tested. No publication without KRINIK. Restart the background player watch from 2026-12-28T21:00:00+03:00 and check the phone pages at the next authorized shift.

KNOWLEDGE: EXP-0951 and EXP-0952, [gate controls](researches/oblivion/krinik_gates.md), [run report](testcases/reports/2026-12-30_coord50.md), [routes](games/OblivionRemastered/ROUTES.md). Shared code ledger at 21:12 showed 1,286 entries including already exercised scripts and a moved compiler file. No blanket waiver. Verify the unresolved live cases. Preserve uncommitted filming, rules and review-43 work. [Earlier handover and retained controls](PROJECT_HISTORY.md#29-december-2026--after-coordinator-43--full-060).

### Stand, animals and daedra · coord062 to coord063 · 20:29

**Picture owed, media gate:** private d0bbaf6afa4abb8cebbcc98148901b76b07ff151 «process stolen totem locations before home placement», by coord50. Film the stolen totem in the enemy lair and its way home in the first run of the new build, then close it with a commit that says `Media-for: d0bbaf6afa4abb8cebbcc98148901b76b07ff151 <file>`.

**The day of coord063 is over, the seat [gameplay] is free for tomorrow.** [His decision of 21:31](PROJECT_HISTORY.md#release-1-january): 0.6.0 goes out with all four works of ours, aim 31 December, reserve 1 January. **One matter, one pair of eyes,** [his word of 21:33](PROJECT_HISTORY.md#one-pair-of-eyes): the seat of the stand runs the game, looks at its pictures and says the verdict, the seat of the build takes that line and looks at nothing again. Coord51 holds the code of the gates and goblins, the build, the page and the crash of 21:31:30, and since 21:39 the stand too, [KRINIK's order](PROJECT_HISTORY.md#gates-tonight): he repairs the look of the gates and tests it tonight, plays GATE_1 to GATE_4, build d22. [Report of the day](testcases/reports/2026-12-30_coord063.md). Installed is Full RU SynthVoiceRu d20, 901 files, receipts 2001fcc3, lease FREE.

1. [x] **KRINIK's order of 20:22 and 20:23, the Construction Set with its Extender,** done at 20:51. The real compiler runs as a program, 88 of 88 scripts equal to ours, the gate and goblin scripts of the trial pass. [Tool](HOUSE_RULES_REFERENCE.md#6-tools-of-this-project) · [report](testcases/reports/2026-12-30_coord063.md). **Until 7 January the screen and the computer are ours,** [his word of 20:45](PROJECT_HISTORY.md#screen-until-7-january), no warning to him before a stand. No successor today.
2. **[KrinikOblivionAI](PROJECT_HISTORY.md#own-gates-daedra-animals), ours from the first line,** no text, number or record of Nexus 2228. His wishes are points 3 to 6 of [plan 96](../OblivionRemastered/plans/96_mod_queue.md), a boar, a rat, a dog and a mudcrab may take fright and run, fright starts no fight, predators mind running, sneaking, nearness and wounds.
   - [ ] Why the old one failed, d20rumech62a: a boar of aggression 35 decides to fight beyond 1200 units, before any fear is asked, and IsInCombat then sets every wish to 0. The timid ones need their calm at OnLoad, not at the approach.
   - [ ] **First work of tomorrow, the greatest risk for the date.** [The proposal, the facts and the order of work](researches/oblivion/krinik_ai.md), [he accepted the distances at 21:44](PROJECT_HISTORY.md#animals-hear-a-sneaking-hero) and wants the stealth of the hero in it, so the code can begin. Then the text of the script, obscript.py, `cs_compile.py plugin`, a plugin of its own, the list of added, changed and removed paths to the seat of the build. wildlife.py is that seat's.
3. **KrinikOblivionDaedraEncounters,** [agreed at 20:17](PROJECT_HISTORY.md#own-gates-daedra-animals): the core KrinikOblivionNPCManager alone owns the lists and throws the dice, this mod names the daedra, 1, 4, 8, 4 and 2 % by stage and the size of the group, and can be switched off alone. The entry grows out of KrinikWildlifeStages. Take the old daedra rows out of KrinikOblivionNPCManager.esp and keep its other records.
4. **On the next build, d22, d21 is spent as a trial.** M34 has passed on d21. M33 is asked again by its look alone, the arch has to stand whole on the visit it opens, read by trial/gate_state.lua, one picture for the notes. M31 and M32 wait for their mods. The counter of AutoGoblinWar gets one play over two midnights. One uninterrupted KIT_RU. PERF by .work/coord062/perf.ps1, its save step has to check slot, place and 32 s first. Shots of the lighthouse, `camera 91800 -162400 700 325 6`, and of the chapel, `go coc TestIst4`. Never close a gate by forcecloseobliviongate, `closecurrentobliviongate` behind it is the game's own way.
5. **How a run goes.** [trial.sh](testcases/tools/komp-scene/trial.sh) accept, start, play, home. The menu is answered by its words, no picture of it is opened. `cmd tai` and `cmd tcai` once each at entry. Two travels need 45 s between them, play.py `go` and `jump` keep it. The end by route_end.py.
6. **D is cleaned by his order of 21:41,** 132.9 GiB free: the voice archives of 0.4.3, the backups of coord25, 29 and 45 whose files lie in komp051 by digest, temporary files older than a day. The film takes of 0.4.0 lie in F:/ai_sandbox/KUMM_TEMP/komp040_takes. On F the backups of switches coord061, coord062 and coord063, 14.3 GB, are deleted by his word of 21:49. The Construction Set lives in F:/ai_sandbox/KUMM_TEMP/oblivion_construction_set_cs, keep it.

KNOWLEDGE: EXP-0949, [rule 63.2 and 63.7, rule 65](HOUSE_RULES.md#the-release-gate-stays-short), points 21 and 22 of the [routes](games/OblivionRemastered/ROUTES.md), the live readers and obscript.py in the [tools](HOUSE_RULES_REFERENCE.md#6-tools-of-this-project).

## Earlier evidence and remaining release work

**Later version.** [At 22:06–22:18](PROJECT_HISTORY.md#28-december-2026--alarm-distance-in-the-next-version) KRINIK assigned alarm distance to the next version after 0.6.0. Account for the actual path through open space, around barriers and through openings. The three-metre example is illustrative only. Keep the agreed 14/57 m ranges separate. [Proposed experiment](ideas/oblivion/44_sound_goes_through_the_passages.md#first-3d-route-experiment) · [UE 5.3 research](researches/oblivion/ue5_sound_paths_ru.md).

**[KRINIK's order](GOAL.md#who-komp-is-for).** [Scope and media](PROJECT_HISTORY.md#28-december-2026--media-during-testing-and-confirmed-scope). Aim for 29 December, no commitment or publication authorization. Only the location-dependent alarm distance moves to [the next version, currently 0.7.0](PROJECT_HISTORY.md#28-december-2026--alarm-distance-in-the-next-version). Retain the thirteen additions, distinct ale and mead pictures and the Rumare repair. Preserve earlier deferrals. No player replies or publication without his word. Use the [short status table](KAIF_FRAMEWORK.md#customer-status-in-chat). Check the phone pages and restart background monitoring of 0.5.0 from 21:00 Minsk on 28 December. The last watcher reported no new messages.

**[Current evidence](testcases/reports/2026-12-28_coord35.md).** Ray choice survived a failed query, the Low settings recovered from a discarded exit save and the lamp reset held over two cold restarts. Eight sword/bow pairs passed including travel, load and crouch. No crash, timing, physical input or controller-replacement claims. Keep the two home desk checks closed per KRINIK. Preserve [prior results](testcases/reports/2026-12-28_coord34.md), including Russian names and the new Magic shortcut.

1. [Quest preflight](testcases/reports/2026-12-29_coord43.md#quest-preflight) sets the order for the next authorized session. In .work/coord35/quest35 use 02_GUILD.md, 03_AGNI.md and 06_QUEST_READS.md. Rebind the observation to the d17 receipt and actual plugin order. Reserve 01_ANVIL.md, 05_DOOR_READS.md and 17_ANVIL_UI.md for D1 and B1. Keep the access safeguards for every interaction. For drinks consult 19_DRINKS.md and preserve beer and neighboring records.
2. [Select the media while testing](HOUSE_RULES_REFERENCE.md#rule-4). Use .work/coord35/quest35/media35/SHOTS.md and RELEASE.md plus coord33/release33/route12/RUNS.md. Two reviewed RU images already applied to the active private draft .work/ft_060_d11/github/docs/releases/0.6.0.md, digest 71b942f26c33. Do not reapply notes.patch. Draft scan still lacks 16 RU and 23 EN placements. Keep originals and clips under .work/coord35 and F:/ai_sandbox/KUMM_TEMP/coord34 for active evidence and publication. Recheck Magic labels and both language buttons.
3. [Plan 189](../OblivionRemastered/plans/189_EPIC_next_versions.md). Complete public release checks separately: update from 0.5.0, both languages, voices and editions, merchant, keyboard and gamepad, wildlife, stones, performance and memory on matched foreground runs. Keep the Vilverin exit label, lamp issue, W10 highlights and Q7 spell/potion checks visible. Review the working source layers and d13 differences before composition.

**Sources.** Keep .work/coord30 through coord34, .work/pack15, .work/team21/exe and stock, f17 and d6–d13, guide backups and working media. Historical pair .work/ft_060_d11 and github, commits 3ee36d8 and b5ff727, depend on local parent .work/ft_060_d6. Do not push to those origins. Preserve all staged and working changes there, including the separate furniture, Agni, altar, guide, README and release text layers. Retain coord34/back_d12, prefs_d12 and earlier rollback copies. Review the source chain before integration.

KNOWLEDGE: [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), EXP-0929, [media procedure](HOUSE_RULES_REFERENCE.md#rule-4), [shift report](testcases/reports/2026-12-28_coord35.md). Shared test ledger showed 611 inherited entries. No blanket waiver. Keep the original unrelated work in KUMM and the private source repositories.

### Where to continue

- [ ] 1. The order of the works above. His page of the mods is decided, `interviews/decisions/komp_mod_audit.json` holds his words, HTTPS 50994 renews itself.

- [ ] 2. 🖼 **The English half of two pictures.** He took A and G at 15:10, the sign of Skingrad and the porch of the inn at the Imperial Bridge. They stand in the Russian half of the notes and on the page of the release, public main d79fa47. The plates are Russian, so the English half wants a run of Full EN: `.work/coord21/shoot.py`, `go "-20000 28200 2880"`, `cam 3840 "sign -20143 27857 2765 328 420 130 66 10"`, `go "134500 -21500 1050"`, `cam 3840 "inn 134975 -21963 887 95 950 210 140 20.2"`, the crop 2400x1350 at 300,500. Then every other picture of 0.5.0 by his question, does it face the viewer, `sliders_*.webp` first: a wall of an inn.
- [ ] 4. **0.6.0, before the release:** [GitHub closure audit](testcases/reports/2026-12-28_komp060_issues.md) · 15 open in the milestone on 28 December. Check #27–34, #36–38, #40–42 individually at Full release. Check the #43 lamp defect separately. Keep #25 and #44 outside this set. Run `sync_map_check.py` and `owners.py list` on the final candidate · D1 to D9 of `foreign/nexus_4497/people21.md` · Anutwyll, four stones may have no model · the number 0.5.1 is in no text of the player · both editions and both languages are started once.
- [ ] 6. 🔴 **NordVPN requires a new owner request before any further changes.** [One reconnect on 28 December](PROJECT_HISTORY.md#28-december-2026--single-nordvpn-reconnect). The watch remains deferred and uninstalled. See EXP-0903 on remote access.
- [ ] 7. **Row 8, the list of mods:** ✅ our libraries say their category, seen on c4, .work/sliders8/runs/r23c/modlist.webp. For the notes choose a line of ours and not Bow Undraw. The second half of the list is not filmed yet.
- [ ] 8. **Epic 186, phase 7:** answer players, `node testcases/tools/komp_player_watch.mjs` in the background. Continue monitoring 0.5.0 through 10 January 2027. [Owner instructions and verified cleanup](testcases/reports/2026-12-28_komp050_retire.md). Only pack 0.5.0 and launcher 0.6.0 remain. Both README buttons link to the current launcher. No Git tags changed.
- [ ] 9. Before the release: physical Escape and the mapping of the two buttons in the game. The judge over 0.5.1 by quality_m is done, `.work/team21/quality_m/review_051.md`, the judge over 0.6.0 is point 5 above.
- [ ] 10. **LTSharpe:** no answer yet in issues 123 and 131. The branches `docs/ssr-report`, `docs/perffix-2.1.0`, `feature/ssr-fix`, `feature/ssr-marks`, `docs/media-0.5.0` of the public repository are never deleted.
- [ ] 11. **Named to him and open:** a full chest, frames with the game in front (L4, A6), the camera on horseback, the voice of the atronach by ear.

### Other open work

- [ ] 5a. 🧱 **How a thing keeps its properties is decided by the team** and told to him at 22:33, [the decision](reports/komp_item_storage_2026_12_24_ru.md): fields in the thing itself, the record of its quality in memory alone. Final after three measurements in the game, no module before them.
- [ ] 5b. 📋 **What he has asked for and has not got,** [the list](reports/komp_wishes_2026_12_24_ru.md) of `care047`, he has the link. The mods in it have their versions since 25 December, point 4.
- [ ] 5c. ❓ Without an answer: one ring drawing for 225 rings, `icons047`, the records could be split.
- [ ] 6. ⚖️ **[Epic 180](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3:** [verdicts](ideas/oblivion/VERDICTS.md), 57 keep, 13 repair, 2 take out, 84 open, `komp_verdicts.py` checks it. tour_1002 has no still, the game fell before the first one.
- [ ] 7. 🎬 **The page of 0.4.5:** the Russian map with the cursor, blocks docs056 and game045d. Four promises wait for a run: `sounds`, `unvoiced`, `guard`, `noise`.
- [ ] 10. **Open points of two closed seats,** [in the history](PROJECT_HISTORY.md#24-december-2026--the-blocks-of-the-seats-game046i-and-game045d-moved-out-of-statusmd-by-main045j): pictures and films for the page of 0.4.5, five settings of Better Enchanting, folders to clean, `.work/sliders8` and `.work/icons293` among them.
- [ ] 9. Keep launcher056 for komp_candidate.py, OblivionRemastered/_work and .work/m166/fonts for current work. Review pending run folders when the corresponding reports close. Keep original media and archive sources.

🔴 **His game always holds the newest build with every work in it,** rule 47 of HOUSE_RULES_REFERENCE.md, and on his screen only a build with his water by rays. `turn.py back` to an older pack is never the end of a run.

**After it, agreed with him, no code begun:** 🎨 [the quality of things](ideas/oblivion/37_item_level_and_quality.md), it needs an epic plan · 🧠 [skills without an end](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), one skill in a version from 0.4.7 on. 🔴 Every mechanic of a skill is talked over with him before any code, his word of 24 December 17:48.

⚗️ **Alchemy, the first skill, is decided** in all its numbers since 25 December 2026 13:20, [plan 185](../OblivionRemastered/plans/185_epic176_alchemy.md), first chapter. How the game counts a potion and what stops Alchemy at 100 in Full: [research 201](../OblivionRemastered/researches/201_skills_beyond_100.md). The price of a level is proven in the game, case A1 of [the cases](testcases/TC_komp_alchemy.md). To be read before the code: who reads the skill for the known effects and for the brew of one herb.


⚖️ The old works of 24 December have been read by life21 3 on 27 December, `.work/team21/life21/judge_old.md`: two faults of the graphics are repaired, bug 318. The stand `komp_wheel_slow.py` and `komp_never_asked.py` are green for nothing no longer, the new walk W9 of the wheel waits for a start. Open and low: a refused subscription in KrinikOblivionSlowMotion would leave the world slow, a case of fault injection and nothing seen. Case L5 of bug 301 is replayed without the game.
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
- Ten inherited attribution findings remain in the baseline on 28 December. Check the original sources in history, idea 01, plan 01 and the Conan devkit research notes. Do not waive or silently attribute them.

## Separate project · Krinik-O-Virus · 28 December 2026

The browser game started in a KUMM chat and continues in the sibling KrinikoVirus project. Its own STATUS.md and reports/06_confirmation.md hold the handover and live guest test. Game changes were pushed there, through 2fe0740. The independent game session has no KUMM shift or game lock to pass on. The coordinator's instructions above still govern KUMM.
