# Bug 307 — The performance fix makes engine names before the game has started, and the start ends in a box

> ✅ **DONE, pack 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 **the author has it:** pull request 129 was merged on 26 December 2026 23:41 Minsk, OblivionPerfFix 2.1.0 ships a somewhat wider version with thanks, and the pack 0.5.0 takes his files, private 0133561. Open: a start of candidate p16 and the answer to the player in issue 7 behind the release. Before that it was repaired in our build of OblivionPerfFix and [run in the game](../testcases/reports/2026-12-25_komp_late_start307.md), sent to the author as [pull request 129](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/pull/129). No pack holds it yet, the player has not tried it. History: the cause is read in our dump and in the logs of a player, 2026-12-25 13:07 +03:00 Minsk. The place is found in the source of the author, a repair is written, 2026-12-25 13:19 +03:00. Not reproduced on purpose
**Severity:** S2: for one player 9 of 12 starts in two days ended or were disturbed this way, on 0.4.1 and on 0.4.2. The pack is then hard to play at all
**Version/build:** OblivionPerfFix 2.0.2, the newest release of LTSharpe on 25 December 2026. Packs 0.4.1 and 0.4.2 of the player. The installed 0.4.6 holds the same `version.dll` with `CloudEmptyLayerFix=1`. Oblivion Remastered 1.512.105.0, Steam
**When/context:** a player sent `KOMP-feedback-20261222-234239-743.zip` by mail, Nikolai handed it over on 25 December 2026 12:58
**Goal:** Avoid. No module of the pack calls into the engine before the main thread of the game has run.
**Fix accepted when (observable):**
- Situation. The thread of the script loader is held for 4 s after OblivionPerfFix has reported «fixes set up».
- Action. The game is started by the launcher.
- Result. The main menu comes, no box of UE4SS, no new `crash_*.dmp` in the folder `ue4ss`.
- Check. The same hold with the pack of today leaves a dump about 1.9 s after «fixes set up». Without that control the case proves nothing.
**Fixing:** now, in the source of OblivionPerfFix. The coordinator names 0.4.7 as the version, by a word of Nikolai of 13:13 in that chat
**GitHub:** [issue 7](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/7), milestone Mod Pack 0.4.7 since the decision of 13:53. **At the author:** [issue 128](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/128), filed on the word of Nikolai, 25 December 2026 13:14 Minsk «Заводи баг на LTSharpe» · 13:16 «если получится починить, то можно PR будет оформить ЛТШарперу»

## Symptom

- **Steps:** «Играть» in the launcher.
- **Expected:** the main menu.
- **Actual:** 14 to 18 s after the button UE4SS writes a dump and shows its message box about a fatal error. At the next start the launcher says «Игра закрылась с ошибкой».

## The twelve starts of the player, from `launcher.log`

| # | Start | Pack | Dump of UE4SS |
|---|---|---|---|
| 1 | 21 Dec 22:08:49 | 0.4.1 | +18 s |
| 2 | 21 Dec 22:11:49 | 0.4.1 | none |
| 3 | 22 Dec 10:35:24 | 0.4.1 | +18 s |
| 4 | 22 Dec 10:36:01 | 0.4.1 | +14 s |
| 5 | 22 Dec 10:40:17 | 0.4.1, files checked and intact | +17 s |
| 6 | 22 Dec 12:16:32 | 0.4.1 | +16 s |
| 7 | 22 Dec 12:37:46 | 0.4.1 | +383 s, another fault, see below |
| 8 | 22 Dec 13:00:11 | 0.4.1 | none |
| 9 | 22 Dec 15:09:02 | 0.4.1 | +17 s |
| 10 | 22 Dec 15:36:14 | 0.4.1 | +18 s |
| 11 | 22 Dec 23:03:32 | 0.4.1 | +15 s |
| 12 | 22 Dec 23:19:09 | 0.4.2 | +17 s |

The launcher names only the newest dump, so a start may have left more than one. The logs of OblivionPerfFix, Mainspring and UE4SS in the archive belong to start 12. For start 11 Mainspring kept one line: write to 0x24 at `ntdll.dll+0x649E6`, 9 s after its own start. For the other seven the time alone speaks, their dumps are not in the archive.

Machine: Core i5-10400F, 15.9 GB of memory, Windows 10 19045. The game lies on a slow disk: `Oblivion.esm` was read at 27 MB/s, on our machine at 680 to 912 MB/s.

## Forensics

Start 12 against our healthy starts of 25 December 2026 (three logs `OblivionPerfFix*.log` of the installed game):

