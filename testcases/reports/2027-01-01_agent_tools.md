# Game agent tools · rolling trial · 1 January 2027

## Work

Follow [rule 66](../../HOUSE_RULES.md#tool-evaluation) and [the owner's comparison](../../PROJECT_HISTORY.md#1-january-2027--game-agent-tools). The KOMP developer remote remains primary. [Versions and references](../../researches/oblivion/agent_tools_2027_01_01.md).

- [ ] One working hour each as an initial interval across several tasks. Track use and idle periods separately. Carry gaps and pending assessments across shifts.
- [ ] Compare an actual log to reported identity, module list and counters. Check three relevant API symbols, a missing one and a retry.
- [ ] Exercise the local MCP protocol. Verify a known object, missing target and changes around travel, transfer and a UI action against the primary remote. Stop on lost identity or uncertain effects.
- [ ] Compare request latency, number of actions, cost, accuracy, diagnostic value and cleanup. No decision from one sample.

## Contour

Windows, UE4SS 4.0.0, installed Full RU d39. Separate Python 3.14 environments under .work/agent_tools for the two MCP versions. Only the developer stand may carry temporary plugins. Use the same lease, settings, save and receipt checks. Preserve clean sources, disable writes and arbitrary evaluation in UEBridge, scope its request directory to the project. Separate the native companion trial. No network listener.

## Runs

- 2027-01-01 08:46 Minsk · `python -m pip --python <absolute-venv-python> install --no-cache-dir --only-binary=:all: <local-package>` in two disposable virtual environments. Relative pip interpreter paths failed on Windows. The absolute paths worked.
- 08:48:12 · start 4piu on the actual log. `resolve_context(log_path=...)`, `search_api(query,'lua','v4.0.0',limit=2)` at 08:49:52 and `parse_log(path=...)` at 08:51:17. Rechecked at 08:52:18. First phase includes identifying the current game, documenting the API and checking the loader independently.

## Checks

Hygiene: v1.2.0 with mcp 1.30.0 and v0.2.3 with mcp 2.4.1 installed separately. UEBridge scripts parsed individually with luac 5.4.6.

Functional run: actual log of d39ruquay59d reported the correct game, version and build SHA 30afe5ff. Checked the matching upstream tag. ExecuteInGameThread, LoopAsync and RegisterHook found. Unknown query returned zero. Clean retry found RegisterHook. First request including download 4.5534 s. Subsequent in-process lookups rounded to 0.0001 s.

## Found

- parse_log took 0.0026 s and listed 18 mods. The same log additionally starts KompScene, KrinikOblivionBreath, KrinikOblivionDifficultySettings and KrinikOblivionManager by enabled.txt. log_parse.py recognizes a different message pattern. Preserve the independent list check.

## Traces

### Drawer in Withers Lodge

08:56:06 · held the lease, verified 64 originals, settings and absence of either trial plugin. Installed five checked files including an empty enabled.txt in the new UEBridge folder. The source copy in .work/agent_tools/staged/UEBridge has allow_eval and allow_writes false. `SEAT=coord59 bash testcases/tools/komp-scene/trial.sh start d39rubridge59e` 08:56:21. UEBridge started at 08:57:04. First request to the live game 08:57:40 · `ue4ss_bridge.server.hello()` 52.66 ms, version 1.2.0, protocol 3, 50 ms poll, both permissions false. Timings are end-to-end Python calls excluding startup. No frame-cost inference.

08:58:30 · world after 31.68 s still. The bridge returned the same pawn name as the game. A three-part batch returned the live pawn, its root and a separate missing-object error in 105.45 ms. A subsequent read and snapshot of RelativeLocation succeeded. LODGE_1 at 08:59:13 reached WithersLodge:805 after 32.72 s still. The bridge diff captured all three new coordinates. The actual pawn position rounded down agreed on all axes. One BP_ShadySam_C in the bridge. The remote also verified the base 11506 and reference DB20.

09:00:38 · LOCATE_10. The primary remote resolved neutral drawer A9D7, mounted base 515A. The UEBridge target returned BP_PCDrawerClutterUpper02_C, a material, normal and hit 186 cm away in 52.75 ms. DRAWEROPEN_15 at 09:01:22 and DRAWERPUT_21 at 09:01:41 confirmed one lockpick deposited and zero left on the player. UEBridge queried WBP_ModernMenu_Container_C and VContainerMenuViewModel before, during and after use. The model was present all three times. Widget count 0, 1, 1. A filtered snapshot drawerUI observed bIsActive true and the diff returned false after close, with the same widget path. Use the primary remote's IsActivated guard.

Local trace logs in .work/coord59. Keep the loader log and trace private. Media: no player-facing change.

### Other observations through 09:12

- 09:03:17 · target identified the upper bed, BP_UCDoubleBed05LR_C with the bed material. The primary remote also confirmed the Sleep action. No sleep accepted. 09:04:06 · no movement after a remote command to an unloaded non-persistent barrel. The bridge reported the exact same pawn coordinates in the same world before the primary timeout. Read-only confirmation cost 259 ms. No second input. 09:04:52 · four pairs, separate get and find 129.3 ms median, one batch 76.6 ms, stable identical results. These are round trips. No comparison to frame cost.
- 09:05 · `parse_log` still listed 18 and now missed the five enabled.txt entries including UEBridge. At 09:06:16, 4piu stdio resolved the real log and reported 23 tools. get_symbol identified that LoopAsync used by UEBridge is deprecated by UE4SS 4.0.0. The installed version still runs it.
- 09:06:53 · UEBridge observed one active SaveLoad widget after the direct diagnostic travel failed. The primary remote had already stopped on a dead hero. Exit 0 at 09:07:36. 64 originals, 903 files, settings and both receipts verified. Continued with UEBridge on d39rulodge59f from 09:08:12. Count the restart interval separately.
- 09:09:05 · Windows stdio client reported 26 UEBridge tools. My forced PYTHONUTF8=1 exposed a decoding error in the tasklist reader. list_snapshots still worked. With PYTHONUTF8=0 and PYTHONIOENCODING=utf-8 for the child process, the same request at 09:09:30 reported the game running and 52 ms round trip. Zero snapshots survived the restart, as expected. No OS settings changed.
- 09:10:22 · LODGEFRESH_1 through the protected Play route deposited one lockpick in A9D7 and marked the merchant only with 37. UEBridge independently resolved the same dresser class after closing at 09:11:33. RESTLODGE_29 left for TestIst4 and starts the clock. Plan a guarded quick save and a separate gold marker after saving. On reload require no marker and no duplicate item on player. Travel via Bruma exterior to avoid the [ambiguous interior](2027-01-01_coord59.md#paid-homes), then check both containers and retrieve the item.

### Storage across load

09:13:24 · reached day 12 hour 11.28. `python -B -X utf8 testcases/tools/komp-scene/trial/lua_once.py d39rulodge59f 40 testcases/tools/komp-scene/trial/quick.lua save` after the sealed original matched. At 09:13:30 the save changed to 298,413 bytes with stable digest prefix 4625327C17AB32. TOKENLODGE_41 changed gold 0→73. Rechecked backup and new digest. Op43 load at 09:13:54, log confirmation 09:14:01.94. UEBridge read at 09:14:36.85, three differences of less than 0.001 cm. Treat small float changes separately from exact balances. RETURNLODGE_44 by Bruma exterior removed the ambiguous-return risk. The gold marker was gone. One lockpick in A9D7, zero in DB1D. The real Take action took 1.11 s and returned exactly one to the player. No copies remained in the drawer. [Issue 41](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/41) updated and read back 8274720932. No claim for sleep, every cupboard, a cold reload, or sales.

Media: Full RU d39, both live ray flags 1. d39rubridge59e drawer_4k.webp op038 is the clearest evidence of the dresser and label. Candles and an unobstructed pair of drawers. Keep for the RU storage note. upper_bed.webp shows the visible prompt and the full headboard. In d39rulodge59f deposited.webp has similar framing at a lower resolution. Keep the existing wide shot for the house.

09:21:13 · 4piu parse_crash on four private KOMP runtime XML files. Independent read confirmed matching thread names and stack counts of 20, 48, 47. The first includes the known offset in [333](../../bugs/333_komp_shutdown_cell.md). Both readers rejected the fourth XML. No crash was induced. Hot calls 0.89–1.15 ms excluding process startup. 09:22:10 · installed the pipe package first in a scratch directory with a copy of mods.txt. No warnings. A live connection correctly failed with no companion running.

### Play summary

The [OpenCV comparison](../../researches/oblivion/agent_tools_2027_01_01.md#local-measurements-before-the-bridge-trial) uses the current catalog in visual_catalog.py. The theft reticle has a 16 by 16 sample. At the same geometrical match score the color check still rejects the white control.

09:16 Minsk. `python -B -I -X utf8 testcases/tools/komp-scene/route_timing.py --changes .work/plays/d39rulodge59f/RETURNLODGE_44.jsonl .work/plays/d39ruhomes59c/SHIP_310.jsonl`. Read the 0→1 player and 1→0 drawer counts, the hero's death and the exact stop in the separate file. Exit 1 for a recorded stop. Six checks in test_route_timing.py passed after the missing import failed on the old version. Original closed-run mode read 34 replies at median 295.052 ms on d39rubust59a.

09:16:53 · replayed 36 actual d39 logs from this shift together. The original 361,342 bytes became 20,988 output bytes. Compared every one of 250 successful numeric and cell checks to an independent extraction retaining changes of value. All nine stops, including three deaths, stayed visible. One process including startup took 188.4 ms. This measures the reduction in text, not time saved by an operator. No game call. Missing logs, truncated JSON or a trailing pending screen cannot indicate success.

### Barrel and fence

09:17:20–09:27:41 Minsk, d39rulodge59f · `SEAT=coord59 bash testcases/tools/komp-scene/trial.sh play d39rulodge59f 68 .work/coord59/SHIPINN.play`, then SHIPTAKE_88, SHIPAWAY_101 and SHIPVERIFY_111. From the interior `go coc AnvilTheFocsle` require 308C9, near 4E86, dry and enter to «Дверь: Абесинское море». Require AC25 and dry. On this loaded quay only, `jump player.moveto {OuterSuburbs_AIO:4E8A} -85 0 70`, dry, turn and aim. Verify reference and neutral prompt. Both visits passed. Avoid the direct long console routes. Direct MoveTo from an interior to 4E8A (flags 0) did not load anything. Remote positioning to the persistent door left the disposable hero below the boards.

At 09:20:11 one ordinary Take transferred one key, 4E8B. Left to TestIst4 and advanced to day 24 hour 11.43. Returned by the same inn door, opened the barrel again. The only visible rows were sandals and cloth. The player still had one key, barrel zero. UEBridge reported two different runtime actor names, the primary remote kept the same 6B004E8A. No independent proof of a cell reset at the dock.

FENCE_140 after returning to the deck resolved the barrel from a different angle. FENCE2_149 at 09:26:10 · offset 97 -1 70 reconstructed the obstruction. The final prompt still said «Бочка» but identified 6B004D75 instead of 6B004E8A. The primary remote refused. UEBridge's target operation identified SM_Bloatedfloat_Fence_A005 at 68.79 cm in 106.56 ms. The deck control returned the barrel mesh at 124.98 cm. No interaction attempted. Op165 end, exit 0 at 09:28:17, originals, settings, receipt pair and 903 files verified. Under lease compared all five temporary files, moved the exact UEBridge folder back to private staging, reverified originals and installation, FREE at 09:28:30.

Media: Full RU d39 rays 1/1. .work/plays/d39rulodge59f/quay_4k.webp op139 clearly shows the entire barrel and deck in daylight. Save as a diagnostic view only, to avoid revealing the key location. railing.webp frame 2092 confirms the wood between the hero and the barrel. No replacement of the earlier inn illustration.

### Isolated pipe session

09:31:07 · protected d39rumcp59g after removing UEBridge. No old UE4SSMCPBridge or pending recovery. Verified settings and saves. The staged template has a native DLL. Unsigned, no source for the native binary in the tag. Local Defender custom scan returned 0, SHA-256 f92fbd179877283973bb24c629d249f37bffd8ef458939d37cb01dbc4911a598 matched the release checkout. This does not establish safety or binary correctness. No secrets in reports. Installed only three files of the isolated template with enabled.txt. The real mods.txt was left alone. No untrusted Lua commands. Compare live metadata with the existing remote. Continue the trade check from .work/coord45/drinks45/BUY46.md using the actual d39 order and a fresh profile. Require actor and stock identities, refusal on protected items, wallet and item counts, and verified return before a purchase claim.

09:32:15 · wait_running_bridge attached in 23 ms. It reported UE4SS 4.0.0 and UE 5.3. The actual UE4SS log recorded connection. Existing 4piu cache separate from game files. No trial plugin belongs in a release.

### Agni

09:33:35 Minsk · d39rumcp59g, held 31.77 s. `SEAT=coord59 bash testcases/tools/komp-scene/trial.sh play d39rumcp59g 1 .work/coord59/AGNI.play`. The bridge identified the same player as the primary remote, returned zero dialogue windows, one inventory view model and one player. Five repeated hero lookups returned the same name and five distinct handles, 30.93–46.33 ms. Metadata listed 354 properties and returned a page of three. After entering the inn, the first two player handles still resolved to the current full name. No inference for other actors.

AGNI_1, AGNITALK_32 · legitimate doorway, actual seller 6C0020DC on 6C0011E4, appearance 000234B7. Verified player gold 100, no key, no drinks, stage 0. Bridge found one BP_Emfrid_C and a new dialogue view model and widget. Trade46 at op041 refused before interaction. Op042 visible tree had no named trade button. Metadata identified ButtonsVisibility. The bridge's versioned docs exposed StructProperty.GetStruct() and UStruct.ForEachProperty. Read only the seven reflected flags of LegacyDialogMenuButtonVisibility and the exact speaker. All seven false at first contact, after AGNIASK_43 and before declining the quest.

AGNISTORY_59, AGNIWHERE_76, AGNILATER_89 · chose the displayed refusal on the test slot. The world returned. The last menu model still existed with bBarter true, bGoodbye true and no name. AGNIAGAIN_97 stopped before input because stage was still 0 rather than the hypothesized 5. AGNI0_98 confirmed stage 0 and the unaltered purse, then reopened the conversation. All seven flags false again, including after the greeting. No purchase or forced service. Use another supported merchant on a fresh save. End op104.

Media: d39 Full RU, rays 1/1. agni_contact.webp 0514 shows Agni sweeping with a clear prompt but little headroom. Keep the existing wider tavern shot. No release image for the internal button state.

09:41:40 · end op104 after the second refusal. Exit 0, 64 original saves, settings, 903 files and both receipts verified, lease released at 09:42:16. Kept the isolated pipe plugin for the next trial only.

### Wawnet

09:43:03 Minsk · d39runerussa59h, protected Play from the matched fru1 slot, same isolated trial plugin. Before any new lookup, a player handle from the previous process gave an error. Reacquire on every start. The earlier Wawnet evidence used a different catalog. Read actor and cell again on d39. The seller must be Nerussa 000BB9CC, native base 000BB9CB in 00031349. Keep SQ08 zero and no wine, quest mead or prior ordinary drinks. Only prepare 100 gold on the empty disposable purse. Stop before buying on a stack, ambiguous seller, stale quote, different price or unverified control. No entry into vendor storage. The existing trade46, barter46 and return46 Lua actions use the Nerussa localization from nerussa46.py. They run through the primary remote with the active d39 identity. The old d19 launcher and fixed receipt must not be used.

09:45:12 · fresh world, 31.69 s still. WAWNET_1 · prepared exactly 100 gold from zero. Confirmed no drinks, SQ08 zero and no Shadowbanish Wine. Matched native actor and prompt and one BP_Nerussa_C via the pipe. Night, about 02:04. Actor hidden=false and mesh visible by property, but no seller visible in the first two camera views. WAWTALK_19 · one Talk sent 09:46:56, the 8 s observation timed out. The pipe saw the actual speaker. WAWCHECK_40 confirmed an active dialogue without another Talk. The service flag remained false. NERUEXIT_42 closed without choosing a topic. The seller was visible in the dialogue and afterwards in another position. Cause of initial absence not established.

09:48:42 · independent daylight observation after leaving the conversation with unchanged SQ08 and 100 gold. WAWDAY_51 advanced ordinary game time to day 1 at 11.22 through the shared clock control. WAWTALK_61 stopped before input. The title still matched but the seller had moved. WAWFRESH_74 grouped approach with the real use. The pipe reported the exact speaker and bBarter=true. Op084 inspected a single active dialog_barter root. Op085 used the primary remote to open it. Op086 verified the visible buy side and all 19 rows. The alternate read confirmed all three names, counts and icons by inventory index. Two ales, eight beers, twenty meads. No singleton. Declined to buy any stack. Op087–091 reviewed and left the shop and the dialogue. WAWCHECKOUT_92 · world, no wine, SQ08 zero, all 100 gold and no drinks. No purchase claim. The night and day checks differ in state as well as hour.

Media: Full RU d39 with both ray flags 1. In d39runerussa59h, frames 0259 and 0331 show the initial prompt without a visible seller. 0404 and 0488 show her in dialogue and after. Discard the cropped view at 1029. Op097 look_at.lua -224 2713 1021 based on the actual actor position produced the better view neru_eye_4k.webp op100, face and upper body clear. Keep as diagnostic evidence. The active offer checks come from the widget tree.

### Pipe observations

The UE4SS-mcp v0.2.3 server showed an inactive message widget alongside active trade. Select by state, never by class count alone. After restarting the game old handles had to be reacquired. The same number obj_00000001 subsequently identified Nerussa rather than the previous player. Keep handles inside one game session.

09:50–09:53 · literal Cyrillic in exec_lua failed to match the live strings. A lookup by the three known numeric inventory indices returned the right names and icon paths. In the vendor code bridge.py serializes using ASCII escapes. The companion's decode_string maps escaped codes above 255 to 63. Tested a process-local serializer with ensure_ascii=False only on ue4ss_mcp_server.bridge.json, keeping the original decoder. Alternating original and UTF-8 twice each on seven inputs recovered all 14 UTF-8 round trips, including quotes, Cyrillic and a non-BMP character. Beer passed in both. The original lost all six other strings in both runs. Checked one live actor identity in Cyrillic as well. No third-party code or system setting changed. The default client still has this limitation.

09:54:20 · same Lua file .work/coord59/identity.lua, two protected warm-ups then three ABBA pairs of pairs. BP_Nerussa_C_2147474915 and 000BB9CC identical in all twelve measured answers. Our six calls in ms 419.98, 323.82, 316.27, 320.21, 419.39, 320.32. Pipe 22.87, 38.98, 19.84, 17.43, 16.10, 17.35. Medians 322.07 and 18.635 ms respectively. Python server module import 1.785 s. Measures warm end-to-end replies only. Separate contracts, the primary checks identity and evidence. No frame-cost, full-route speed or production adoption claim.

## Verdict

INTENT: route_timing.py measures operations on a closed protected run. Epic 88 also needs a concise way to see what changed during a play. Add a read-only option for play.py logs and leave the original timing mode and result checks intact.

At 09:54:43 the primary tool ended d39runerussa59h via op109. Exit 0 at 09:55:15. Verified both retained settings archives, 64 original saves, both receipts and all 903 installed files. Compared the three extra files with d39rumcp59g.plugin.json, moved the exact directory back into private staging, repeated the checks and released the lease at 09:55:35. No trial bridge left in the game. Issue 48 progress comment 8275389899 read back.

Partial. Sampling continues. Keep the primary remote for every action and safety check. No foreground frame-time conclusion from the hidden desk.

### What the comparison can support

The eight runs d39rubust59a, d39rushort59b, d39ruhomes59c, d39ruquay59d, d39rubridge59e, d39rulodge59f, d39rumcp59g and d39runerussa59h all passed the closed-run timing reader. The primary remote handled 929 replies. Median ms by run in that order 295.052, 281.909, 288.346, 334.809, 288.596, 292.034, 291.504, 285.183. Time between game.txt and world19.json in seconds 112.1, 110.2, 109.5, 110.5, 110.8, 111.3, 110.2, 110.9. Different mixes of actions and one startup recording. These numbers do not isolate any speed difference between builds. The largest gap in the set was 129.921 s when the direct long move to the unloaded barrel never loaded a cell. In both successful approaches to the barrel, the primary went through the inn instead. A slow or absent reply never justifies a repeated click.

09:57:52 · used 4piu resolve_context, parse_log and search_log with page size two on thirteen preserved logs in .work/coord33/runs. The eight runs above plus d19ru46a, d20ru61a, d33rupacing56b, d35enkit57g and d35rukit57d. All thirteen gave the correct version and Git revision. The structured mod list missed every enabled.txt-only entry on every log, four or five per session. The page-by-page text search recovered all those exact lines. Every errors count was zero, even on d35enkit57g where two KrinikOblivionBreath summaries read faults=1 and faults=20. This field counts only specific error prefixes. Use the actual load lines and each mod's counters.

09:59:12 · checked eleven API queries against the cached official v4.0.0 Lua pages. GetStruct, ForEachProperty, FindAllOf, ExecuteInGameThread, LoopAsync, LoopInGameThreadWithDelay, RegisterHook, GetFullName, RestartMod and IsValid resolved. Source-file confirmation for all 16 exact candidate entries. GetFullName() without parent was correctly ambiguous. The game-specific RegisterSendClickedBarterIcon has no UE4SS entry. The first lookups and source comparisons took 23.2 ms from the local cache, median 2.83 ms over five warm repeats. A direct get_symbol requires the indexed spelling, including parentheses. search_api first.

### Repeating the trial safely

1. Keep test tools isolated in .work/agent_tools. Use bridge_env/Scripts/python.exe for littleRabbit94, mcp_env/Scripts/python.exe for 4piu. The sources are at ue4ss_bridge and ue4ss_mcp. Use the tested tag in each. For the latter set LOCALAPPDATA to the absolute .work/agent_tools/local in that client only. Never copy or print its per-install registration. Use stdio. Keep the launcher's mods.txt unchanged.
2. No live plugin remains. For a further UEBridge period, use staged/UEBridge (manifest .work/coord59/d39rubridge59e.plugin.json). For 4piu use staged/mcp/Mods/UE4SSMCPBridge (manifest d39rumcp59g.plugin.json). One at a time under the operator's lease after verifying idle state, no recovery, 64 originals, settings capture and verify. Refuse an existing target. Compare every staged hash to the manifest. Copy just that new plugin directory to the UE4SS Mods directory and recheck. Keep the same lease for the normal trial.sh start. Verify loaded state in the log. No entry via external tools without play.py identity and readiness. Restore and verify even on failure.
3. UEBridge uses UE4SS_BRIDGE_GAME_DIR pointing to the game Win64 folder and UE4SS_BRIDGE_DATA_DIR pointing to the absolute .work/agent_tools/requests. Require a clean inbox and a new confirmed handshake with both permissions false. The private stage points to this machine's exact request location. Never package it. Check the first hit with targeted_actor, compare the actual name, cell and reference in the primary. For another language or restart, check the full current game identity again. Never reuse trial handles.
4. Close via route_end.py and wait for the trial to finish. Reacquire the lease after its automatic release. Verify retained settings, compare the five or three files with the corresponding manifest and ensure no extra entries or links. Move only that verified trial directory out of the installation to an unused private location. Run trial/verify_install.py d39 and route_fixed.originals, check the clean baseline, then release the lease.
5. Before considering a permanent integration compare a normal foreground route with and without the tool. A fast read does not measure overhead while waiting or a full test. Keep per-frame work out of the release.

### Archive and failure controls

10:01 Minsk · parsed the eight d39 texts (1,402,782 characters) already in memory. Combined parse_log with search_log for the secondary startup lines, then compared *names* with a direct extraction of both UE4SS startup formats. All eight lists identical after merging, 22 modules on four controls, 23 on four bridge sessions. Median across five runs 15.07 ms with both MCP library functions and 5.11 ms with targeted extraction. Keep the existing direct startup check. The tool's useful distinction is interactive discovery. After removing the trial plugin the offline tools still worked and wait_running_bridge(timeout=1) correctly returned disconnected after 1.002 s.

10:02 · one-row pagination returned the same 45 load lines as direct matching. Search on the breath counters recovered 62 summaries across those eight runs, all zero faults, against the two known failing d35 rows. See .work/coord59/callbacks59.json. This does not cover cold setup duration. The temporary 223,346,688-byte trace was removed after preserving the aggregate xperf reports. The client trees, environments and isolated stages currently occupy about 90 MB.

10:03 · also checked the returned line numbers for all 36 secondary module launches, 62 breath summaries and 45 loading completions on the same eight logs. Exact match to the independent search. Serialized response sizes were 4,740, 10,711 and 4,820 bytes. Store the short facts and preserve the original logs locally.

### Duration and recommendations

The unit of evaluation is an interval of ordinary project work with a tool, including investigation, checks of its answers and documentation. These are elapsed work periods, not continuous invocation time. Installation, restarts and the pauses below are excluded. Both tools can contribute to one interval when the work compares them.

- UEBridge · 08:57:40–09:06:59 and 09:09:05–09:27:41. Total 27 min 55 s. Resume for at least 32 min 05 s across additional tasks. The exact collision component and grouped observations were useful. Keep it as a removable diagnostic trial. Do not decide on adoption before the remaining interval and a matched cost check.
- UEBridge, shift 60 · 10:16:41–10:20:40 and 10:28:43–10:34:20, the work on the [missing stones](2027-01-01_coord60.md#stones). 9 min 36 s, 37 min 31 s in all, at least 22 min 29 s remain. Handshake 104 ms, two batches of 53 ms. It counted eleven BP_WelkyndStone_C and one BP_VarlaStone_C behind the return, as many as the census of the remote, and its `target` named no hit while the hero stood before the empty holder. Right answers, and none the remote had not given before. The cause was found by near, cost_census.lua and placeatme of the remote. Procedure of the two copies: .work/coord60/bridge.py in and out, both compared by five digests.
- 4piu · 08:48:12–08:53:43, 08:57:40–09:06:59, 09:09:05–09:27:41, 09:32:15–09:41:40 and 09:43:51–09:54:43. First five periods total 53 min 43 s. Archive checks and assessment from 09:57:52 to 10:04:10 brought this to approximately one hour. The final stdio call after cleanup resolved the archived log and API, then correctly reported no live game. This interval covers documentation, diagnostics and consumer checks. Only the two pipe sessions used its live game plugin.
- Retain 4piu's isolated offline client for version-specific documentation, searchable source lines and first-pass crash triage. The structured mod list and error count are insufficient for acceptance. Keep the primary startup checks. The pipe offers faster warm reads, which merits comparing a persistent transport for our remote under the same safeguards. Keep the native plugin out of normal play. The unsigned component, input encoding limitation and unmeasured foreground cost prevent any recommendation to include it in the runtime.
