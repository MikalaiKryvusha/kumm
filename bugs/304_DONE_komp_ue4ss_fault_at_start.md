# Bug 304 — A start that takes the script loaders longer than a minute ends in two message boxes, no game comes

> ✅ **DONE, pack 0.5.0 with launcher 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔬 the cause of the start that ended is read in the source of OBSE64 and fits the dump, 2026-12-24 23:05 +03:00 Minsk, seat game046l. The 0.6.0 work branch passes the switch selected by 0.4.7. Live timeout acceptance remains open. The two starts that only left a trace have their own reading, hypothesis 1
**Severity:** S2: seen on 24 December 2026 at 22:56, installed c3, run `c3rl2b`: the game does not start and leaves a loader behind that keeps the next one from starting. One of 219 kept starts of 22 to 24 December, counted by main045l. A player with a slow disk or a busy machine is nearer to it than we are
**Version/build:** UE4SS of the pack, Oblivion Remastered 1.512.105.0. Seen on 23 December 2026 11:21, before pack 0.4.4 came out, and on 24 December 2026 22:17 on c2 with the script of KrinikOblivionGraphics build 32. So 0.4.6 did not bring it
**When/context:** the look at the crash folder before the publication of 0.4.6
**Goal:** Avoid. No start of the game ends in the script loader.
**Fixing:** not in 0.4.6, every loader in it is byte for byte the one of 0.4.5. In the next launcher: it starts `obse64_loader.exe -notimeout`

## Symptom

- **Steps:** the game is started.
- **Expected:** no fault on record.
- **Actual:** a report `crash-<moment>.txt` of the Mainspring loader, access violation, write to 0x24, frame 0, eight and five seconds after the start. On the hidden desktop nobody saw the box of UE4SS, a player does see it, [bug 307](307_DONE_komp_perffix_names_before_the_game.md). The game went on behind it: the menu, the page of graphics and the world came as always, every check of that run passed and the game closed with code 0. No window of a crash report.

## Forensics

| | 23 December 11:21:38 | 24 December 22:17:47 |
|---|---|---|
| Report | `MSPR/logs/crash-20261223-112138.txt` | `MSPR/logs/crash-20261224-221747.txt`, run `b32na` |
| Fault | `ntdll.dll+0x1A12D`, write to 0x24 | the same |
| Stack | three frames of ntdll, the game `+0x6BEFD86`, …, `UE4SS.dll+0xB51230`, `+0xB5BEEE`, `VERSION.dll+0x44725` | the same frames |
| The rest of the game | ran for 644 s | ran for 378 s, closed by the stand |

The log of UE4SS of that start: `Phase 2: Verifying FName constructor` at 22:17:46.32, `FName constructor verified` at 22:17:48.88, 2.6 s. The next clean start needs 0.7 s for the same step. Both start 17 Lua mods. The scripts of the pack are not loaded yet at that second, `Event loop start` comes 33 s later.

## The start that ended, run `c3rl2b`, 24 December 2026

The machine carried sixteen chats, 0.8 GB of 50 GB of memory were free some minutes before, the processor stood at 100 %. Dump `.work/bug304/hang_c3rl2b.dmp`, stacks of all 48 threads `hang_stacks.txt`, both logs beside it.

| Moment | What | From |
|---|---|---|
| 22:55:26 | `obse64_loader.exe`, 47376, starts | process list |
| 22:55:39 | the game, 58576, is made in suspension, its main thread is 19320 | process list, MSPR.log |
| 22:55:40 | the loader puts a thread of its own into it, 47444, that loads `HID.DLL`, `VERSION.dll`, `dwmapi.dll` and OBSE64 | `Inject.cpp` line 110, MSPR.log: «a launcher thread runs process start-up» |
| 22:56:40 | the minute of the loader is over: `WaitForSingleObject(thread, noTimeout ? INFINITE : 1000 * 60)`. It frees the memory the thread came from, `VirtualFreeEx`, and says «Couldn't inject DLL.» in a message box | `Inject.cpp` lines 115 to 139, `main.cpp` lines 349 to 357, `LoaderError.cpp` |
| 22:56:46 | the thread is done after 66 s, returns to 0x27f24cc0810 and finds no code there: access violation, execute. UE4SS shows its own message box for it | dump, thread 1 |
| 22:56:47 | UE4SS asks the game for a name. The main thread has never run, so the lock behind it is not made: access violation, write to 0x24, a second box. This is the stack of the two traces above | dump, thread 31 |

