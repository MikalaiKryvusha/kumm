# KUMM — Current Status

## 2 January 2027 · Start here after coordinator 69

**Media debt:** 2c1e1aa of the public half and 7ebe943 of the private half wait for the run that films the letter under its new name.

**Order of the day, [his words of 19:15](PROJECT_HISTORY.md#agreement-before-upload):** repairs of 0.6.0 by his remarks, strict review until a round is clean, his agreement on the list of his remarks, then upload and release. No hour binds, [house rule 63](HOUSE_RULES.md#the-release-gate-stays-short), point 0. Nothing is uploaded, no tag, no answer to players, no merge to main before that. **Read [house rule 56, point 4](HOUSE_RULES.md) first:** he is angry about limits named without proof. Our researches first, then the code of the game, then the word to him.

**Primary shift.** Coordinator 69, session 51848095, 23:05 to 00:55, hands over on [his word of 00:14](PROJECT_HISTORY.md#close-69). [Engine](PROJECT_HISTORY.md#1-january-2027--shift-engine) · Claude Opus 5.6, auto, xhigh. [Report](testcases/reports/2027-01-02_coord69.md). 🌙 **The order of this night, [his word of 00:33](PROJECT_HISTORY.md#night-060): work on by yourselves, chat after chat, until 0.6.0 is ready for the release,** everything done, reviewed and polished. A full window opens the next coordinator by `node tools/open_chat.mjs shift`, no shift waits for him. Ready means: the crash is out of the build and seen so, every yellow line is green, a round of the strict review brings no finding, notes, guide, README and page are read through, both editions and both languages have started. **Then stop:** one last message to him, the report and the list of his remarks with what was done for each, and wait for his word «Релизим». Without that word no upload, no tag, no merge to main, no publication. Questions are decided by the rules and named in the report, nobody wakes him.

🤝 **No helper is open.** help67 closed at 22:26 with everything delivered: the grid at the chapel, the retry of the tree, the hooks of the character editor, the cases, two steps of the generator. Its handover and the next step of 0.7.0 lie in .work/handovers/92491100-9c5a-443c-98fd-37657dcb2bf7. Reading machine code stays with the coordinator, a filter of OpenAI ends Codex on it.

🔴 **1. The crash of quick loads.** [Bug 340](bugs/340_komp_ninth_quick_load.md), issue 53 of the pack. **The cause is proven** in the running game, [the table](bugs/340_komp_ninth_quick_load.md#the-cause): on a busy processor a thing gets a new pair before the old one has gone, and the old one takes its protection away. **The repair,** KrinikOblivionCellPacing 0.2.0 build 4, 305268d of the public half, 1725b65 of the private one. **It holds in the game:** run d47ruloads69k, 40 finished loads of 40 under the load that brought the fall at the second or third, no thing lost its protection. Told to KRINIK at 00:50 as confirmed. Tool: `bash .work/coord69/under_load.sh RUN LOADS 12 [plug=FILE] [ini=FILE]`, the game presses by itself, 20 s a load, nothing else may work beside it, the result is the last line of .work/coord69/RUN.loads and the word LOST in RUN.outside.log. Next: 1. One series with the line NpcCreationPacing=0 in a copy of OblivionPerfFixCustom.ini, ini=, and without the repair: does his pacing bring the fault more often? 2. **The report to LTSharpe, [ordered on success](PROJECT_HISTORY.md#cause-340),** draft .work/coord69/ltsharpe.md, the result is in, @@PACING@@ is to be filled from step 1. Its link to the source is dead until the public branch 0.6.0 is pushed: take the two functions makePair and goBack into the text instead. 3. On d48: criterion 2 once more in a second start, criteria 3 and 4 of the plan, the things behind the loads and a measured lap with the repair and without. The ticket 53 has its progress since 00:51. The head of main.cpp still says [NOT-TESTED], turn it at the next change of the file, a changed file wants a new stamp and a new composition.

✉️ **2. The letter is done as he ordered,** [the plan](ideas/oblivion/47_christmas_tree.md#letter), [the report](testcases/reports/2027-01-01_coord66.md). The game makes a new book for every year, seen in Full RU d47. Left:
   1. The cold start: a game started anew, `quick.lua save`, .work/coord66/two_letters.sav over quicksave.sav, `quick.lua load`, letters.lua. The file holds the old name, the key is the same. letters.lua and GIFT.play look for the old name alone, give them «поздравление» and «Greeting» first.
   2. «Новогоднее поздравление 2027», in English «New Year's Greeting 2027», [his word of 19:40](PROJECT_HISTORY.md#letter-name-and-clock). It stands in the sources and wants the new build, a picture for the notes too.
   3. The English edition and German there, for the letter and the question of DeleteSpells.
   4. **The guard against a clock set forward is in the sources,** [his yes of 20:13](PROJECT_HISTORY.md#clock-guard), 1aa4be6 of the public half and a0d421e of the private one, tests outside the game green. In the game it wants the new build: a load, mod_trial.py with another `os.time` and `os.date`, no second gift, the clock right again, a gift. To be told to him with the result: it sees a moved clock only when the save was loaded in the same start of Windows before, he heard it in the report of 20:16.

🔧 **3. The findings of the first review,** .work/audit65/audit.md, all six repaired. Seen in the game: Goblin Trouble with the totem, the champions, the letter. The eleven containers stay as they are left by the files of d47, read anew without any cache by help67 at 21:32, 44,170 records in RU and EN. In the game once more with a control chest the hero has LEFT while the days run, 05494C in TimberscarHollow. The steps of the release bear a second run, .work/coord66/release66.sh with release.env, KUMM 3f1f441c.

📖 **4. Into the next build:** the guide with «История версий» as text, 75 pages, and docs/VERSION_HISTORY.md with 24 pictures are merged into feature/060-integration, 1f16b0d, the release step b7de86d, checked by komp_version_history.py, 26 versions and 151 pictures. The last print of the guide is ours. Four pictures are to be shot, RU and EN: 0.3.0 a talk in the Imperial City with subtitles, 0.4.0 four rings worn in the inventory, into .work/coord67/history_shots. Tell KRINIK when it is done, he asked twice.

**The trial build d48 is composed anew with the repair and not accepted yet,** .work/coord66/d48t_trial, ACCEPT 937ce25deabebf486dba29519bc4b10fc7c8359277a8d3876bb496a48d48a5ae. First work of the shift: check46.py and tree_plugin_test.py on it, `SEAT=coord70 bash testcases/tools/komp-scene/trial.sh accept .work/coord66/d48t_trial d48 SHA`, start, the chapel, the cases. d48_trial and d48r_trial go then by rm-tree.mjs, drive D has 127 GiB free and Play wants more than 122. In the sources, all in feature/060-integration: the 51 barrels with food, his word of 1 January 00:40 · 🎁 **the presents at the chapel are back in their places and the grid leads round them,** [his word of 21:37](PROJECT_HISTORY.md#grid-not-presents), a second point 82 on the steps in place of 52 while the tree stands, .work/ft_060_d16/testcases/reports/2027-01-01_help67_grid.md holds the check in the game and what the files cannot prove · the tree is tried again on the next save after a failure · the character editor asks its menu only while it lives · the letter under its new name, the clock guard · the repair of the crash. **Look at the chapel in the game and send him a frame, he waits for it since 21:37 on 1 January.** The tree stands at the chapel by testcases/tools/komp-tree/mod_trial.py MAIN OUT place=2, as in .work/coord64/last_run.sh.

📋 **His remarks of two days,** sixteen, reports/komp060_remarks_ru.md, shown to him in the chat at 21:25. **Every yellow line is to be green before the review, [his word of 21:29](PROJECT_HISTORY.md#yellow-is-not-done): it belongs to 0.6.0 and is not put off.** To be seen in the new build: the barrels, crab and dog attacking first, the containers of the chapel, the presents there, the letter, the clock. To be shot: four pictures of the history. Red: the crash and the clean round. **The cases are written:** .work/ft_creature_generator/_work/help67 with testcases/TC_komp060_yellow.md, plays060 of 14 files and yellow.py, 27 lines by the files, 9 live ones, 31 need no run of their own. Copy them to .work/coord68 and play them on the new build. The long comparison is a [backlog of wishes](ideas/oblivion/48_wishes_from_his_words.md), bring him one now and then.

**Compose.** `KOMP_WILDLIFE_SOURCE=D:/work/ai_sandbox/OblivionRemastered/source python -B -X utf8 .work/coord68/build_trial.py NAME`, without the variable it stops at the library of Mainspring, it writes into .work/coord66, the folder of the Visual Studio Installer on PATH, two minutes. Changed code of a module wants its stamp first, `.work/ft_060_d16/tools/pack041/mod_versions.py stamp NAME`. The guide comes in as in [coord60](testcases/reports/2027-01-01_coord60.md), run 4, `build.py … --only ""`. Steps of an open run: .work/coord69/go.sh. The cases of the yellow lines lie ready in .work/coord69/plays, the letter under its new name in .work/coord69/letters.lua.

⚖️ **5. Then the second round of the review,** a fresh subagent by the skill strict-code-review, the prompt of the first is .work/coord65/audit_prompt.md. Scope: everything, the repairs and github/mods/KrinikOblivionChristmasTree/main.cpp first. Confirmed findings come while it works. Round after round until one is clean. Then the list of his remarks with what was done for each goes to him.

**Installation** · Full RU d47 e3451eb34180 SynthVoiceRu, 64 saves, settings and 910 files verified behind the last run of shift 69, lease FREE. The home step of trial.sh switches to d20, for a recovery only. To clear: .work/coord66/d48_trial, the same build as d48r_trial, and the folders of point 5.4 below. Public 305268d is local alone, private 1725b65 is pushed to 0.6.0.

🔗 **A link reaches him only as the last message of a turn.** The page of the release stands on https port 50991, vypusk060.html.

📦 **5. After the clean round,** [what was checked for d45](testcases/reports/2027-01-01_coord65.md):
   1. Files: .work/coord65/rel45.py export and stage with the name of the new build, 17 minutes. An update from 0.5.0 costs 85 MB for Full and 74 for Fixed. The launcher on them: komp_updates_real.py.
   2. The private draft v0.6.0, release 506569659, holds the files of d45, equal to the stage. `komp043_publish.py 0.6.0 sync <stage>` sends what differs.
   3. Ask him for «публикуй». Then release65.sh `ready`, `readme`, `merge`, `publish`, `after`, its pins of commits and digest brought to the new build, public65.py `clean` and `update`, close_issues.py `close`. The step merge was never tried.
   4. Behind it: the release report, komp_cards.py, DONE in the names of the plans, the folders to clear, .work/coord64/d4*_trial and *_full, .work/coord65/d4*_trial, .work/coord60 and older, F:/ai_sandbox/KUMM_TEMP/coord60/rel40, coord64/rel44 and coord65/stage.

🎄 **The Christmas tree** stands in every other respect, [the plan](ideas/oblivion/47_christmas_tree.md), [four runs](testcases/reports/2027-01-01_coord64.md). [Issue 52](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/52).

📊 **The lap through Bruma,** his word of 15:19: 47.9 FPS without the tree, 48.5 with it, the spread of two equal laps is two to three frames. [Table](testcases/reports/2027-01-01_coord63.md#lap). Told to him.

🌬 **2. The breath of build 5** is in d41 and later, [bug 336](bugs/336_komp_breath_black_squares.md). **KRINIK likes it,** his word of 17:32 on 1 January, so the breath is closed for 0.6.0.

❓ **Open to him:** «публикуй». He has been told all decisions of the night, 51 frames against 56 of 0.5.0 on the full lap with 14 long ones against 1.

🟢 **0.6.0 waits for the tree and for build 5 of the breath, then for his word.** Issue 27 has its progress line about build 5 since 13:14, the tree wants an issue of its own. One thing was tried twice and not measured, what a cloud of breath costs at its first appearance in front. Known is 23 to 38 ms once in the first minute of a scene, on the hidden desk. By rule 63 it holds nothing up.

**Ready and not to be done again on d40.** The stones, seen, taken, kept over a load and back after five days. The laps, 11 hitches at the pace of a hero and 46 on the full lap. The one independent review of the batch, .work/coord60/review.md, both S2 repaired. Guide, 71 pages, and notes, 78 items, in both languages. The release files, 161 assets, 14,571,308,578 bytes, and the rounds of the launcher on them, update, repair, removal, clean Fixed, both editions. English d40 started and played. An update from 0.5.0 costs 85 MB for Full and 74 for Fixed.

1. **On the day of the release,** after his word: in this order, each tried dry at 11:51. First `git apply --include=docs/releases/roadmap-0.7.0.md` of .work/coord50/media/README-at-release.patch in the public tree, the rest of that patch is stale. Then tools/pack050/readme_release.py 0.5.0 0.6.0 0.7.0 write, 8 places. Then 0.6.0 into main of both repositories, main is an ancestor of both. Then tag, files and page. [The checklist](researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска), OblivionPerfFix asked again by komp_perffix_latest.py. The files are F:/ai_sandbox/KUMM_TEMP/coord60/rel40/delivery with delivery.notes.md, made from the notes of d62c5e8. A changed note wants cumulative.py again. The text of the page is page_body.md beside it, made by testcases/tools/komp_release_body.py, 51 pictures answer out of commit d62c5e8. The two language buttons and the link of the guide lead to main and live after the merge, so the merge comes before the page.
2. **Told to him:** [issue 51](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/51) says in public that 722 stones are missing in 0.5.0 too. Whether 0.5.0 gets a repair of its own or waits for 0.6.0 is his decision.
3. **LTSharpe has three reports of us,** [136](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/136), [137](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/137), [138](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/138). An answer of his is told to KRINIK first.
4. **Sources.** Private worktree .work/ft_060_d16 and its github, local branch feature/060-integration, pushed to 0.6.0 by `git push origin HEAD:0.6.0`, private c6f2ec1, public 8948b53. Named to him: the title over the first door of the Anvil inn loses its name, cosmetic. [A mod of our own about wild life among itself](ideas/oblivion/46_wild_life_among_itself.md), later than 0.6.0.
5. **The owner's tool trial** goes on beside real work, rule 66. UEBridge has 37 min 31 s, 22 min 29 s remain, [what it gave](testcases/reports/2027-01-01_agent_tools.md#duration-and-recommendations). .work/coord60/bridge.py in and out. Keep the 4piu offline client. For GameDriver and AltTester see [external prerequisites](researches/oblivion/agent_tools_2027_01_01.md). No registration or purchase.
6. **Next version:** [the sign at the lighthouse of Leyawiin](bugs/339_komp_lighthouse_sign.md) carries a proverb in place of «Продаётся», asked by KRINIK at 12:07, one line of the model map, not tried in the game. The parts that tick on things that stand still, 2.1 ms at the inn, offered to him and not decided. [Bug 334](bugs/334_komp_garbage_pass_freeze.md) and [bug 335](bugs/335_komp_hidden_twins.md). Two trigger zones of the Unofficial Patch have no model either, a small row of stone_models.py could give them one of the trigger zones of the game, as ArenaInfinitum.ini does. Their scripts only soften the game, [read on 1 January](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), no quest hangs on them. How often does the flow limit of OblivionPerfFix wait while a village is unfinished, last point of the review.

**Keep the passes** · issue 45 actual cupboard and copy on separate slots. Lighthouse refusal, both exact payments and keys, all five retrievals after reload. Lodge drawer and merchant control. No duplicate ship key after a return via AnvilTheFocsle. The purchase of a single bottle is dropped: trade is the game's own, all 19 rows and their pictures are checked, the amounts hold over a load.

KNOWLEDGE: shift 69 · the cause of the crash and how a race is asked, EXP-0980, bugs/340, researches/oblivion/quick_load_crash_340.md, the game map. A run without a world is recovered by recover.sh, it keeps the lease when it refuses. Keep .work/coord69. Shift 68 · a pair and its protection, [game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md#the-pair-of-a-thing) and researches/oblivion/quick_load_crash_340.md#the-protection-of-a-paired-actor, a good reading is no cause, EXP-0979, recover.sh ends the waiting processes of a start. Shift 67 · a start of Windows as a mark for a moved clock, ideas/oblivion/47_christmas_tree.md#clock-guard, a save at the inn .work/coord68/inn.sav. Earlier: EXP-0968 to EXP-0970, EXP-0964 and EXP-0965, [game routes](games/OblivionRemastered/ROUTES.md), [automation](testcases/GAME_AUTOMATION.md), [prior queue](PROJECT_HISTORY.md#coord60-queue). trial/stand_by.lua for a thing with a glow. Nothing runs beside a measured lap, not even the hooks of a busy chat. Keep .work/coord59, .work/coord60, .work/coord61/mesh, .work/coord62, .work/coord66, .work/coord67, .work/coord68, the pictures of .work/plays/d40rutree62b, .work/agent_tools and pre-existing unrelated changes. Shared ledger 1288 inherited entries. No blanket waiver.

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