| Moment | Player | Ours |
|---|---|---|
| OblivionPerfFix loads, in DllMain | 23:19:10.449 | |
| `[clouds] CloudEmptyLayerFix=1` installed | 23:19:19.425 | the same line |
| «fixes set up» | 23:19:24.306, 13.9 s | 9.9 to 10.2 s |
| **the fault, thread 19536, `ntdll.dll+0x649E6`** | **23:19:26.18, +1.87 s** | none |
| the main thread of the game begins: the engine registers `r.FidelityFX.FI.AllowAsyncWorkloads` | 23:19:30.255, **+5.95 s** | **+0.16 to 0.20 s** |
| last line of `UE4SS.log`, «0 objects constructed so far» | 23:19:42.58 | the log goes on to the menu |

The moment of the fault is the name of the dump, `crash_2026_12_22_23_19_26.1847974.dmp`. OblivionPerfFix writes its line at 23:19:29.370: it reports a fault when the thread still stands in it 3 s later, its own words in `OblivionPerfFix-crash.1.txt` of ours are «why written: the thread was still inside this exception's handling 3 s after it».

**Who calls.** The same fault stands in three places of ours: 23 December 11:21:38, 24 December 22:17:47 and 24 December 22:56:47, [bug 304](304_DONE_komp_ue4ss_fault_at_start.md). The dump of the third, `.work/bug304/hang_c3rl2b.dmp`, thread 31, read with cdb:

- the thread begins in `version.dll` and is one of OblivionPerfFix;
- `version.dll+0x44722` calls `FName::FName(wchar_t const*)` of the game, `exe+0xF3B8B0`, in a loop of five;
- the five names are `02_Coverage`, `C02_Altitude`, `03_Storm`, `Storm_Stratus_Coverage`, `01_Coverage`, read from the table at `version.dll+0x1EF3C0`. The caller, `+0x457C0`, writes the lines `[clouds]` and `CloudEmptyLayerFix`;
- the constructor comes to a static of a function, `_Init_thread_header` of the C runtime of the exe (`exe+0x6BEFD70`) enters its critical section `exe+0x94E3050`. The entry point of the exe makes that section and has not run: the main thread stands at `ntdll!RtlUserThreadStart`. Access violation, write to 0x24;
- `UnhandledExceptionFilter` hands it to UE4SS, whose `MessageBoxW` waits for a click.

There the fault came 1.86 s after the end of the set-up, for the player 1.87 s. So the thread works by a clock of its own and does not wait for the game.

**In the source of the author** (MIT, commit 04fec1a, the same code as v2.0.2): `MonitorThread` sleeps one second, `core/main.cpp:145`, and calls `CloudEmptyLayerTick`, which calls `NamesReady`, `guards/cloud_empty_layer.cpp:221`. The comment over it says that the names and the name table exist by then. That holds for its other caller, the render path. The neighbours `CompassMountedHeadingTick` and `HorseTurnDeadBandTick` wait for `FindFNamePool()`, which only reads memory.

**Nobody else does it.** A script followed every call by name from that first pass through 4198 functions: the constructor is reached by `CloudEmptyLayerTick` alone. Calls through pointers are not seen by it.

## Root cause

OblivionPerfFix prepares `CloudEmptyLayerFix` about 1.9 s after its set-up, whether the main thread of the game has run or not. With `obse64_loader.exe` the main thread waits until every loader is done: Mainspring, UE4SS and OBSE64. On our disk that takes 0.2 s after the set-up of OblivionPerfFix, for the player 5.95 s.

UE4SS is only the one that shows the box. In our three cases the game ran on for minutes behind the box, because on a hidden desktop nobody answers it. When a player closes it, Windows ends the process, [hypothesis: the usual way of an unhandled exception, not observed here]. The end of `UE4SS.log` 16 s after the dump fits it.

## What this does not explain

- Start 7, a dump after 383 s. Nothing in the archive tells what it was.
- Starts 2 and 8, that left no dump. [hypothesis] The files were still in the memory of Windows. Start 4 speaks against a simple rule: 37 s after start 3 it fell all the same.

## Refuted on the way

- «The loader of the player is old, 0.2.0 beside OBSE64 0.2.2.» Ours of 0.4.6 writes the same line, the loader of OBSE64 0.2.2 names itself 0.2.0.
- «The minute of the script loader ran out», the first fault of bug 304. The log of the player says «hook thread complete», the whole start took 21 s.
- «UE4SS calls the constructor of names to check its address», hypothesis 1 of bug 304. Its frames are the hook it has put on that function, the call comes from `version.dll`. For the player the fault came 2.3 s before UE4SS began that check.

## Fix plan