The main thread stands at `RtlUserThreadStart`, suspended. The game would be ended only when the box of the loader is answered, `TerminateProcess` comes behind it. On a hidden desktop nobody answers, so it looked like a hang: no processor, 207 MB.
Until then our launcher takes the living `obse64_loader` for a running game, `GameProcesses` in `KrinikOblivionInstall.cs`, line 142. The next start, `c3rl2c`, never came to a game. [hypothesis] its launcher had a box open about that, nobody looked at it.

## The second start that ended, run `art12a`, 26 December 2026

Full 0.5.0 trial t24, launcher 0.5.4, which starts the loader without the switch. Read by coordinator 13 at 2026-12-26 21:23 Minsk, the leftover process found by the game seat 8562dd0a.

| Moment | What | From |
|---|---|---|
| 20:28:11 | `obse64_loader.exe`, 43564, starts | the game seat, process list |
| 20:28:13 | the game, 41788 | `.work/sliders8/runs/art12a/game.txt` |
| 20:29:23.8 | UE4SS opens its console, 70 s after the game was made, the minute of the loader is over by then | `.work/coord12/art12a_stall.log` |
| 20:29:28.96 | the last line, `FNameConstructorVerificationHook`, and nothing behind it | the same |
| 20:35:49 | the seat ends the game, exit −1. The loader 43564 stays | `art12a/exit.txt` |
| 20:36 to 20:43 | the next start `art12b` ends in the box «Oblivion Remastered уже запущена»: `GameRunningFrom` counts the loader that was left. The hypothesis of the first run about its own next start is true | `.work/coord12/dialog.out` |

A good start of the same pack, 21:04:23 the game, 21:04:31 the console of UE4SS: 7 s. **The fault behind the last line is on the disk,** found by the reviewer of 26 December, read by coordinator 14: `MSPR/logs/crash-20261226-202928.txt` and `OblivionPerfFix-crash.1.txt` of the game, 20:29:28, 75 s after the start, access violation, execution of 0x1E41E240810, the callers are kernel32 and ntdll alone, the thread never went on. The page of that address begins at 0x1E41E240000, and 0x810 is the place of the injected code in `InjectDLLThreadData`, Inject.cpp of OBSE64 0.2.2. So: the loader waits a minute, gives up and frees the page with VirtualFreeEx, the modules come back 15 s later and the thread returns into memory that is gone. With `-notimeout` the loader does not free the page before the thread has ended, the switch takes away the cause of this fault.
**It reaches players of 0.5.0 more than before:** a whole release puts 14.5 GB of new files on the disk, and the first start reads them for the first time. [hypothesis] That is where a slow disk needs its minute.

## Hypotheses


1. **Refuted on 25 December 2026, the two traces and the second box have their own bug, [307](307_DONE_komp_perffix_names_before_the_game.md).** The call comes from a thread of OblivionPerfFix, `version.dll+0x44722`, not from UE4SS: it makes five names of clouds about 1.9 s after its set-up, before the main thread has run. The frames of UE4SS are its hook on that function. UE4SS does not catch the fault, it writes the dump and shows the box, and the thread stays there.
2. A slow start makes it likelier: at 22:17 the machine was under the load of nine chats. [hypothesis]

## What to do

