# KUMM — Current Status

## 2 January 2027 · 0.6.0 is public, 0.7.0 begins · start here

🎉 **[Krinik Oblivion Mod Pack 0.6.0](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.6.0) is out since 2 January 2027, 16:27 Minsk,** by [his word «Заливай файлы. Релизим»](PROJECT_HISTORY.md#release-060-word). [The report](testcases/reports/2027-01-02_release060.md): the page, 157 links, an update from 0.5.0, a repair, a clean install and a removal, all from GitHub. Public main, 0.6.0 and v0.6.0 stand on 115f941, private ones on 00ba5fa. 21 issues are closed. The launcher is 0.6.0 as before.

**Primary shift.** Coordinator 80 takes it from coordinator 79, 17:31 to about 18:15, whose window was full. [Engine](PROJECT_HISTORY.md#1-january-2027--shift-engine) · Claude Opus 5.6, auto, xhigh. No helper is open. audit83 has ended his reading of d70, .work/audit83/files_d70.md. The folders look, look_release, phone and stage_try of .work/coord79 may go.

**House rules 56, point 4, and 63 stay:** a limit is named to him with its proof alone, a finding has a severity and the answer whether it blocks.

🎯 **Next, in this order:**
   00. 🗺 **First of all, his order of 18:07:** [the epic of planning 0.7.0](PROJECT_HISTORY.md#plan-the-070): tickets, plans, tasks, checklists and a roadmap the work on 0.7.0 goes by. Skill /plan-epic.
      - [ ] One meta-plan of 0.7.0 in OblivionRemastered/plans out of [plan 189](../OblivionRemastered/plans/189_EPIC_next_versions.md), chapter 0.7.0, and [epic 176](../OblivionRemastered/plans/176_EPIC_skills_without_end.md): contents, phases, gates, what each thing gives the player. Its parts by his orders of today: 1 the bugs, points 0a, 0b and 2 below · 2 all six schools of magic, and Block, Hand to Hand and Armorer · hearing of every NPC · the bonfire of Maslenitsa before 8 March · the small tickets of point 4.
      - [ ] A ticket on GitHub for each thing a player feels, milestone Mod Pack 0.7.0, by the rule of issues in HOUSE_RULES.md. Look for a twin first.
      - [ ] A plan of its own with cases and a checklist for the next phase alone, the bugs. The others get theirs when their turn comes.
      - [ ] The roadmap as one page for his phone, in plain Russian: what, in which order, what he gets. His yes, then the work.
      - [ ] docs/releases/roadmap-0.7.0.md of the public repository says the same as the plan.
   0. 🔴 **When he sends a remark to the page, it goes first.** KRINIK reads [the page of 0.6.0](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.6.0) on his phone, in the app of GitHub, and sends remarks to the text, the last one at 18:05, all of them are in. [Bug 357](bugs/357_release_notes_as_memoirs.md).
      - His next remark: first read the chapter «Как звучит строка» in [the checklist](researches/oblivion/KOMP_RELEASE_NOTES.md) and the two manuals it names. Then change `.work/coord79/ru.md` and `en.md` by `polish.py FILE PAIRS.json`, `page.py file .work/main_public`, `komp_notes_text.py` and `komp_notes_media.py` on the notes, commit and push main there, `page.py publish .work/main_public`, at the end merge main into 0.7.0. One remark is a rule for the whole page. The old page stays open in his app, tell him to renew it.
      - ❓ Asked and open: does this page serve as the pattern for the next releases? With his yes the old points about the text are folded into it.
      - Then the open measures at the end of the bug: the hook before a draft of the notes, the gate at a commit, the order for a fresh author, README and guide by the same rules.
   0a. 🔴 [Bug 358](bugs/358_komp_breath_only_in_snowfall.md), his word of 17:59: steam from the mouth wherever snow lies.
   0b. The build of 0.7.0 begins: branches `0.7.0` in both repositories out of main, in .work/ft_060_d16. 34 documents of bugs are closed, 33 stay. Four small repairs are read to the line and not written yet: [49](ideas/oblivion/49_tree_news_last_seconds.md), [51](ideas/oblivion/51_essence_altar_names_speed_for_luck.md), issue 49 by `.work/coord48/names/next48.patch`, which still applies, [56](ideas/oblivion/56_sanguine_level_in_russian.md). [AI] The plan: a recipe of its own, tools/pack070, on the pinned d70 and not on d20 again. [/AI] testcases/tools/komp_key_twins.py names a text key with two texts.
   1. A player's report on 0.6.0 goes before everything, a lost thing or save, a crash or a blocked quest is a 0.6.1. Answers to players wait for his word.
   2. 🥇 **0.7.0, first: the bugs,** [his order of 17:17](PROJECT_HISTORY.md#order-of-070), the backlog and whatever auditors find that is critical or unpleasant.
      - [ ] `python -I -X utf8 .work/coord78/open_bugs.py` names 33 open documents, tools/backlog_close.py has closed 34 on 2 January. Plans of 0.6.0 the same way.
      - [ ] Rank the rest by what a player feels. At the top by my reading: [334](bugs/334_komp_garbage_pass_freeze.md) the freezes of 1 to 5 s on the way, [202](bugs/202_komp_load_hang.md) the load that never ends behind a fallen shader, [264](bugs/264_komp_soul_trap_vanish.md) Soul Trap hides a creature, [335](bugs/335_komp_hidden_twins.md), [333](bugs/333_komp_shutdown_cell.md), issues 25, 46 and 49, the tickets of point 4. Show him the ranked list, then repair from the top.
   3. 🥈 **Second, side by side:** all six schools of magic, [epic 176](../OblivionRemastered/plans/176_EPIC_skills_without_end.md), chapter Magic, [his two factors of the mana](PROJECT_HISTORY.md#mana-of-a-spell), and Block, Hand to Hand and Armorer, [17:19](PROJECT_HISTORY.md#hearing-and-three-skills). Read the formula in the remaster, draw graphs, his yes, then code.
   3a. 👂 **Hearing of every NPC,** one simple system for every place, [idea 44](ideas/oblivion/44_sound_goes_through_the_passages.md), last section. Its place in the queue is my proposal.
   3b. 🔥 **The bonfire of Maslenitsa is public before 8 March 2027,** in 0.7.0 or 0.8.0, [idea 53](ideas/oblivion/53_maslenitsa_bonfire.md). ✅ The place is the open ground by the vineyards of Skingrad, 17:34, with tables, stalls, benches and plain lanterns. All feasts he has taken stand in [idea 55](ideas/oblivion/55_feasts_of_the_year.md), Halloween without fail. 🔴 First question: does a model cooked by us show itself in the game? It wants an editor of Unreal 5.3, the kit of Conan here is 5.8.2. He asked for the pumpkin carved out of the one of the game and is delighted with the draft of 17:28. He allowed Blender and its MCP on C: the upgrade from 5.3.0 Beta to 5.3.1 by winget ended with code 0 at 17:30, ask `blender --version`.
   3c. The generator and the quality of things go on beside 0.7.0 and do not enter it, [his words](PROJECT_HISTORY.md#plan-070), plans 140 and 183. Their last state: .work/handovers/c28ab7ab-425e-4e5a-bf92-bfc8bbc7af6d/STATUS.md.
   3d. Folders behind the release: .work/coord64/d4*_trial and *_full, .work/coord65/d4*_trial, .work/coord60 and older. Look into each before it goes. F:/ai_sandbox/KUMM_TEMP/coord74/rel_d70 and coord78, 15 GB of release files that lie on GitHub, may go too, the check of auto mode refused it to coordinator 78 at 17:29, so ask KRINIK. .work/komp051/d70 is his installed build and stays.
   4. Tickets that wait for the next version: [49](ideas/oblivion/49_tree_news_last_seconds.md) the last seconds of the season, [50](ideas/oblivion/50_attack_cancel_after_a_cell_change.md) a block behind a door, a question to the game, [51](ideas/oblivion/51_essence_altar_names_speed_for_luck.md) the altar that says speed for luck, [52](ideas/oblivion/52_wallpaper_index_link.md) a link of the wallpapers, [bug 334](bugs/334_komp_garbage_pass_freeze.md) and [bug 335](bugs/335_komp_hidden_twins.md), issue 46 the title over the first door of the Anvil inn. Not seen in the game: the passport of KrinikOblivionCombat on two presses, the questions 02502D and 02502E of Raminus, ashes OR hearts, the door 0048AA, the trade of the librarian 006000. Two trigger zones of the Unofficial Patch without a model, stone_models.py could give them one.
   5. Offered to him and not decided: the parts that tick on things that stand still, 2.1 ms at the inn. Whether 0.5.0 gets a repair of its own is settled by 0.6.0.
   6. One wish of [his backlog](ideas/oblivion/48_wishes_from_his_words.md) now and then, when nothing urgent is open.

🔧 **RemoteLLM, tell KRINIK at a quiet hour:** its server lives, PID 22188 on port 8787, seen 16:14, but pm2 does not watch over it since 12:12, [EXP-0996](EXPERIENCE.md). A restart belongs to a moment without running chats, `pm2 restart remotellm` from a shell of his own. No `pm2 save` before that, and filebrowser is not in the saved list yet.

📮 **LTSharpe has four reports of us,** [139](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/139) on the crash, [136](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/136), [137](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/137), [138](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/138). An answer of his is told to KRINIK first.

**Installation** · Full RU d70 SynthVoiceRu, the published 0.6.0, 910 files verified at 16:13, 64 saves and settings. A start wants more than 122 GiB free on D, the file checks leave a cache of 235 MB for every build in .work/audit65/claude, world_DIGEST_*.pkl. A start that was refused before its run folder exists is cleaned by `stand19.py cleanup RUN`, `komp_settings_backup.py verify`, `verify_install.py dNN`, then release, a chain stopped by TaskStop too. An English run ends with `SEAT=coordNN trial.sh lang dNN`. Drive F has 67 GB free, a switch of the language copies 12 GB there, give a start twenty minutes. F:/ai_sandbox/KUMM_TEMP/coord76 may not be deleted, the check of auto mode has refused it.

**Steps of an open run.** `SEAT=coordNN bash testcases/tools/komp-scene/trial/step.sh RUN p FILE.play | l FILE.lua [ARG] | end`, the plays in .work/coord74/plays and coord73/plays, an English run wants TRIAL_LANG=en TRIAL_VOICE=original at every step. `cmd ShowRaceMenu` opens the editor in a loaded world, testcases/tools/komp-editor/loaded_world.lua `done` and a message «Да» close it. A play that ends in an open menu stops the next one. When a chain is killed in the middle, the next number is the last opNNN of .work/coord33/runs/RUN plus one. The notes of an area are read to the end by .work/coord71/readon.sh.

🔗 **A link reaches him only as the last message of a turn.**

**Sources.** Private worktree .work/ft_060_d16 and its github, branch feature/060-integration. A build is composed by `.work/coord77/compose.sh dNN stamp|docs|pack` and `.work/coord77/checks.sh`, a release by .work/coord74/rel74.py, .work/coord78/stage70.py and pin_notes2.py, .work/coord66/release66.sh, its script names 0.6.0 and wants a new number for the next one. release.env is blank again.

**The owner's tool trial** goes on beside real work, rule 66. UEBridge has 22 min 29 s left, [what it gave](testcases/reports/2027-01-01_agent_tools.md#duration-and-recommendations), .work/coord60/bridge.py in and out. Keep the 4piu offline client.

📱 **Pages of his phone** on https port 50991: prazdniki.html, polya.html, tykva.html, sources .work/coord78/page, foreign photos among them, never into a repository. References: F:/ai_sandbox/KUMM_TEMP/refs.

KNOWLEDGE: shift 79 · EXP-1000, a page is ready when each line says what the player got · komp_notes_text.py, komp_where.py, komp_key_twins.py, tools/backlog_close.py closes documents with their links · the hook of KAIF makes a subagent read the whole canon, so it is no fresh reader · the texts of a script by another author lie in the table of the game AND in his JSON, both change. Keep .work/coord79 and .work/main_public. Shift 78 · EXP-0999, the release runs by the checklist and not by the handover alone · views of a place from above, ROUTES.md, first note, .work/coord78/field.sh · komp_who_is_outside.py and .work/coord78/farms.py, who stands outside at which hour · free references by .work/coord78/refs.py. Keep .work/coord78 and .work/audit83. Shift 77 · EXP-0998, komp_same_world_doors.py, komp_text_names.py, trial/aim_ray.lua, play.py `use … | moved`, .work/coord77/six.sh, seven.sh, put.lua, aim_px.lua. Keep .work/coord77. Shift 76 · EXP-0997, komp_hero_rooms.py, trial/floor_watch.lua, .work/coord76/out_of.py, one door from where the hero stands, cold or not. Keep .work/coord76. [Shifts 72 to 75](PROJECT_HISTORY.md#moved-by-coordinator-79), keep .work/coord59 to .work/coord75 and the pictures of .work/plays/d40rutree62b.

[The section of coordinator 77](PROJECT_HISTORY.md#moved-by-coordinator-78) stands word for word in the history.

## Still open from 30 December

The sections of coordinators 50, 51, 62 and 63 stand word for word [in the history](PROJECT_HISTORY.md#sections-of-30-december). What of them still binds:

1. **How a run goes.** [trial.sh](testcases/tools/komp-scene/trial.sh) accept, start, play, home. The menu is answered by its words, no picture of it is opened. `cmd tai` and `cmd tcai` once each at entry. Two travels need 45 s between them, play.py `go` and `jump` keep it. The end by route_end.py. A gate is never closed by forcecloseobliviongate. More than 122 GiB free on D before Play.
2. The current KIT, Goblin War and page results supersede the 30 December queue above.
4. Keep [the crash at the shutdown of a cell](bugs/333_komp_shutdown_cell.md) in view, English issue 49 is deferred, [a removed pack](PROJECT_HISTORY.md#after-uninstall) holds nothing up.
5. The Construction Set lives in F:/ai_sandbox/KUMM_TEMP/oblivion_construction_set_cs, keep it. [Until 7 January the screen and the computer are ours](PROJECT_HISTORY.md#screen-until-7-january).
6. The shared ledger of code without a test had 1288 inherited entries on 30 December, no blanket waiver. A changed script of a case is checked when its case is played.

## Earlier evidence and remaining release work

**Later version.** [At 22:06–22:18](PROJECT_HISTORY.md#28-december-2026--alarm-distance-in-the-next-version) KRINIK assigned alarm distance to the next version after 0.6.0. Account for the actual path through open space, around barriers and through openings. The three-metre example is illustrative only. Keep the agreed 14/57 m ranges separate. [Proposed experiment](ideas/oblivion/44_sound_goes_through_the_passages.md#first-3d-route-experiment) · [UE 5.3 research](researches/oblivion/ue5_sound_paths_ru.md).

**[KRINIK's order](GOAL.md#who-komp-is-for).** [Scope and media](PROJECT_HISTORY.md#28-december-2026--media-during-testing-and-confirmed-scope). Only the location-dependent alarm distance moves to [the next version, currently 0.7.0](PROJECT_HISTORY.md#28-december-2026--alarm-distance-in-the-next-version). Retain the thirteen additions, distinct ale and mead pictures and the Rumare repair. Preserve earlier deferrals. No player replies or publication without his word. Use the [short status table](KAIF_FRAMEWORK.md#customer-status-in-chat).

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
- [ ] 8. **Epic 186, phase 7:** answer players when he asks for it. The watch of the players is [cancelled](PROJECT_HISTORY.md#one-time-jobs). [Owner instructions and verified cleanup](testcases/reports/2026-12-28_komp050_retire.md). Only pack 0.5.0 and launcher 0.6.0 remain. Both README buttons link to the current launcher. No Git tags changed.
- [ ] 9. Before the release: physical Escape and the mapping of the two buttons in the game. The judge over 0.5.1 by quality_m is done, `.work/team21/quality_m/review_051.md`, the judge over 0.6.0 is point 5 above.
- [ ] 10. **LTSharpe:** no answer yet in issues 123 and 131. The branches `docs/ssr-report`, `docs/perffix-2.1.0`, `feature/ssr-fix`, `feature/ssr-marks`, `docs/media-0.5.0` of the public repository are never deleted.
- [ ] 11. **Named to him and open:** a full chest, frames with the game in front (L4, A6), the voice of the atronach by ear. The camera on horseback is seen, 2 January 06:05.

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

- [ ] [Full gameplay follow-up](bugs/255_komp_full_actions.md) · Restore the three approved combat mods to the test plan, the owner confirmed on 22 December 17:48 that they are important. Verify headshots and both stealth mods together. Review poison confirmation and [HUD time](bugs/181_DONE_komp_clock_widget.md). Do not reintroduce MoreQuickKeys.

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

- [Interview 055](interviews/interview_055_komp_visuals.md) · closed on 22 December. The date question concerned 0.4.0 and is obsolete, the time readout is in [bug 181](bugs/181_DONE_komp_clock_widget.md).
- Chameleon Q1 is recorded. Keep the [revised visual target](../OblivionRemastered/plans/104_after_review.md) separate from the [comparison](testcases/reports/2026-12-15_komp040_chameleon227.md).
- See [older owner items](PROJECT_HISTORY.md#backlog-context-before-consolidation) for prior disk and cleanup decisions. KOMP test authorization does not cover a live Nexus account.
- 🔴 **Do NOT run `Clear-Quarantine.ps1 -Stamp 2026-08-17_2335 -Execute`**: the quarantine holds the only
      copy of an Elden Ring save and the personal video `ref.mp4`.

## KAIF — feedback and tickets

- KAIF 2.11. [Installation record](reports/KAIF_UPDATES/KUMM_KAIF_2.11_UPDATE_REPORT.md). Keep [historical feedback](PROJECT_HISTORY.md#earlier-bug-and-framework-index) separate from current tasks. No local fix for upstream issue 238.
- Ten inherited attribution findings remain in the baseline on 28 December. Check the original sources in history, idea 01, plan 01 and the Conan devkit research notes. Do not waive or silently attribute them.

## Separate project · Krinik-O-Virus · 28 December 2026

The browser game started in a KUMM chat and continues in the sibling KrinikoVirus project. Its own STATUS.md and reports/06_confirmation.md hold the handover and live guest test. Game changes were pushed there, through 2fe0740. The independent game session has no KUMM shift or game lock to pass on. The coordinator's instructions above still govern KUMM.
