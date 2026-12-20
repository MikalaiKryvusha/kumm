# KrinikOblivionSlowMotion · KOMP 0.4.1

**Created:** 2026-12-20 14:58 +03:00 · Versions 1.0.0.1 and 1.0.0.2. [Owner decision and contract](../../../OblivionRemastered/plans/139_EPIC_komp050.md#kill-slow-motion-architecture-review) · [cases](../TC_komp_kill_credit.md).

## 1. Work

Replace the two Full-only files of KillSlowMotion. Trigger on the player's confirmed kills and knockouts, including touch spells. Reduce speed to 10% for 0.7 seconds. Observe actual time dilation, recovery, unrelated attacks, repeated events and the two languages.

## 2. Contour

REAL WORLD: accumulated development Full RU with local changes, guarded desktop Play on the owner's machine, Mainspring Loader 0.6.0 API 40. Nikolai loaded the save and drove combat at his request. I placed an ordinary CreatureRat for each requested trial, measured events and read back actor state. Earlier [diagnostic run](2026-12-20_komp_kill_credit.md) ended normally at 14:31:38 with the trace DLL removed. The installed Lua remote was restored by hash after the probes.

## 3. Runs

- 2026-12-20 14:28:40 +03:00 · In KUMM, use `$src='.work/komp041'`, `$sdk='.work/komp112/manager215/sdk/src/include'`. Run `python -B -I -X utf8 "$src/github/mods/KrinikOblivionSlowMotion/build.py" $sdk "$src/_work/slowmotion" --build 1 --stamp 2026-12-20T14:28:40+03:00`.
- 14:31:56–14:36:44 +03:00 · `python -B -I -X utf8 testcases/tools/komp_slow_motion.py .work/komp041 --install .work/killprobe/roll01`, then `powershell -NoProfile -File testcases/tools/komp-editor/start.ps1 -Backup backup72`. PID 38448. `python -B -I -X utf8 testcases/tools/komp-editor/call.py times arm`, read with `call.py times`. Second trace read through `python -B -I -X utf8 .work/killprobe/read.py 384482`. Backup names must be fresh.
- 14:37:15–14:42:15 +03:00 · Same commands with `--build 2 --stamp 2026-12-20T14:37:15+03:00`, roll02 and backup73. PID 41552. `call.py touchtrace on` and `call.py mortalrat ratone`, `call.py mortalrat rattwo` temporarily assembled in the developer remote. At 14:42:22 the rebuild into `_work/repeat_slow` matched the installed DLL byte for byte.
- 14:38:09 and 14:44:13 +03:00 · MSVC x64 `cl /std:c++17 /EHsc /O2 /MT /I"$sdk" testcases/tools/komp-scene/slow_motion.cpp /Fe:.work/killprobe/verify.exe`, then `.work/killprobe/verify.exe .work/komp041/_work/slowmotion/KrinikOblivionSlowMotion.dll`. `python -B -I -X utf8 testcases/tools/komp_slow_motion.py .work/komp041` and recovery on disposable copies of both saved receipts.

## 4. Checks

Hygiene: API rejection, no KO on a wound or a pre-existing unconscious state, nonplayer, duplicate, overlap, restore retry, competing speed, stale world, two pending targets and a failed first dispatch were exercised with the actual DLL and simulated SDK calls. The pack cooker consumed the two recipe rows. Full en/ru identical for these files, both Fixed profiles unchanged. An injected exception, a mixed catalogue/receipt, retry, missing payload and foreign edit were checked on scratch copies.

Functional run: the original Lua script missed the [reference events](2026-12-20_komp_kill_credit.md). Build 1 missed both frost knockouts. On FF000861 and FF00086C, lifeState 0 became 6 by the first TES tick end and remained 6 for 60 samples, in conflict with 3 in the SDK header. Independent UE IsUnconscious agreed with 6 on FF000865. A mortal rat FF0008DC died to a frost touch, 711.46 ms logged and 706 ms measured remotely.

Build 2 recorded 21 starts at 0.100 and 21 returns to 1.000, 700.18–714.84 ms, mean 708.09 ms. The actor probe started after the first event and recorded the next 20 at 0.10, comprising 18 knockouts on two sheep and two mudcrabs and 2 rat deaths. Independent speed markers captured the first four complete cycles. Verified nonlethal hits at 14:39:28 then KO at 14:39:30. Shock touches at 14:39:53 and 14:40:00, shock projectiles at 14:40:22 and 14:40:27, ordinary combat death FF0008D7 at 14:41:14, shock touch death FF0008E0 at 14:41:39. [OWNER] 14:42 «вроде работает, получилося мод, браво».

Measured handlers in the completed summary windows only: TES 37 calls, 268.9 µs total, maximum 23.7 µs. Unreal 832 calls, 1,630.8 µs total, maximum 65.7 µs. These are elapsed callback measurements. No clean A-B-A frame time comparison or complete gameplay video. 63 prelaunch files from backup73 matched after exit.

## 5. Found

- The observed life state corrected the first implementation. Earlier attempts used the wrong actor field. No fallback by distance or time.
- Review found the single failed dispatch path can miss an effect. Simultaneous genuine kills can post redundant game-thread tasks. The retry case currently covers a second target. Check those cases before publishing and repeat the independent batch review.
- The complete 0.4.1 catalogue and the actual launcher upgrade from a published copy have not been built or exercised. Today's migration used the development receipt. No new release published.

## 6. Traces

KUMM `.work/killprobe/slow1.log`, `slow2.log`, `slow2_remote.log`, `trace_384482.bin`, `roll01`, `roll02`. Source commits 2f0b8ec and 4bf3864 on their respective 0.4.1 branches. SHA-256 71c612a354eb51502c3edee3374de878866ba255b2d3d8c75d8e37bb99ec0237. Receipt 301d8508050a. No change to the separate SlowMotionShortcutWheel.

## 7. Verdict

Partial. Live Full RU touch knockouts and kills passed. Release-wide regression checks, explicit fire coverage, stress and comparative frame cost remain open.
