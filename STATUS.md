# KUMM — Current Status

📷 **Picture owed:** e0f1861, the thirty skeletons, paid by a commit with `Media-for: e0f1861 <file>` when they lie whole in the game.

## 2 January 2027 · 0.6.0 is public, 0.7.0 begins · start here

🎉 **[Krinik Oblivion Mod Pack 0.6.0](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.6.0) is out since 2 January 2027, 16:27 Minsk,** by [his word «Заливай файлы. Релизим»](PROJECT_HISTORY.md#release-060-word). [The report](testcases/reports/2027-01-02_release060.md): the page, 157 links, an update from 0.5.0, a repair, a clean install and a removal, all from GitHub. Public main, 0.6.0 and v0.6.0 stand on 115f941, private ones on 00ba5fa. 21 issues are closed. The launcher is 0.6.0 as before.

**Primary shift.** Coordinator 83 takes it from coordinator 82, 20:16 to about 21:45. [Engine](PROJECT_HISTORY.md#1-january-2027--shift-engine) · Claude Opus 5.6, auto, xhigh. **One Codex helper, help82, chat 678386d4-9094-47b2-9286-bfd42933bd47, works on,** KRINIK wants the two of you to write to one another all the time, his word of 20:29: tell it in one line who coordinates now. Folder .work/ft_070_small, branch feature/070-small. It reads no executable and no dump. His game has d73, sha256 34521eb97e1d, [the report](testcases/reports/2027-01-02_coord82.md).

**House rules 56, point 4, and 63 stay:** a limit is named to him with its proof alone, a finding has a severity and the answer whether it blocks.

🗺 **The work on 0.7.0 goes by [epic 190](../OblivionRemastered/plans/190_EPIC_komp070.md),** [his order of 18:07](PROJECT_HISTORY.md#plan-the-070): six phases with their gates. Made on 2 January, 18:09 to 18:30: [the research](researches/oblivion/komp070_scope.md), the epic, [plan 191](../OblivionRemastered/plans/191_epic190_phase1_bugs.md) for the bugs with [its cases](testcases/TC_komp070_bugs.md), tickets 54 to 66 and [the milestone](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/milestone/6), the public roadmap-0.7.0.md, his page [komp070_roadmap_ru.md](reports/komp070_roadmap_ru.md) as dorozhnaya_karta_070.html on port 50991.

🎯 **Next, in this order:**
   00. 🔴 **His order for the page of 0.6.0, before all else: the soul gems,** [his words](PROJECT_HISTORY.md#soul-gems-on-the-page).
      - [ ] A point of its own about the soul gems and a picture with graphs that shows how they work in the pack: the charge, half charges, what an enchantment takes, the wear of a gem. Today the page has one line, «В инвентаре виден заряд каждого камня душ», and the small sheet magic_sheet_ru.webp. The numbers come from the code and [plan 101](../OblivionRemastered/plans/101_smart_soul_gems.md), never from memory. Both languages.
      - [ ] The same picture and a longer explanation in the guide of the player, docs/guide, both languages, and in README where the gems stand.
      - [ ] `bash .work/coord82/page.sh "SUBJECT"` puts ru.md and en.md of .work/coord79 into the notes, checks, pushes and publishes them, 20 s.
      - [x] 🪝 The hook he ordered at 21:35: tools/hooks/russian-texts.mjs refuses Russian texts for the player until the manual is read in this chat, in both engines, called by ui-manual.mjs, 12 of 12 events. Codex carries its script in another field, found by help82 and repaired, [ ] ask him whether it now opens and refuses.
      - [x] Subject, colon, description, [his words](PROJECT_HISTORY.md#subject-colon), is how lines of the notes and titles of tickets are written, [the checklist](researches/oblivion/KOMP_RELEASE_NOTES.md). His core has it as Р1 of AUTHOR_STYLOMETRY_WORK.md.
      - [x] Dens and forts stand in «ёлочках», cities and people do not, public main 7015e8d.
   0. 🔴 **A remark of his to [the page of 0.6.0](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.6.0) goes first.** The last one of 18:18, every repair says where it was, what went wrong and how it is now, is in, main e767f1f. [Bug 357](bugs/357_release_notes_as_memoirs.md).
      - His next remark: first read the chapter «Как звучит строка» in [the checklist](researches/oblivion/KOMP_RELEASE_NOTES.md) and the two manuals it names. Then change `.work/coord79/ru.md` and `en.md` by `polish.py FILE PAIRS.json`, `page.py file .work/main_public`, `komp_notes_text.py` and `komp_notes_media.py` on the notes, commit and push main there, `page.py publish .work/main_public`, at the end merge main into 0.7.0. One remark is a rule for the whole page. The old page stays open in his app, tell him to renew it. The Russian half stands at the limit of its gate, a new line wants an old one shortened.
      - ✅ The page is the pattern for the next releases, [his answer of 18:53](PROJECT_HISTORY.md#answers-076).
      - Then the open measures at the end of the bug: the hook before a draft of the notes, the gate at a commit, the order for a fresh author, README and guide by the same rules.
   1. A player's report on 0.6.0 goes before everything, a lost thing or save, a crash or a blocked quest is a 0.6.1. Answers to players wait for his word.
   0a. 🩹 **0.6.1 is allowed,** [his word of 20:50](PROJECT_HISTORY.md#hotfix-061), when a batch of small repairs comes together today or tomorrow. It has: eyes, steam over snow, the altar of essence, Sanguine, the heading of loads, the tree, links, meat icons, two Russian journals, and the skeletons when they hold. help82 has the draft of the notes, .work/help82/0.6.1.md, and the list of changes. Rules of a release as ever: strict review, green table, his agreement, his word. No new launcher.
   0b. 🔴 **The thirty skeletons, [bug 319](bugs/319_komp_rumare_skeleton.md), ticket 25, first of all.** d73 repairs the poses and most bodies still tear in the game, they fall from the height onto a slope. [His anger](PROJECT_HISTORY.md#thirty-skeletons).
      - [x] `python -u -X utf8 .work/coord82/survey.py RUN` has walked all thirty places, 48 s each, run d73ruskel82c: six whole, three without a body, twenty-one torn. Ground and state in .work/coord82/survey/REF.txt, a place with a file is left out, so empty the folder for the next proof. help82 has fitted most of them, .work/help82/fit/fits.json, and wants a fine grid at 082591, `20698.2 -56551.6 12851.2 240 20`, Shivering Isles. 00C637 lies under a wall and 00BA5E was not reached, a message window stops the travel there, `window world` first. He builds h5 in .work/help82/h5_trial for d74.
      - [ ] help82 makes new PLACEMENTS out of these files: a body seen whole in the game keeps its row, a broken one goes to the nearest even ground and lies along it. Then a build d74, the walk again with an emptied folder, every body «WHOLE», reach up to 150 cm, longest bone up to 55.
      - [ ] Daylight by `clock 1 13`, a picture of two or three of them for him and for the notes.
   1a. 👁 **The eyes, [bug 359](bugs/359_komp_dark_eyes.md), [ticket 67](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/67).**
      - [ ] 🥇 **His choice page, port 50984,** tools/choice_page.mjs, list .work/eyes_choice/list.json, answers in interviews/decisions/eyes_359.json. Eight rows, Martin first. He said 4.5 is too bright for Martin and the Emperor is good, [his words](PROJECT_HISTORY.md#martin). My advice 2.5. Retake at the height of the eyes, without a smile: Wood Elf, Jauffre, Renault, Umbra, the Nord and the High Elf, `GAZE=60 portraits.sh`, then .work/coord82/strips2.py.
      - [ ] 📸 **Studio portraits for the notes,** [his order of 21:07](PROJECT_HISTORY.md#studio-photographs), eight references in F:/ai_sandbox/KUMM_TEMP/refs/portraits, never into a repository: black or dark ground, one big soft lamp from the side, the far half of the face in shade, the camera 35 degrees beside the nose. studio.lua has the words `dark`, `backdrop`, `low`, `quarter`, written from them and [NOT-TESTED]: `dark`, `backdrop 250 0`, `low 20 1 40`, `lens 24`, `quarter 165 -35`. Martin first, then Agni, Uriel, an elf.
      - [ ] Then help82 puts what he has chosen into eyes70.py, one number for all people, HUMAN_BRIGHTNESS, Martin may need a material of his own.
      - [ ] The lid of Eyja lets the eyeball through when it closes, [bug 360](bugs/360_komp_eye_through_lid.md).
   1b. 🌬 **Steam over snow, [bug 358](bugs/358_komp_breath_only_in_snowfall.md), ticket 54, is in d72** and seen on snow and on grass. Left: the lodge of Wither, a guard, a rider, the walk from snow to grass, its pictures for the notes, README and guide.
   1c. ⚡ **A flash of light when an enchanted weapon hits a living thing, 0.7.0,** [idea 58](ideas/oblivion/58_light_of_an_enchanted_hit.md), ticket 68. The effects of the weapon carry a light, those of the struck body do not, read in the files. Next: a run with .work/help82/observe_hit.lua in place of MagicLight's main.lua, .work/help81/hit68.play, lines `[KrinikHitLight]` in UE4SS.log.
   1d. 🧰 **Left over:** the line «(Удача +1)» of the altar by `toast Вы чувствуете, как в вас вливается сила дикого зверя. (Удача +1)`, [the steps](games/OblivionRemastered/ROUTES.md) · the rat of Goblin Jim's pantry 066CA6, the icons of both meats, G8 · the page of the skills gets real numbers.
   2. ✅ **[Interview 076](interviews/interview_076_komp070_roadmap.md) is answered,** 2 January 18:53, [his five answers](PROJECT_HISTORY.md#answers-076), all in the plans. 🎯 **0.7.0 is to be ready by the middle of January 2027.** Order of the bugs: small ready repairs, steam over snow, the eyes, then standstill and load. Bug 196 is put off without a date, 277 and 278 are closed.
   3. 🥇 **Phase 1, the bugs, plan 191.** Branches `0.7.0` in both repositories, .work/ft_060_d16. The private one is pushed, c632dc5. The public one is 6 commits ahead and not pushed: read the card of Krinik Oblivion Eyes in docs/guide first, both languages, and pay `Media-for: 357a885` with .work/plays/d72rusnow81c/day_1.webp. Steps 1 and 2 are done, the five small repairs by help81, `recipe070.py h3` gives 1b641f301f68 = d72. Merge feature/070-small before the next build.
      - [ ] Steps 4 to 7: the standstill, the load, one tour of the game, its finds.
   4. 🥈 **Phase 2, nine skills, the next big work of the coordinator himself:** read in the executable who counts the cost of a spell, the block, the fists and the hammer, epic 190, chapter 2, and [his two factors of the mana](PROJECT_HISTORY.md#mana-of-a-spell). The page with sliders waits for the numbers, tools/pack070/skills/laws.js of the helper's branch. Graphs, his yes, then code. **0.7.0 is to be ready by the middle of January.**
   5. 👂 Phase 3, the hearing, [idea 44](ideas/oblivion/44_sound_goes_through_the_passages.md), last section. 🔥 Phase 4, Maslenitsa, is the fourth and waits, [his word of 20:01](PROJECT_HISTORY.md#elves-old-men-and-light).
   5a. 📚 The History of versions he asked for on 1 January is public, docs/VERSION_HISTORY.md, told to him at 20:09. Left: renew the local copy F:/ai_sandbox/KUMM_TEMP/version_history, it is of 1 January, and write this step into [the release checklist](researches/oblivion/KOMP_RELEASE_NOTES.md), plan 94.
   6. Beside 0.7.0: the generator and the quality of things, [his words](PROJECT_HISTORY.md#plan-070), plans 140 and 183, last state .work/handovers/c28ab7ab-425e-4e5a-bf92-bfc8bbc7af6d/STATUS.md.
   7. Folders behind the release: .work/coord64/d4*_trial and *_full, .work/coord65/d4*_trial, .work/coord60 and older. Look into each before it goes. F:/ai_sandbox/KUMM_TEMP/coord74/rel_d70 and coord78, 15 GB of release files that lie on GitHub, may go too, the check of auto mode refused it to coordinator 78 at 17:29, so ask KRINIK. .work/komp051/d70 is his installed build and stays.
   8. Offered to him and not decided: the parts that tick on things that stand still, 2.1 ms at the inn. One wish of [his backlog](ideas/oblivion/48_wishes_from_his_words.md) now and then, when nothing urgent is open.

🔧 **RemoteLLM, tell KRINIK at a quiet hour:** its server lives, PID 22188 on port 8787, seen 16:14, but pm2 does not watch over it since 12:12, [EXP-0996](EXPERIENCE.md). A restart belongs to a moment without running chats, `pm2 restart remotellm` from a shell of his own. No `pm2 save` before that, and filebrowser is not in the saved list yet.

📮 **LTSharpe has four reports of us,** [139](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/139) on the crash, [136](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/136), [137](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/137), [138](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/138). An answer of his is told to KRINIK first.

**Installation** · Full RU d72 SynthVoiceRu, a build of 0.7.0, 914 files verified with d71 at 19:58, verify d72 before the next run. d70 is the published 0.6.0, 64 saves and settings. A start wants more than 122 GiB free on D, the file checks leave a cache of 235 MB for every build in .work/audit65/claude, world_DIGEST_*.pkl. A start that was refused before its run folder exists is cleaned by `stand19.py cleanup RUN`, `komp_settings_backup.py verify`, `verify_install.py dNN`, then release, a chain stopped by TaskStop too. An English run ends with `SEAT=coordNN trial.sh lang dNN`. Drive F has 67 GB free, a switch of the language copies 12 GB there, give a start twenty minutes. F:/ai_sandbox/KUMM_TEMP/coord76 may not be deleted, the check of auto mode has refused it.

**Steps of an open run.** `SEAT=coordNN bash testcases/tools/komp-scene/trial/step.sh RUN p FILE.play | l FILE.lua [ARG] | end`, the plays in .work/coord74/plays and coord73/plays, an English run wants TRIAL_LANG=en TRIAL_VOICE=original at every step. `cmd ShowRaceMenu` opens the editor in a loaded world, testcases/tools/komp-editor/loaded_world.lua `done` and a message «Да» close it. A play that ends in an open menu stops the next one. When a chain is killed in the middle, the next number is the last opNNN of .work/coord33/runs/RUN plus one. The notes of an area are read to the end by .work/coord71/readon.sh.

🔗 **A link reaches him only as the last message of a turn.**

**Sources.** Private worktree .work/ft_060_d16 and its github, branch feature/060-integration. A build is composed by `.work/coord77/compose.sh dNN stamp|docs|pack` and `.work/coord77/checks.sh`, a release by .work/coord74/rel74.py, .work/coord78/stage70.py and pin_notes2.py, .work/coord66/release66.sh, its script names 0.6.0 and wants a new number for the next one. release.env is blank again.

**The owner's tool trial** goes on beside real work, rule 66. UEBridge has 22 min 29 s left, [what it gave](testcases/reports/2027-01-01_agent_tools.md#duration-and-recommendations), .work/coord60/bridge.py in and out. Keep the 4piu offline client.

📱 **Pages of his phone** on https port 50991: prazdniki.html, polya.html, tykva.html, sources .work/coord78/page, foreign photos among them, never into a repository. References: F:/ai_sandbox/KUMM_TEMP/refs.

KNOWLEDGE: shift 82 · quotation marks and the colon, rules 12 and 13 of RUSSIAN_RULES.md · .work/coord82/martin.sh RUN is the first try of the portrait light, not run yet · a pose that is right in the file tears in the game when it does not lie on the real ground, EXP-1003 · gaze, emotion and the head of a person, the game map, #gaze-of-people · one series of a run at a time. Keep .work/coord82 and .work/help82. shift 81 · EXP-1002, two numbers that look alike are no cause · the photo studio, trial/studio.lua and eyes.lua, ROUTES.md · the snow of Cyrodiil as a map, tools/pack070/snow_map.py · a name comes out of the Russian game, Jauffre is Джоффри · recover.sh wants a whole sentence · drive D has 122 GiB free and a start wants more, .work/komp051/d71 and .work/pack070/h2_trial may go, their files are links, F:/ai_sandbox/KUMM_TEMP/coord81/land is 4.3 GB. Keep .work/coord81 and .work/help81. shift 80 · EXP-1001, two pictures are compared in the same light or not at all · tools/phone_interview.mjs, questions with buttons on his phone, house rule 36, 1a · the contour shows one page at a time, a look at port 50993 raises the old page of interview 072 and blocks the new one, `review.mjs interviews/interview_072_komp_combat_curves.md --close` · snow under a foot and the layers of the eye, [the game map](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · the suites of tools/pack050 want BASE, GAME or PACK. Keep .work/coord80: polish pairs, eyes.py, portraits.py, snow, hue. Shift 79 · EXP-1000, a page is ready when each line says what the player got · komp_notes_text.py, komp_where.py, komp_key_twins.py, tools/backlog_close.py closes documents with their links · the hook of KAIF makes a subagent read the whole canon, so it is no fresh reader · the texts of a script by another author lie in the table of the game AND in his JSON, both change. Keep .work/coord79 and .work/main_public. Shift 78 · EXP-0999, the release runs by the checklist and not by the handover alone · views of a place from above, ROUTES.md, first note, .work/coord78/field.sh · komp_who_is_outside.py and .work/coord78/farms.py, who stands outside at which hour · free references by .work/coord78/refs.py. Keep .work/coord78 and .work/audit83. [Shifts 76 and 77](PROJECT_HISTORY.md#moved-by-coordinator-80), keep their folders.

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
