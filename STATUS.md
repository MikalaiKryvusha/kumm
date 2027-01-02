# KUMM — Current Status

## 2 January 2027 · Start here after coordinator 75

**Order of the day, [his words of 19:15](PROJECT_HISTORY.md#agreement-before-upload):** repairs of 0.6.0 by his remarks, strict review until a round is clean, his agreement on the list of his remarks, then upload and release. No hour binds, [house rule 63](HOUSE_RULES.md#the-release-gate-stays-short), point 0. Nothing is uploaded, no tag, no answer to players, no merge to main before that. **Read [house rule 56, point 4](HOUSE_RULES.md) first:** he is angry about limits named without proof. Our researches first, then the code of the game, then the word to him.

**Primary shift.** Coordinator 75, 09:26 to about 12:20. [Engine](PROJECT_HISTORY.md#1-january-2027--shift-engine) · Claude Opus 5.6, auto, xhigh. [Report](testcases/reports/2027-01-02_coord75.md). 🌙 **The order of this night, [his word of 00:33](PROJECT_HISTORY.md#night-060): work on by yourselves, chat after chat, until 0.6.0 is ready for the release,** everything done, reviewed and polished. A full window opens the next coordinator by `node tools/open_chat.mjs shift`, no shift waits for him. Ready means: the crash is out of the build and seen so, every yellow line is green, a round of the strict review brings no finding, notes, guide, README and page are read through, both editions and both languages have started. **Then stop:** one last message to him, the report and the list of his remarks with what was done for each, and wait for his word «Релизим». Without that word no upload, no tag, no merge to main, no publication. Questions are decided by the rules and named in the report, nobody wakes him, nothing is spoken aloud before the morning.

🤝 **One helper is open: audit80,** chat 2e686bd5-9b51-4b91-916b-262313b73748, Codex, round eleven on d64 since 12:00, his order .work/coord75/audit_prompt11.md, his folder .work/audit80. He writes S1 and S2 at once to the coordinator with the highest number. audit79 is closed, handover .work/handovers/ab9c207e-d7d5-4910-8b07-031a9ffa9737. **A strict audit works in a chat of its own,** [his word of 09:20](PROJECT_HISTORY.md#audit-is-a-chat). KRINIK asked at 11:57 whether the new one comes behind the repairs and was told yes.

🏗 **d64 is the candidate and stands in the game of KRINIK,** .work/komp051/d64, 5b60504e0dfa, accepted, six file checks green, private 892f08a pushed to 0.6.0, public 5e4d165 local alone until the release. New since d62: [352](bugs/352_komp_blind_doors_over_dlc.md) seven blind doors over two add-ons, [353](bugs/353_komp_balcony_of_hillridge.md) one rule for every door that leads onto something a mod has built, in KrinikAnvilDock build 4, the letter without sheep, three English names, the import of a character, the shrubs, every repair in the notes. Seen in Full RU on d63 and d64, .work/coord75/go75.sh and trial/door_walk.py. The recipe of a build lies in the private tree now, tools/pack050/recipe060.py, `.work/coord75/compose.sh dNN stamp|docs|pack` and checks.sh. A next one: change, `python .work/ft_060_d16/tools/pack041/mod_versions.py stamp MODULE` for code of ours, `bash .work/coord74/compose.sh dNN docs`, the texts committed, `… dNN pack`, then `bash .work/coord74/checks.sh .work/coord66/dNN_trial dNN SHA`, the digest is the line ACCEPT of compose's own output. A new slip of our translation is one line of tools/pack050/russian_update.py, one of another author's script is a function and a row of author_scripts.py. A composition that stopped leaves .work/coord66/dNNb_trial behind, rm-tree it before the next try.

**Done by shift 74, [the report](testcases/reports/2027-01-02_coord74.md):** round eight, [348](bugs/348_komp_shrubs_half_distance.md) the shrubs and [349](bugs/349_komp_order_of_one_elixir.md) the order of one elixir. The numbers in all our Russian texts are compared with the English ones by a program, EXP-0990. The two repairs shift 73 had not seen, the armor and the bag, are seen. Round nine, [350](bugs/350_komp_chapel_key_in_three_barrels.md), a key in the wrong barrel, round ten, [351](bugs/351_komp_copied_things_with_old_duties.md), nine copied things, both in tools/pack050/home_update.py. He had a full report at 09:15 and is awake. Shift 73, [its report](testcases/reports/2027-01-02_coord73.md): rounds six and seven, [342](bugs/342_komp_duskfang_grows_as_dawnfang.md) to [347](bugs/347_komp_bag_and_chest.md).

🎯 **Left, in this order:**
   1. Questions of audit80 to the game, all in new places: after the purchase of Hillridge the chest 00650A, the bed 0064D4 and the door 0064E4 still belong to ErinaJeranus, in the Forgotten Chapel 005921 to BradonLirrian, does the prompt say «Украсть», does the bed refuse? LI_EmpireHeart 00B3CB and 00B3CC in ICImperialLegionWatchTowerSW, the lower one has a lock 100 without a key, can one go up and come back? Is the merchant's chest WithersLodge 00DB1D under the feet of the keeper in reach? d64 has started in both languages, the Russian game is back, 910 files verified.
   1b. **RemoteLLM, tell KRINIK at the next quiet hour:** its server lives, PID 22188, but the entry remotellm of pm2 stands on stopped since 12:12, [EXP-0996](EXPERIENCE.md). A restart belongs to a moment without running chats: `pm2 restart remotellm` from a shell of his own, then pm2 watches over it again. No `pm2 save` before that. filebrowser is not in the saved list yet either, after a restart of Windows it wants `pm2 start ecosystem.config.js --only filebrowser` and then the save.
   1a. Small things not seen yet: the prompt of the deck door 0048AA, the smithy 008868 and Deepscorn Hollow 001319 of bug 352, the doors 0034FB, 004B17 with the key OuterSuburbs_AIO:4B2E, 004E86, 004E88, 00512C and 005011 of bug 353, .work/coord75/doors2.txt. A late floor that catches the hero has never come up in the game, the branch has waited and ended only.
   2a. The findings of audit80, repaired, a next build, and a fresh auditor in a chat of his own until a round is clean, .work/coord75/audit_prompt11.md is the pattern of the order.
   2. reports/komp060_remarks_ru.md: row 16 turns green with the clean round. Then the last message to him with the picture of the chapel he waits for since 1 January 21:37, **.work/plays/d51ruedit71c/star_d.webp**, the whole star, a woman walks down to the tree, by tools/phone_doc.py. Named to him there: the wall nobody sees round the crown was our decision, at the window a guard may pass the corner of the smallest present, LTSharpe has the report, Fixed Vanilla does not have the repair of the crash, and the slips of other authors that were repaired this night, in one sentence. Then the pause.
   3. The list of his remarks, row 16: shift 73 tried to write that everything found had been checked in the game, before it was, and the check of auto mode stopped it. Write only what was seen.
   4. The README, the register of pairs and the judge were done by shift 73 at 08:00, all green.

**Installation** · Full RU d64 SynthVoiceRu, 64 saves, settings and 910 files verified behind the last run. A start wants more than 122 GiB free on D: the file checks leave a cache of 235 MB for every build in .work/audit65/claude, world_DIGEST_*.pkl, delete those of vanished builds. A start that was refused before its run folder exists is cleaned by `stand19.py cleanup RUN`, `komp_settings_backup.py verify`, `verify_install.py dNN`, then release. When a chain with trial.sh start is stopped by TaskStop, the same four. The home step of trial.sh switches to d20, for a recovery only. An English run ends with `SEAT=coordNN trial.sh lang dNN`, the Russian game comes back in a minute or five. D has about 123 GiB free, a start wants more than 122. The trial folders of the packs are all hard links of one another and free nothing, .work/coord73/free.py says so, tools/work_inventory.py names what is really big.

**Steps of an open run.** `SEAT=coordNN bash testcases/tools/komp-scene/trial/step.sh RUN p FILE.play | l FILE.lua [ARG] | end`, the plays in .work/coord74/plays and coord73/plays, an English run wants TRIAL_LANG=en TRIAL_VOICE=original at every step. `cmd ShowRaceMenu` opens the editor in a loaded world, testcases/tools/komp-editor/loaded_world.lua `done` and a message «Да» close it, a quick load does not. A play that ends in an open menu stops the next one. When a chain is killed in the middle, the next number is the last opNNN of .work/coord33/runs/RUN plus one. The end is its third word. `work-area-knowledge.mjs found AREA --session ID "fact"`, the session stands before the fact, and the notes have to hold the fact word for word before `record` closes it. Read them to the end by .work/coord71/readon.sh.

🔗 **A link reaches him only as the last message of a turn.** The page of the release stands on https port 50991, vypusk060.html.

📋 **The long comparison of his wishes** is a [backlog](ideas/oblivion/48_wishes_from_his_words.md), bring him one now and then.

📦 **5. After the clean round,** [what was checked for d45](testcases/reports/2027-01-01_coord65.md):
   1. Files: `python .work/coord74/rel74.py dNN export`, then `stage`, 17 minutes. An update from 0.5.0 costs 85 MB for Full and 74 for Fixed. The launcher on them: komp_updates_real.py.
   2. The private draft v0.6.0, release 506569659, holds the files of d45, equal to the stage. `komp043_publish.py 0.6.0 sync <stage>` sends what differs.
   3. Ask him for «публикуй». The script of the day is **.work/coord66/release66.sh** and not release65.sh, [what was tested](testcases/reports/2027-01-01_release66.md): fill .work/coord66/release.env with the full hashes, the stage, the record of the clean round and the record of his agreement, then `local`, `ready`, `readme`, `merge`, `publish`, `after`. Then .work/coord65/public65.py `clean` and `update`, its folder REL brought to rel_dNN, and .work/coord66/close_issues66.py `close`, issue 53 stands in it since 2 January. Seen on copies of both repositories on 2 January, 08:33: README, history and plans are written, 279 links lead somewhere, both trees go to main by fast forward, [the run](testcases/reports/2027-01-02_coord74.md#release-steps).
   4. Behind it: the release report, komp_cards.py, DONE in the names of the plans, the folders to clear, .work/coord64/d4*_trial and *_full, .work/coord65/d4*_trial, .work/coord60 and older, F:/ai_sandbox/KUMM_TEMP/coord60/rel40, coord64/rel44 and coord65/stage.

🎄 **The Christmas tree** stands in every other respect, [the plan](ideas/oblivion/47_christmas_tree.md), [four runs](testcases/reports/2027-01-01_coord64.md). [Issue 52](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/52).

❓ **Open to him:** «публикуй». He has been told all decisions of the night, 51 frames against 56 of 0.5.0 on the full lap with 14 long ones against 1.

**Ready and not to be done again on d40.** The stones, seen, taken, kept over a load and back after five days. The laps, 11 hitches at the pace of a hero and 46 on the full lap. The one independent review of the batch, .work/coord60/review.md, both S2 repaired. Guide, 71 pages, and notes, 78 items, in both languages. The release files, 161 assets, 14,571,308,578 bytes, and the rounds of the launcher on them, update, repair, removal, clean Fixed, both editions. English d40 started and played. An update from 0.5.0 costs 85 MB for Full and 74 for Fixed.

1. **On the day of the release,** after his word: release66.sh as point 5.3 above names it, it writes the README, the plans and the history, moves both trees and publishes, in this order. [The checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска) beside it. A changed note wants rel74.py stage again. The language buttons and the link of the guide lead to main and live after the merge.
2. **Told to him:** [issue 51](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/51) says in public that 722 stones are missing in 0.5.0 too. Whether 0.5.0 gets a repair of its own or waits for 0.6.0 is his decision.
3. **LTSharpe has four reports of us,** [139](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/139) on the crash since 2 January 04:28, [136](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/136), [137](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/137), [138](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/138). An answer of his is told to KRINIK first.
4. **Sources.** Private worktree .work/ft_060_d16 and its github, local branch feature/060-integration, pushed to 0.6.0 by `git push origin HEAD:0.6.0`, private c6f2ec1, public 8948b53. Named to him: the title over the first door of the Anvil inn loses its name, cosmetic. [A mod of our own about wild life among itself](ideas/oblivion/46_wild_life_among_itself.md), later than 0.6.0.
5. **The owner's tool trial** goes on beside real work, rule 66. UEBridge has 37 min 31 s, 22 min 29 s remain, [what it gave](testcases/reports/2027-01-01_agent_tools.md#duration-and-recommendations). .work/coord60/bridge.py in and out. Keep the 4piu offline client. For GameDriver and AltTester see [external prerequisites](researches/oblivion/agent_tools_2027_01_01.md). No registration or purchase.
6. **Next version:** [the sign at the lighthouse of Leyawiin](bugs/339_komp_lighthouse_sign.md) carries a proverb in place of «Продаётся», asked by KRINIK at 12:07, one line of the model map, not tried in the game. The parts that tick on things that stand still, 2.1 ms at the inn, offered to him and not decided. [Bug 334](bugs/334_komp_garbage_pass_freeze.md) and [bug 335](bugs/335_komp_hidden_twins.md). Two trigger zones of the Unofficial Patch have no model either, a small row of stone_models.py could give them one of the trigger zones of the game, as ArenaInfinitum.ini does. Their scripts only soften the game, [read on 1 January](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), no quest hangs on them. How often does the flow limit of OblivionPerfFix wait while a village is unfinished, last point of the review.

**Keep the passes** · issue 45 actual cupboard and copy on separate slots. Lighthouse refusal, both exact payments and keys, all five retrievals after reload. Lodge drawer and merchant control. No duplicate ship key after a return via AnvilTheFocsle. The purchase of a single bottle is dropped: trade is the game's own, all 19 rows and their pictures are checked, the amounts hold over a load.

KNOWLEDGE: shift 75 · EXP-0993 to EXP-0995, komp_arrivals.py, trial/door_walk.py and floor_at.lua, a door is tested by the way of a player, from the street, [his diagnosis of 11:22](PROJECT_HISTORY.md#teleports-and-loading). Write no code beside a measured lap, pyright and lua-language-server of the chat take eight cores. Keep .work/coord75. Shift 74 · EXP-0990 and EXP-0991, trial/settings_page.lua and shrubs_away.lua, komp_text_numbers.py. Keep .work/coord74. Shift 73 · EXP-0987 and EXP-0988, the clocks of a question and of the world in the game map, .work/coord73/rewards.sh, orders.sh, last.sh and clear.sh, qv.py reads the variables of a quest. Keep .work/coord73. Shift 72 · steps of a mod are walked by a program, EXP-0986, play.py drives a rider now, trial/line.lua, wheel.ps1, camera_now.lua, the menu of the death, a save carried into a new game, a gate draws its world at the entry, ROUTES.md, EXP-0985. Keep .work/coord72. [Shifts 67 to 71](PROJECT_HISTORY.md#moved-by-coordinator-73), keep their folders .work/coord59 to .work/coord72 and the pictures of .work/plays/d40rutree62b.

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
