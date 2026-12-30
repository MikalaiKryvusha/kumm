# KUMM — Current Status

## 30 December 2026 · Coordinator 49

At 18:09 Minsk coord49 (327c6b6c-55f9-4b8e-9782-a8cb297a4e42) accepted integration from coord48 in queue mode through the authorized work or context handover. At 18:59 coord061 handed the game, stand, basic actions and play60 to coord062 (3f03846a-892d-49ec-9590-fea8c5c57f3e). Only the game coordinator operates the installation. Player watch from 28 December 21:00 restarted, no new messages at entry. Phone checks passed. Follow the [release decision](testcases/TC_komp060_release.md#release-decision) and keep the frozen d20 inputs below.

- [x] [Eight mod visits](testcases/reports/2026-12-30_coord49.md#visual-checks), [Full EN and original diary transfer](testcases/reports/2026-12-30_coord49.md#full-english) verified. D0 is stored as D0@full/en/original. Use the profile when checking it. The operator terminated d20ru61a after the System precheck failed. Recovery verified 64 originals. English Full d20enfull61a passed its title and load checks and closed with code 0 by the end operation. Verified 64 originals, 51 settings with seven absences, both receipts and all 806 files.
- [ ] [Two groups](testcases/TC_komp060_release.md#release-decision) remain at 19:21. [Both Fixed starts](testcases/reports/2026-12-30_coord49.md#fixed-editions) passed with recorded speech and System exits. Coord062 returns Full RU, runs the shared kit and measures performance last. Keep the fresh receipt pair at every change. Coord49 verified the 161 delivery hashes, released the machine at 18:59:28 and notified coord062.
- [x] Version branches pushed. Private 95312aa (shore check and chest evidence), public source e8bf13b (bilingual notes and three English images). D20 remains frozen. Preserve both older rehearsals and their exact source pins. [Draft details](testcases/reports/2026-12-30_coord49.md#release-copy). No release, tag, change to public main or player reply without the owner.
- [ ] The current buttons, links, download and all images passed on the version branch. Review items still missing pictures. The open 14 RU and 17 EN media placements are tracked in .work/coord49/media/proof/actual_media.json. The README switch stays separate until release. Continue checking in-game evidence with coord062. Four title screens are available on the existing phone route as komp060_menus.html.

### Game, stand and kit · coord061 to coord062 · 18:58

**coord062 takes the game, the stand and play60, nothing of the integration.** coord49, 327c6b6c-55f9-4b8e-9782-a8cb297a4e42, keeps the case register, the release page and the talk with KRINIK about the release. [Report](testcases/reports/2026-12-30_coord061.md), passes in testcases/komp_evidence.json by edition, language and voice.

1. Join the board as coord062 with [gameplay]. One line to coord49 and to play60, c90cf7c6-2e1e-4eb9-a207-e68f89c381bb, area [play_cases], branch feature/play60.
2. **At the 18:58 handover: Full EN original d20, 806 files.** The integration verification window ended at 18:59:28. The Russian files lie in F:/ai_sandbox/KUMM_TEMP/coord061/back_d20enfull61a. No shift ends before Full RU SynthVoiceRu, 901 files, is back.
3. **Done on d20:** M28, M29, M30, M36, M37, M38, M40, M42, D0, Full EN. No defect of the pack found.
4. **Next, in this order.**
   - [x] [Fixed EN original](testcases/reports/2026-12-30_coord49.md#fixed-editions), 53 files, c1e68063. Use the reviewed preview and apply steps in .work/coord062, not the combined prototype.
   - [x] Fixed RU SynthVoiceRu, 136 files, e770a790, d20rufixed62a. Closed at 19:21 with 64 restored. Both Fixed speech recordings and receipt pairs are under .work/coord062.
   - [ ] Back to Full RU SynthVoiceRu by the switch of the same guide. In its first world play plays/KIT.play once to the end, the acceptance KRINIK ordered. Apply the last patches of play60 before it, `.work/ft_play60/.work/*.patch`, his message names the newest.
   - [ ] PERF by .work/ft_play60/testcases/tools/komp-scene/plays/PERF.md, one pair A1 and B1 against 0.5.0, about 30 minutes. The game stands in front of his screen and takes his keyboard, tell him by voice and in the chat before.
5. **How a run goes.** KUMM_ROOT=D:/work/ai_sandbox/KUMM in every shell. `.work/coord061/prep.sh RUN LANG VOICE` after lease, settings copy and switch, start19.ps1 in the background, two looks by route_load.py, then `.work/coord061/chain.sh RUN N FILE.play ...` with EXTRA="--voice V --copies PAIR", the end by route_end.py. A run lives 2100 s. Behind an opened page of the hero the System exit refuses, d20ru61a op217, then only route_end.py. A run that has fallen: route_recover.py.
6. **KRINIK's order of 18:05, [epic 88, phase 2a](plans/88_EPIC_game_automation.md).** play60 owns play.py, screen.lua, komp_evidence.py and their tests, he hands patches over, the operator applies them between runs. One request costs 295 ms, it was 931.
7. [Shore warning](testcases/reports/2026-12-30_coord49.md#shore-notice). All 212 region records and the relevant cell data match 0.5.0. No new boundary. Preserve the warning as technical evidence only.
8. **Owed:** one independent review of the kit as a whole, commits 8ed35adc to c3288df7, once, when KIT.play has passed to its end, house rule 31. The review of fa296995 is done, .work/coord060/review.md.
9. Folders to clean when PERF is done: F:/ai_sandbox/KUMM_TEMP/coord061, .work/coord061/{review_tmp,fast}, *.wav. Keep the recordings of d20ru61a and d20enfull61a until the page has its pictures.

KNOWLEDGE: EXP-0945 and EXP-0946, lines 18 to 20 of [the Oblivion route](games/OblivionRemastered/ROUTES.md), the first paragraph of [ROUTE_EXIT](testcases/tools/komp-scene/ROUTE_EXIT.md), the run chain in PROJECT_ARCHITECTURE_INTERNAL_MAP.md, rule 48 on the kit of basic actions.

## 30 December 2026 · Coordinator 48 to 49

**Release 0.6.0 today.** [Owner decisions](PROJECT_HISTORY.md#release-method), [rules 63 and 64](HOUSE_RULES.md#the-release-gate-stays-short), [current decision table](testcases/TC_komp060_release.md#release-decision). **15 groups open at 18:01 Minsk.** The previous count of 12 omitted the three edition/language launches. The old 99 counted detailed variants, not release blockers. D20 is frozen. Only crashes, lost data or items, blocked quests and failure to start justify another build. Leave cosmetic #49 for the next version. No publication, player reply, new helper or network change without KRINIK's decision.

1. Take over the integration shift per AGENT_GUIDE.md. Acknowledge coord48 b9d1c3d2-d661-406b-ae36-9dbec759c083. Join as coord49 [komp_integration]. Restart the player watch from 2026-12-28T21:00:00+03:00 and check the phone pages. No pending owner question. The KOMP launcher is 0.6.0, public pack still 0.5.0. Keep launcher and pack links distinct.
2. **There are two complementary roles by direct owner order.** Coordinate with Claude coord061, 78a980aa-9501-430c-b302-342b3c00e6f2 [gameplay], the only operator of the game and stand. He also directs play60, c90cf7c6-2e1e-4eb9-a207-e68f89c381bb [play_cases], feature/play60 in .work/ft_play60. Their queue is M36, shared tour, M37 and D0, then launches and performance. At 18:01 Minsk coord061 took kumm-pack15 for d20ru61a. Ask for the latest results and game state. Never start, attach, pack, install or run heavy checks beside them. Do not start a successor for their shift. The previous three helpers and coord060 are closed.
3. **First integration task:** prepare the guarded Fixed launch verification for the actual d20 catalog. Use .work/ft_routes47/testcases/tools/komp-scene/FIXED_D21.md and the three files at 11b3b9af as a reference only. They are bound to an unbuilt d21. Verify d20 and its counts EN 53/125, RU 64/136, current receipts, backups and negative cases on copies. Hand to coord061 before the edition window. Never use the Full guard on Fixed. Complete the other three launches with him and check the pages while gameplay proceeds. Read rules 48, 63 and 64. Use play.py with short .play cases, no separate NPC or scenario clients. Use jump within one world. Use game and widget replies for text and control. Preserve the title and exact load reviews. Select media by eye.
4. **Do not rerun known cases.** [Installed d20, both real launcher rounds and static audit](testcases/reports/2026-12-30_coord48.md) and [quest and room observations](testcases/reports/2026-12-30_coord060.md). Run `python -B -I -X utf8 testcases/tools/komp_evidence.py status .work/komp051/d20`. static48_full13 covers 155 dependency entries on d20. Also retain the original game build and asset index. For a relevant change use komp_static48.py and recheck the inputs. The #36 no-key inspection and dialogue passed. Use one real key ending, not two. After static checks one live inventory transfer D0 suffices. For #28–30 the first Fort Magia and forest draws were vanilla. Compare the next actual observation to the mod-specific subject. One matched foreground measurement versus 0.5.0 includes frame time, memory and save growth. Keep the 30 s holds. The static scan covers parsed fields only, the proximity list is a review queue. Never replace the public launcher or modify network settings.
5. The installed Full RU SynthVoiceRu d20 is unchanged, 901 files. Catalog db5d91377e27c16f8265782e8609668e6c3c73daacceb7511b25dcbc67287bcb. Last private receipts .work/coord47/pair20 ca0c82373de1be77af9b3bf7b1e08bc9d2baaaa00aec7a371087a5f067d7c825. Revalidate each use. Keep 64 originals, 18 saves, two retained settings backups, all controls and sources, .work/coord47/pre20 and prefs19. Spent labels d20ru48a and d20ru60a, coord061 owns any later labels. D needs >122 GiB before Play, 120 throughout. Private source .work/ft_060_d16 at 44e0dd8, github child 0b4e8f5. Both pushed to actual GitHub 0.6.0 branches, no merge to main. Guard against private URLs and data.
6. **Delivery ready for review, not published.** Preserve F:/ai_sandbox/KUMM_TEMP/stand48_d20_hx4jyc3s with delivery, manifest e6d70b58 and rounds_wzfsiyy4. Preserve stand46-d19-xvvsco2_. Read .work/coord48/media/{REPORT,GUIDE,COVERAGE,ISSUE49}.md and the two separate patches. Clarify restored graphics settings in both languages and reassess 33 open media placements under rules 4 and 42a. For 0bfef07f inspect the d20ru47a 0225 original before any new Wool-Watcher picture. Use a valid approved capture for Media-for. Do not patch the rehearsal's pinned notes in place. See .work/ft_pair47/testcases/tools/komp-pair47/PAIR.md#notes-only-revision. Both language buttons and downloads need a final check on the actual revision. Keep both 0.5.0 links live until authorization. No tag or publication in autonomy.
7. Closed helpers' handovers are under .work/handovers keyed by the IDs in [the previous shift](PROJECT_HISTORY.md#30-december-2026--coordinator-47-to-48). Local branches pair47 80e36850, routes47 11b3b9af and vision47 9ffc1ade. Keep them and the private inputs. Integrate selectively, preserving the newer root play.py, game_route.py, route_agni_visit.py and agni_setup_text.json. #49 isolated sources in .work/coord48/names/next48.patch are deferred. The patch was applied and verified in memory, then reversed. No d21 was built or installed. Coord060's independent review is for coord061. Preserve unrelated work on filming and review 43.

KNOWLEDGE: EXP-0943 and EXP-0944, the [static evidence](testcases/reports/2026-12-30_coord48.md#static-audit), [game notes](games/OblivionRemastered/ROUTES.md), [automation notes](testcases/GAME_AUTOMATION.md) and private 132_instances.md. Shared test ledger includes inherited entries and scripts already run. No blanket waiver. Track the next player checks through the short decision table.

## 29 December 2026 · After coordinator 43 · Full 0.6.0

**[Priority after the owner's question at 23:29](PROJECT_HISTORY.md#29-december-2026--pause-after-coordinator-43). Start with independent quest work.** [Closed on 29 December at the owner's request](PROJECT_HISTORY.md#29-december-2026--coordinator-43-closure). No successor. Weekly Codex meter reached 100% at 23:29 Minsk. Check availability before another protected run. [One independent review of shift 43 authorized on 30 December](PROJECT_HISTORY.md#30-december-2026--independent-review-of-shift-43). No other helpers, player replies, release or network changes.

**Installed d17 Full RU SynthVoiceRu passed the ordinary hearth-room exit and a dry 1.29 m walk.** [Exact evidence](testcases/reports/2026-12-29_coord43.md#installed-door-run). The initial developer travel reached water before entry. The one setup move to the verified deck was before A-in only. A-out worked without a rescue. After a step back to A, the game knew the destination but the screen said only Дверь. Reacquiring focus did not restore the title. No activation on a mismatch. Game closed and the automatic guard verified all 64 originals, 51 settings with seven absences, 901 files and paired receipts. Lease FREE. Keep d17 installed. No added trial library.

1. On the next authorized shift follow [the shift procedure](AGENT_GUIDE.md#the-coordinators-shift). Coord43 left the board. Feedback watch stopped, checked 23:05 Minsk from 2026-12-28T21:00:00+03:00. Restart from that date. Check phone pages. Both 0.7.0 helpers stay closed per [the owner](PROJECT_HISTORY.md#29-december-2026--close-the-two-helpers-now).
2. [Containers](bugs/325_komp_settlement_quest_containers.md) and [Agni](bugs/326_komp_agni_journal.md) first. Use [d17 evidence and branch order](testcases/reports/2026-12-29_coord43.md#quest-preflight). Start on the Waterfront, prepare original recipients and non-Anvil copies independently. Keep only the two actual inn copies behind verified access. Do not reopen [completed storage checks](PROJECT_HISTORY.md#29-december-2026--keep-the-completed-desk-checks-closed).
3. [Anvil 327](bugs/327_komp_anvil_exit.md) remains partial. No proof of a blocked entrance or widespread defect. [Two writers](researches/oblivion/anvil_door_title.md) explain what to observe if the prompt recurs. Keep the lawful access, HUD and contact checks. Verify A-back and B on the relevant visit. [Operator notes](testcases/reports/2026-12-29_coord43.md#next-session). Keep drink pictures, English spell confirmation and Rumare release copy pending. Preserve 446 images, d1642ruamber op026 and d17 photo bindings.
4. [Plan 189](../OblivionRemastered/plans/189_EPIC_next_versions.md) and [June inventory](testcases/reports/2026-12-29_coord41.md#june-inventory). Upgrade from 0.5.0, both editions, languages, voices, performance and release checklist remain open. [Weights unchanged](PROJECT_HISTORY.md#29-december-2026--lighter-gear-withdrawn). Preserve sibling plan 104 and engine notebook edits. Future 4854 and 2565 still need work.

Source pair .work/ft_060_d16 and github on feature/060-integration matches both remote 0.6.0 tips, private 8259382 and public 91fe3b7. Only use their actual GitHub remotes. Keep d11 with both layers, d15, d16, coord41 backups, coord42 trial, coord43/back_d16, prefs_d16, the two retained settings ZIPs and all referenced controls. [Installation pins](testcases/reports/2026-12-29_coord43.md#build-and-installation). Reserve more than 122 GiB before Play, never below 120.

KNOWLEDGE: [Hidden stale title and dry A exit](games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), EXP-0936, [dock identity](researches/oblivion/anvil_height.md#matching-the-dock), [installation map](games/OblivionRemastered/GAME_STRUCTURE_EXTERNAL_MAP.md), [issue 37](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/37#issuecomment-8198241737). The shared ledger at 23:49 listed 1056 entries including other sessions and executed scripts. No blanket waiver. Next verify Agni and the five independent guild cases in play. [Closing checks](testcases/reports/2026-12-29_coord43.md#closure-checks). Cleanup of disposable coord43/town and stock, compiled local test, review thumbnails and temporary audio was blocked by policy. Keep the two backup directories, scripts, logs, d17 and original media.

Both closed 0.7.0 worktrees are local only. Keep .work/handovers/06f93b65-5b94-4f8d-bdbf-e8e654d1d40b (npc41, .work/ft_creature_generator, 47fcdc2/64c6156 tested locally, c00b7f0 registered.py unrun) and .work/handovers/90db0a41-4cda-4e6e-9a7a-06cfadf30bb3 (quality41, .work/ft_quality, 3d3c192, final classification unrun). Neither is installed. No live M1–M4/P1 or native generator acceptance.

Keep [earlier controls, paired trial, private handovers and recovery inputs](PROJECT_HISTORY.md#earlier-controls-and-retained-materials), including .work/coord40/doors40, drinks40, original media, the d11 source layers and all retained settings archives. Use [329](bugs/329_komp_two_stands.md) before another paired session. Keep the paired build out of ordinary play.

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