- [x] 1. **Repair at its place,** commit ba70094 on the branch `fix/cloud-tick-before-start` of a checkout of the author's source, `.work/perffix_src`. The self-test: 4718 checks pass and one fails, `ReadHostEnv: a non-ASCII name`. The old tick fails that one too, and the new check besides. The tick waits for `FindFNamePool()` as its neighbours do, `CloudEmptyLayerFix` stays on and nobody loses the clouds. With it two checks for the self-test of the author: a tick without a name table does not call the game, a tick with one does. The control is the old tick with the new checks, it has to fail.
- [x] 1a. **Stand,** `testcases/tools/komp_late_start.py`: the main thread of the game is held for 4 s after «fixes set up». With our file it began after 4.03 s, the world came, no dump, the clouds are repaired. The file of the author was not started late, rule 46c.
- [ ] 2. **Pack, decided:** [OWNER] 25 December 2026 13:53 Minsk «нашу сборку мода пока что берем». The question was whether 0.4.7 takes our build of `version.dll` if the author has not released his by then. So 0.4.7 holds ours, and we go back to his file when a release of his has the repair. House rule 46h and `komp_perffix_latest.py` ask for his file byte for byte, so our build needs a named exception. **Our build:** `.work/perffix_src/src/OblivionPerfFix/build/OblivionPerfFix.dll`, SHA-256 `840cb9d9471e62cd26e1c6ee7c6bfb2655348a7bd79e4e9502a4341effb9d198`, installed as `version.dll` with the ini unchanged. It calls itself 2.0.2 as the file of the author does. Built from commit ba70094, the branch `fix/cloud-tick-before-start` of our fork, so it can be made again when the folder is gone. `CloudEmptyLayerFix=0` for everybody is the quick way and has a price: with it on, the flicker of the sky fell on our NVIDIA machine from 2.093 to 0.029 in the largest step of brightness, [plan 153](../../OblivionRemastered/plans/153_ltsharpe_cloud_repeat.md). The better way is the repair of the author, then nobody loses the clouds.
- [x] 3. **Author.** Issue 128 is filed with the stack, the timing and the proposed lines.
- [x] 3a. **Pull request** to him, 129, 25 December 2026. Watch it for his questions. [OWNER] 25 December 2026 13:29 Minsk «на отправку ПР даю добро, нестируй в игре». Asked what the last word means, he answered at 13:31 «тестируй». So the test in the game comes first, then the request.
- [ ] 4. **Player.** The repaired file in a pack is the answer for him. Until then: ask to set `CloudEmptyLayerFix=0` in `OblivionRemastered\Binaries\Win64\OblivionPerfFix.ini` and to start the game twice.
- [ ] 5. **Collector of the launcher.** It takes neither `OblivionPerfFix-crash*.txt` nor `MSPR\logs\crash-*.txt`, `FeedbackReport.cs` lines 108 to 115, also on `feature/launcher-dead-ends` 13be06e. With them this archive would have held the stack. Goes to [epic 84](../plans/84_EPIC_launcher060.md).

TWINS: searched the logs of our runs for a write to 0x24, found 3, all of them named above.

**Hygiene:** the self-test of the author, 4718 checks pass on the repair, one fails there and on the old code. The old tick fails the new check.
**Functional run:** two starts of the installed Full RU 0.4.6 with our `version.dll`, one of them 4 s late, to the world and out again. [Report](../testcases/reports/2026-12-25_komp_late_start307.md). Not on the machine of the player.

## Decisions made without the owner

The logs of the player lie in the private repository of the pack, `testcases/reports/2026-12-25_player_start_743`, seven of ten files. They came by mail, KUMM is public. The issue carries short lines of them without anything about the person.

## Links

[Bug 304](304_DONE_komp_ue4ss_fault_at_start.md) · [review of OblivionPerfFix](../testcases/reports/2026-12-12_komp_perf201.md) · [the cloud fix measured](../testcases/reports/2026-12-19_komp_perf202.md) · [how the modules come into the game](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md)

## ✅ STATUS: DONE (2026-12-27 13:37 +03:00)

- What was done: LTSharpe has taken the repair, pull request 129, and the pack holds his OblivionPerfFix 2.1.0. The launcher 0.6.0 also collects `OblivionPerfFix-crash*.txt` and the dumps of MSPR for a report.
- Where: pack 0.5.0.
- How verified: All four variants of the published composition were started with his file, [report](../testcases/reports/2026-12-27_komp050_morning.md), a start 4 s late passed with our build of the same repair, [report](../testcases/reports/2026-12-25_komp_late_start307.md). The player has the answer in issue 7. Not seen on his machine.
