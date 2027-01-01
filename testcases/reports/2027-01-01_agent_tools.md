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

## Verdict

INTENT: route_timing.py measures operations on a closed protected run. Epic 88 also needs a concise way to see what changed during a play. Add a read-only option for play.py logs and leave the original timing mode and result checks intact.

Partial. Sampling continues.