- [x] 🧱 [Phase 1 results](../testcases/reports/2026-12-24_launcher060_manifest.md). **The pack names the switch, the launcher hands it on.** [OWNER] 24 December 2026 Minsk · 23:10 «Загрузчик OBSE даёт модам минуту, а им понадобилось 66 - это нужно починить, чтобы загрузчик давал больше» · 23:11 «почему загрузчик должен этот флаг передавать, а не сборка в маничесте?» · 23:12 «а почему лаунчер это делает, а не поставка сборки ?» · 23:13 «я думал, что конфиги, поставляются в манифесте, а лаунчер лишь транскрибирует их и выполняет». So a variant of `catalog.json` that names `launch`, `obse64_loader.exe`, names `launchArguments` beside it, `["-notimeout"]`. The launcher checks the words, keeps them in the receipt and starts the program with them. The launchers of today read their catalogue by the names they know and pass over the new one, `KompJson` in `KrinikOblivionInstall.cs`, so a pack with it installs with them too and starts as before.
- [x] 🚀 ✅ 26 December 2026 22:05 to 22:09 Minsk, launcher 0.6.0 7bc6d983, Full RU t24: the loader held the real game for 76 s, then menu and world, [the repairs](../testcases/reports/2026-12-26_launcher060_repairs.md). 🔴 The switch stands in the catalogue of the pack from 0.5.0 on, the published 0.4.6 names none: with it the minute stays, whatever the launcher. The control on the real game with the published 0.5.6 is asked of the game seat. **How the switch comes to the loader, by the point above and not by a name in the launcher.** The launcher starts the loader with `-notimeout`, `Options.cpp` line 154 of OBSE64 0.2.2, in `KrinikOblivionLauncher` and `Planning.cs`. Case: a start whose modules are held for 70 s by a stand comes to the main menu. Control: without the switch it ends as above.
- [ ] 🔧 Built in 0.6.0, not published: a box of the loader is answered by the next press, a start that hangs is ended on the player's word, only while the main thread of the game is still suspended. Open: the window that stays during the start, [epic 84](../plans/84_EPIC_launcher060.md). The launcher tells a loader that has a box open from a running game, and offers to close it. Seen live on 26 December, table above: after a hang a player cannot start the game again until the loader is ended by hand or Windows is restarted.
- [ ] Does the button «Играть» of the shortcut of Steam pass the same way, [hypothesis] yes.
- [ ] A line in the guide for a player who sees «Couldn't inject DLL»: close the box and start again, the second start reads from the memory of Windows and is faster.
- [x] The count, main045l: 219 kept starts, 218 pass the step, as a rule in 0.79 s, the three slowest in 1.71, 2.04 and 2.55 s, one start ended.
- [x] Hypothesis 1 is refuted, no report to UE4SS. The work goes on in [bug 307](307_DONE_komp_perffix_names_before_the_game.md).
- [x] No report to UE4SS, see the line above.

**Hygiene:** none, nothing was changed.
**Functional run:** the two starts that went on, and `c3rl2b`, that did not. The manifest and process start are verified separately. A slow OBSE launch is still open.

## Decisions made without the owner

The fault does not hold 0.4.6, main045l, 24 December 2026 23:00: the loaders are those of 0.4.5, and one start of 219 ended, on a machine without memory. He is told in one line.

## Links

[Bug 205, a load that falls](205_DONE_komp_load_1509.md) · [report of the runs on build 32](../testcases/reports/2026-12-24_komp046_c3_game.md)

## ✅ STATUS: DONE (2026-12-27 13:37 +03:00)

- What was done: The catalogue of the pack names `-notimeout` for all four variants of Full and the launcher hands it to the loader, so the loader waits as long as the mods need. The line for the guide about «Couldn't inject DLL» is not needed any more, that box came from the minute.
- Where: pack 0.5.0 with launcher 0.6.0.
- How verified: The loader held the real game for 76 s, then menu and world, [the repairs](../testcases/reports/2026-12-26_launcher060_repairs.md). The published catalogue was read on 27 December. Not walked: a start through the shortcut of Steam.
