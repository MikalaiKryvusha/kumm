# Two-copy feasibility · single and concurrent logic tests

## 1. Work

29 December 2026, 13:26 Minsk. [OWNER] «Если например, тестировать логику нужно. Графика не важна. Ставить 1080p, минимальные настройки графики, два виртуальных рабочих стола, два дев пульта. Может могло бы получиться?»

The initial measurement covered one process. [Updated order at 15:11](../../PROJECT_HISTORY.md#29-december-2026--two-concurrent-logic-stands). Permit the second Play in launcher debug mode. Keep ordinary Play and all installation changes protected. Compare useful parallel work, available RAM, charge, dedicated and shared graphics memory.

### Save selection

The current target is 1280×720 from startup with the lowest graphics settings. Verify actual texture resolution controls, memory and the window dimensions. The older 1080p data remains a baseline.

- [x] One ordinary Play allowed. Reject duplicate ordinary Play. Accept the second debug Play from the same directory. Check for an independent process and window. Do not satisfy the waiter with the earlier window. Keep third launch, cancel-other, update and removal blocked.
- [x] Exercise the production launcher path on a private pair of desktops with the same installation. Compare time for matched independent logic actions in one and both. Reject mixed channels. Verify restoration after both processes exit.

Apply the [29 December clarification](../../PROJECT_HISTORY.md#29-december-2026--test-save-selection) from 13:55 Minsk. Explicitly load a known full manual slot on subsequent tests. Preserve the file, hash, hero, version, place, conditions and expected state with its test. Check the loaded state. Refuse an autosave, quicksave, latest slot, Continue, duplicate, stale or partial match. Never confirm a different selection on retry.

Test sessions may suppress autosaves temporarily. Verify restoration of the original preferences and saves on exit. Shared autosave output alone does not decide whether two instances are feasible. Use separate pults, desktops and manual output slots. Keep one coordinator lease through both exits.

## 2. Contour

Windows 1.512.105.0 Full RU d15, guarded hidden Play, normal load then transient 1920x1080, requested low scalability and 30 FPS cap. One static exterior, no performance claim. Verify actual size and flags after at least 30 s.

## 3. Runs

2026-12-29 13:30 +03:00 · `python -B -u -X utf8 .work/coord33/shore37.py prepare d1537logic`. Use start and cleanup on this label only.

## 4. Checks

Hygiene: meter negative controls and process identity.
Functional run: 13:30–13:35 +03:00. Start and cleanup with the same runner, PID 30652. `python -B -X utf8 .work/coord37/logic.py <n> <action>` ops 001–003 normal graphics after 32 s. 004 requested low groups, windowed 1920x1080 and cap 30. 005–007 after 30 s confirmed 11 float reads of zero (ten verified groups and an unconfirmed Landscape key), unchanged camera position, cap 30 and reflections disabled. 008 returned the standard Documents save root. 009 normal exit. `python -B -I -X utf8 .work/coord36/lake36/pid_meter.py 30652 --started 134430138438089906 --count 33 --interval 1` in the low phase. Earlier sample set used count 105.
- [x] Actual window 1920x1080 confirmed by capture dimensions. No claim about internal render resolution, actual FPS or a cold start on low.
- [x] Low phase, 33 observations over 32.08 s. Process working set 12.15–13.29 GiB, private commit 18.74–19.93 GiB, dedicated GPU 7.48–7.51 GiB. System available RAM 3.49–4.87 GiB, available commit 13.02–15.13 GiB. GPU free 6002 MiB via nvidia-smi during the interval. Working set was still growing. These are sample bounds.
- [x] Exit 0. 64 originals, receiver, preferences and 899 hashes verified with both d15 receipts. Lease FREE at 13:35.

## 5. Found

- The launcher refuses another running Oblivion instance. Private user path arguments are rejected for the OBSE launch route. Two desktops alone cannot isolate files.

## 6. Traces

Media: diagnostic only, d1537logic/time.txt on the private recording drive. Low settings unsuitable for release. Local .work/coord37/startup.jsonl and low1080.jsonl. Startup series starts 22.5 s after process creation. The switch is between the series, no measured transition.

## 7. Verdict

Partial. At the original 1080p checkpoint there was no headroom for another comparable process without paging or eviction. A cold low launch with independent profiles would be a different test. No second process started. The actual release guards are identified below.

## Debug launcher · shift 38

InstallTransaction.cs belongs to the earlier launcher. The released 0.6.0 build uses KrinikOblivionLauncher.cs Play, KrinikOblivionInstall.cs Launch and KrinikOblivionStart.cs Look. [Order](../../PROJECT_HISTORY.md#29-december-2026--two-concurrent-logic-stands). Branch feature/logic_stands, cc1a809 over 1cafa40 in .work/ft_logic_stands. No release. The authorization is for team logic tests exclusively.

Hygiene: Built both executables with `python -B -I -X utf8 .work/ft_logic_stands/KrinikOblivionLauncher/build.py` and the same command with `--debug`. The latter alone defines DEBUG and writes the _debug.exe. The launcher sees KOMP_STAND_ID=B before Play. The original process must match the shipping executable under the same game root. The operation lock remains. Only startup, window detection and cancellation treat the first process separately. Normal installation and update guards still see the full list. One launcher at a time. Start B after launcher A has exited, with game A still open.

Functional run: 29 December 15:19–15:21 Minsk. The current pack publisher refused synthetic old manifests without their guide. Used the matching pack publisher from launcher-v0.6.0 for the disposable fixtures in .work/coord38/test_tree with the new executable 365edb009a63. `python -B -X utf8 testcases/tools/komp060_window.py .work/coord38/regular2 G` passed G1 and G2 in RU and EN. `python -B -X utf8 testcases/tools/komp060_start.py .work/coord38/startup S1,S2,S4` passed both languages. These check normal refusal, other folders, window readiness, cancellation and retry, and returning after a failed startup. A simultaneous initial fixture exited early while LauncherInstance was occupied. Serialized subsequent tests.

At 15:22 `python -B -I -X utf8 .work/coord37/art37/play38.py` passed. At 15:23 `python -B -I -X utf8 testcases/tools/komp_debug_pair.py --tree .work/ft_logic_stands --work .work/coord38` repeated against the actual binaries with synthetic clients. The original process 38044 kept HWND 62851152 during a normal B refusal, cancellation of delayed B 25288, successful B 35032 and third refusal. Both exited. Private debug_pair_747f02bd.log. At 15:25 art37 also verified distinct desktops and state directories, PID 33164 and 29108, debug_desktops_1e22f743.log. At shift 38 close, neither the pair nor its speedup had been observed. See shift 39 below.

Shift 38 handoff: .work/coord37/ports37/DUAL.md and .work/coord38/world38/DUAL.md. Integrate their independent receiver and meter with one shared protective wrapper. Verify cold 720p, texture controls and repeatable slot selection. Compare the same 30 independent observations on A alone and the paired interval A+B. Do not mix launcher fixtures, receiver doubles or the earlier low phase into those results.

## Shift 39

Goal and acceptance. Compare completed hero, inventory and menu checks per wall second through actual Play under the [logic-only order](../../PROJECT_HISTORY.md#29-december-2026--two-concurrent-logic-stands). The current game is Full RU SynthVoiceRu d15, Steam 1.512.105.0. Use the same fru1 manual input, original cell, stationary hero at 811 77 -55, HP and MP 80. No combat, time or weather changes. Retain the single process case even if a second process cannot finish.

INTENT: the prior guard recovers on one exit. Two debug clients share Saved. The guard must retain its snapshot until all launched processes have exited.

FORK: separate restores would risk writing over a running game. Use one seal and one recovery. See [324](../../bugs/324_komp_stand_restore.md), [328](../../bugs/328_komp_manual_entry.md), EXP-0927 and EXP-0931. One window proves only its own process.

- [x] Confirm assignment, current profiles, active team and standby state. Watch player feedback since 28 December 21:00 Minsk. Check private pages.
- [x] Check the actual launcher hash, Defender, installation, 64 originals, extra preferences and disk reserve. Cross-check two private desktops, generation separation, a lost process and interrupted startup. Check guard refusal and recovery on disposable files.
- [x] Apply both temporary INIs before Play. Verify title and settled world settings using registered CVars and actual client size. Record texture controls separately from physical residency. Confirm each exact load dialog independently, hold 34 seconds from fade and verify entry. Stop on missing evidence, retain the failed request, never retry it.
- [x] Run 30 checks on A before starting B. Inspect pressure and reserve at A, monitor both from birth, and count only matched replies with overlapping intervals over the full parallel span. Do not change paging or normal graphics. No FPS inference.
- [x] Confirm retained OS exits, one verified restoration, launchers, receiver, 899 hashes, original settings and saves. Keep the existing launcher outside the test unchanged.

Media: diagnostic test only. Follow each private client from title through the selected dialog to the loaded cell, fixed view during entry. Reject a foreign PID, blank or unreadable image. Stop capture before measuring logic. No release views at reduced settings.


### Cold start A · d1539a

Hygiene: 29 December 2026, 15:42–15:47 Minsk. Local Defender custom scan of the debug 338318e1c9aa… with -DisableRemediation returned 0 and no threats. Replayed the private ports37 dual, cold-recovery, archived manual, worker, compare and manual_dual cases. Two different hidden desktop names and two kernel exit orders verified with inert processes. Replayed world38 cold, INI, handle and interrupted launch. The operator test initially missed its scratch stop path and waited for an inert child. Added the path and bounded the wait. Four cases passed in 1.702 s. Replayed guard39 ok, between, alive, wrong, early on disposable trees. The wrong creation stamp refused as expected. Corrected the expected error text and re-ran. Test scripts in .work/coord39 and the two DUAL.md sources.

Functional run: 15:47:14–15:49:34 +03:00. Under kumm-pack15, `python -B -I -u -X utf8 .work/coord39/pair.py prepare d1539a`, then `python -B -I -u -X utf8 .work/coord39/pair.py start d1539a`. Installed Full RU d15, real debug Play, PID 25376. Real title REVIEW at 15:48:55, client 3840×2160, all ten readable groups 3, hardware rays and reflections 1. The landscape group returned zero with no number from the string read. Streaming enabled, global bias 4, local bias off, 256 MB pool, maximum 720 and cap 30 all read back. Both user setting INIs recorded 3840×2160 on exit. The unmodified settings save was still in place at startup. Runtime precedence requires separate evidence.
- [x] Refused the comparison. A received one acknowledged quit and exited 0. No load or B. Aggregate 125 is an aborted attempt. One 64-file recovery, camera preference restored, launcher and receiver restored, both receipts and 899 hashes verified. Released the lease.
- [x] Identify the effective cold settings, provide disposable test preferences before Play, then repeat both arms. Never interpret a missing variable as minimum.
Traces: private coord33/runs/d1539a, coord39/d1539a/guard.log, komp_remote/A/aa9e26c46d7771b8/cold.title.json. Media: private diagnostic title only. No release shot.
Verdict: actual early refusal and recovery passed. Paired measurement pending.



### Test settings overlay

Plan change after d1539a. The d15 backup contains a VersionNumber 67 SavedSettings string map. At exit the menu still held WindowMode 1, empty r.SetRes, TextureQuality 3, WaterRays 1, mixed 2/3 for the other quality entries. These saved values differ in part from the title runtime readings. Keep separate evidence. Use the existing [settings writer](../tools/komp-options/mark_settings.py) format and the test backup only. Validate the map size, require an exact round trip, edit only listed keys, verify all other data byte for byte. Preserve culture and bindings. No new settings in the owner's ordinary game.

- [x] Switch the disposable graphics map to the ten Altar low commands from the extracted DT_Modern_Settings_GraphicsQuality, window mode 2, 1280x720w, water rays off, no automatic saves. Verify window size rather than relying on [the engine enum](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/ApplicationCore/EWindowMode__Type?lang=en-US) alone.
- [x] Require the ten actual sg groups and cloth from DefaultScalability.ini PresetSettings@0. Correct the earlier 1080p statement about eleven groups. The earlier probe reported eleven zeros but only ten group names occur in the preset. Keep Landscape as a diagnostic and reject a nonzero result. Apply bias 16 from BaseScalability.ini TextureQuality@0 while preserving the smaller 256 MB cap. [Streaming reference](https://dev.epicgames.com/documentation/en-us/unreal-engine/texture-streaming-configuration-in-unreal-engine) consulted 29 December 2026. A bias affects eligible mip requests. It does not bound total VRAM.
- [x] Repeat title, manual load, 34-second hold and world checks on each arm. If the title disagrees, inspect early and settled readings. No late changes of quality. Compare preserved inputs, all 64 originals and state after recovery.



### Cold start A · d1539b

Hygiene: private preferences.py read back all 89 settings, failed on a truncated map, renamed key and absent language. The round trip is idempotent. test_pair.py four cases, cold39/test_cold39.py six cases, guard39/test_settings39.py ok, between, coldcut, drift. Verified a cut during the first INI change and independent recovery on scratch.
Functional run: 15:55:54–15:58:06 +03:00. `python -B -I -u -X utf8 .work/coord39/pair.py prepare d1539b`, then `python -B -I -u -X utf8 .work/coord39/pair.py start d1539b`. Manual slot and temporary settings 571518822284 applied once under the same seal. PID 9856, 15:57:25 and 15:57:32. The [runtime findings](../../../OblivionRemastered/researches/132_instances.md#cold-debug-play-on-two-logic-stands) confirm 720p, texture streaming bias 16, cap 256 and no rays. The ten sg groups remained at 3 with Altar texture and shadow set to 0. No load or B. Exit 0, attempt 125, stock 64 and extra preferences restored, 899 verified, lease released.
Traces: private coord33/runs/d1539b/A, coord39/d1539b/guard.log and UE4SS.log, komp_remote/A/a8269bbec3fd610f/cold.title.json. Media: title only, not for release.
Verdict: partial. Remove the duplicate sg assignments from Engine.ini SystemSettings, keep GameUserSettings.ini and the disposable save low. Compare early and settled runtime, with identical acceptance. [Unreal CVar priorities](https://dev.epicgames.com/documentation/en-us/unreal-engine/console-variables-cplusplus-in-unreal-engine) consulted 29 December 2026. A higher-priority writer may prevent a later update. The exact owner is not yet established.



### Cold start and second Play · d1539c

Hygiene: test_pair.py rejected the former duplicate sg assignment. test_native.py passed ok, between and drift on isolated PS guards. The changed constraint requires every group in GameUserSettings and none in SystemSettings. No relaxed runtime checks.
Functional run: 16:00:58–16:08:04 +03:00. `python -B -I -u -X utf8 .work/coord39/pair.py prepare d1539c`, then `python -B -I -u -X utf8 .work/coord39/pair.py start d1539c`. PID 20396 actual launcher Play on Komp88ff907313ea, early and settled title, inspected the named fru1 click, timestamp and Russian confirmation, `python -B -I -u -X utf8 .work/coord39/pair.py approve d1539c A`. Verified after the 34 s hold. Window 1280×720, sg groups 0, cloth 0 and all streaming controls confirmed in both phases. At 16:03:56–16:04:11 the 30 verified responses took 15.039 s, 1.995 per second. Actual system commit headroom 19.23 GiB and private A 13.19 GiB when the operator authorized B. Room for paging was distinct from free physical RAM.
At 16:04:48 debug Play B launched PID 21364 on Komp65e41f2e0393. Both OS processes present. At 16:06:02 EnumDesktopWindows and GetWindowThreadProcessId found B dialog 171182214, class #32770, title Error, thread 36900, Edit 239077974 with text “Couldn't launch 'OblivionRemastered-Win64-Shipping', game is still running”. A retained its real UnrealWindow. No private boot on B. The launcher's normal duplicate rejection was not this message. Confirmed B's exact OK button 73140296. A's quit was acknowledged. Closed the remaining debug launcher B window and stopped only its orphan Python observer 38724 after both games had exited. The observer had started waiting for a window after process loss. B exit 1 before boot, A exit 0. PS recovered 64 originals after both. Camera and levels restored. Both receipts, receiver and 899 files verified. Lock released.
Traces: private coord33/runs/d1539c/{A,B}, pair.json, coord39/d1539c/{guard.log,baseline.json}, private channels a2e9d426e6559c4f and bd73b4bc5f71b25a. Media: diagnostic only. The selected manual row and dialog are legible, reduced profile not suitable for publication.
Verdict: one real cold low stand passed this case. Second game blocked before engine entry. Do not report paired throughput. Identify the source of the refusal and the supported development route. Stop a waiting worker when its exact child has exited.



### Native Windows settings experiment

The first pair failed before world B. The [game settings read](../../../OblivionRemastered/researches/132_instances.md#cold-debug-play-on-two-logic-stands) identified its own concurrent-instance selection. Test only during the approved debug-mode comparison. Leave the executable, plugin binaries, launcher limit, normal start, loading path and production defaults intact. The same guard owns the already protected AltarWindows.ini and verifies its original two bytes at the end. On a changed input, lost owner, unknown run or populated file, refuse before mutation. Verify the one-write rule and tampered original on copies. Keep the two worker identities and actual load receipts, capture any B failure, require both kernel exits before restoration. Run d1539d only after both leases, all pins and free-space checks. Pressure must be observed throughout. No resident-memory or FPS conclusion from virtual allocation.



### Cold start and second Play · d1539d

Hygiene: test_pair.py five cases. test_wait39.py eleven cases including an exit before the receiver and a waiting observer. The operator now collects both OS exits independently. Instance profile applied only after the seal, protected by the same backup.
Functional run: 16:15:48–16:21:04 +03:00. `python -B -I -u -X utf8 .work/coord39/pair.py prepare d1539d`, then `python -B -I -u -X utf8 .work/coord39/pair.py start d1539d` and `python -B -I -u -X utf8 .work/coord39/pair.py approve d1539d A`. Correct manual row and dialog, verified 1280×720 and Low, A PID 30988. Single series 30 actions in 18.966 s. Second debug Play B PID 4780 reached its own refusal, no engine window. Captured independently on the correct desktop at 16:20:00 using `python -B -I -X utf8 .work/coord39/cold39/dialogs39.py d1539d B`. Closed its OK control, then its launcher. The worker no longer needed manual termination. B exit 1 and A exit 0 confirmed, 64 restored incl. original two-byte AltarWindows.ini, extras, receiver, both receipts and 899 files verified. Lock released.
Found: [329](../../bugs/329_komp_two_stands.md). The user settings path did not solve the duplicate refusal. It was present with the expected hash at 16:18:06. The saved claim does not imply the module read it.
Traces: private coord33/runs/d1539d, B/windows.json, coord39/d1539d/guard.log, A/aef02f573a10ff25, B/b8e59d8d627161eb. Media: the manual dialog was clear, stand-only recording.
Verdict: partial. Next isolate the native plugin config layer with a temporary one-entry development package. No changes to the installed stock PAK. Check every provider first. Remove only the new file with the recorded hash on idle and verify absence before handing back.



### Two loaded worlds · d1539e

Hygiene: reproduced a single stock config provider among 96 installed archives, verified the single-byte difference, one-entry package, readback, duplicate refusal and changed-target refusal. [Experiment](../../bugs/329_komp_two_stands.md).
Functional run: 16:24:44–16:34:56 +03:00. `python -B -I -u -X utf8 .work/coord39/pair.py prepare d1539e`, then `python -B -I -u -X utf8 .work/coord39/pair.py start d1539e`, `python -B -I -u -X utf8 .work/coord39/pair.py approve d1539e A` and the same for B after the inspected separate confirmations. Both manual fru1 loads gave 811 77 -55, 80/80. Both clients 1280×720 at title and in the world, all ten quality groups plus cloth zero, mip bias 16, pool 256, no rays. A verified after 35.542 s, B 35.169 s. A alone 30 verified actions in 21.838 s. Both began their independent observation sets. B halted with a pending 7th request after a failed window response check. A received a normal quit, B received WM_CLOSE on the verified window only. Both OS exits 0, attempt 125. Removed the temporary package with verified digest. Original profiles, saved files, receiver, both receipts and all 899 hashes verified.
Found: minimum available memory over the sampled settled interval was 141.3 MiB. No proof of the cause of the delay. The per-request guard incurs a Node startup on every observation.
Traces: private coord33/runs/d1539e with B/windows.json, pair.json, coord39/d1539e/patch.* and guard.log. Channels adf580645f4acdf7 and bcb7b088b26142ae. Media: both manual dialogs and both matching prison views inspected, low textures unsuitable for publication.
Verdict: both games and entry passed. No accepted paired throughput. Keep the archived unacknowledged reply untouched.



### Direct lease verification

D1539e dispatched B's seventh action and the file appeared before the 15 s deadline, but a response-window check timed out. No second action was issued. The fresh run keeps the same original time limit and the same exact process, start, boot and receipt checks. It permits a brief delay for a passive responsiveness probe, within the original timeout on response. No retry on a lost window, different process or late response. Only the measurement workers read the identical lease and expiration directly after obtaining it through the original authority. The outer controller retains the stock status command. Four real status reads averaged 44.086 ms, forty direct reads averaged 0.079 ms before Play, on this machine, on this lease. The timing includes guard costs on both arms.
- [x] Seven private operator cases including foreign lease, exact expiry, hung window recovery, no active retry or identity substitution. Real machine-lock output matched the direct read before launch. The prior baseline remains separate.
- [x] d1539f. Use the same one-entry package, one pressure sampler on the machine, same explicit confirmations, 34 s hold per world and parallel barriers. Check exact interval, latency and both exits.



### Two measured worlds · d1539f

**Functional run** 29 December 2026 16:37:56–16:45:24 +03:00. Full RU SynthVoiceRu d15 c8651adc14d1, 1.512.105.0, guarded manual fru1 in ImperialDungeon01, level 1, 00.02.16. Same paired test-only launcher and same isolated one-entry Windows plugin config package as e. The retail launcher remains unchanged.
- Under kumm-pack15, `python -B -I -u -X utf8 .work/coord39/pair.py prepare d1539f`, then `python -B -I -X utf8 .work/coord39/cold39/pressure39.py watch d1539f --seconds 900 --period-ms 1000` to the side pressure.jsonl and `python -B -I -u -X utf8 .work/coord39/pair.py start d1539f`. The two launcher clicks are sequential on different hidden desktops. The first game remains alive throughout the second launch.
- `python -B -I -u -X utf8 .work/coord39/pair.py approve d1539f A` at 16:40:35 after the manual click and dialog matched. A completed the single series before B was born. The operator bound the second start to the exact baseline digest after reviewing memory and the still-live child. B received the same command with B at 16:43:28 after independent review of its own click and prompt. Neither Continue nor automatic or quick saves were used.
- Both worlds matched the hero, 811 77 −55, health and magicka 80, unpaused. Post-fade waits 34.786 and 34.672 seconds. Both clients at 1280×720 from the first observed title through the loaded check. Ten sg groups and cloth 0, mip bias 16, pool 256, reflection and hardware flags off, requested frame limit 30. No actual texture residency, internal resolution or frame-rate claim.
- The same A completed 30 observations in 11.2235679 s at 2.672947/s. A and B started 11.6 μs apart, overlapped for 11.6205378 s and both completed 30 observations. Full parallel span 11.6790737 s for 60, 5.137394/s. Ratio 1.921996. Each round individually verifies the hero, signed inventory changes and closed menu stacks. No startup or load time in either interval. One short indoor comparison, no promise of the same speedup in towns or under other background load.
- 23 paired half-second observations inside the common work interval. Minimum available RAM 2.002 GiB, minimum remaining commitment 8.568 GiB, maximum combined private allocation 25.588 GiB and dedicated GPU usage 8.314 GiB. Separate system sampler: 377/377, no low-memory notification sampled, minimum available RAM 1.949 GiB. No inference about the cause of the earlier stall. Keep an individual stand for travel, shared-log probes, visual work, longer runs and high memory pressure.
- Both worker quits and both OS exits 0. No repeated requests. The guard recorded both exits before a single restore. Verified 64 originals, extra preferences and original receiver, launcher absence at both temporary names, both receipts, 899 hashes, removal of the temporary PAK and lease release.

**Independent checks** after exit. `python -B -I -X utf8 .work/coord39/cold39/profiles39.py d1539f` BOTH OBSERVED. `python -B -I -X utf8 .work/coord39/guard39/brief39.py d1539e d1539f` RECOVERY_ONLY vs BOTH_EXITED. `python -B -I -X utf8 .work/coord39/guard39/speed39.py d1539f` RECOMPUTED. All three raw payload SHA values, 90 responses with unique tickets and the total rate were also checked independently. The independent reader initially disagreed only on one displayed median by 0.001 ms because it converted the two middle samples to milliseconds after averaging. Corrected the conversion order, ran seven checks including an altered output and repeated with the same input receipts. `python -B -I -X utf8 .work/coord39/guard39/overlay39.py patch d1539f 56eaecfa57aeba10434bbf139ca48a1c1b7672ac083f808d194c1e25188ef663` confirmed recorded removal.

**Traces** in the private operator folders .work/coord39/d1539f, .work/coord33/runs/d1539f and .work/komp_remote under A/a4a8839061873a9b and B/bd6b426d4d3811e6. Media: readable Russian manual slot and confirmation, low-detail diagnostic prison view only. Do not select any of the paired captures for release. No visual feature changed.
**Verdict** pass for the defined comparison and recovery. These checks do not authorize any third instance, parallel writes, publication, or a permanent change to the player's startup policy.
