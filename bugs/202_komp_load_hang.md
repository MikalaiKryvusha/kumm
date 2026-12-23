# Bug 202 — Oblivion: the game hangs while loading a save («уже который раз за два дня»)

**Status:** 🔬 research · **Severity:** S1 (the owner's play is lost each time; HOUSE_RULES 38: a hang is critical)
**Version/build:** Full RU 0.4.0-rc1 install + the 0.4.1 work (LTSharpe 2.0.2 since 2026-12-19, KrinikOblivionTweaks, «Облики» 0.9.0, KillSlowMotion 0.7 s, Better Infoboxes Outlined, MagicProjectileLights 5758 since 12:50)
**When/context:** 2026-12-20 12:53, Nikolai loading his save after the restart; reported 12:54
**Fixing:** this session

## 23 December 2026 08:35 · the video driver fell while shaders were prepared, the game waited behind an unseen message box

**In one line.** Not a waiting loop of its own and not the voices: a thread that prepares shaders got an error out of the NVIDIA driver, the game opened the window «Out of video memory trying to allocate a rendering resource» and waited for a click on it, and the load waited for the shaders.

- **Seen once,** pack 7adb21c33264 (0.4.3 with the voices, not published), Full RU, Continue from the title into the test save `.work/save276/overlay_clean`. The same save had loaded on this pack at 08:31. MoreQuickKeys has not been in the pack since 0.4.1, so this is another case than below.
- **The witness is LTSharpe's own hang record,** `OblivionPerfFix-crash.txt` beside the game, every thread by name, once after 10 s and once after 20 s. The game rotates it away at the next record, so copy it first. Copy: `.work/hang_0835/OblivionPerfFix-crash.txt`.

### What happened, in order

1. 08:35:49. The world is loaded, frame 4307 begins. 14 threads `PSOPrecompilePool` and 4 driver threads compile shaders with all cores.
2. The game thread starts a full garbage collection, exe+0x100DE10 → 0x102F375 → 0x102EFC0. That function asks every object of the list exe+0x9109130 «ready to be destroyed?» (virtual slot 0xB8) and sleeps 0 ms between the rounds. Three objects say no for ever, the count stands in r14 and rsi of both dumps. The last answer came from exe+0x3D7D930, which stands in one single virtual table, that of **NiagaraSystem** (`testcases/tools/komp_exe_class.py <exe> 0xb8:0x3d7d930`). It first asks the check of its parent FXSystemAsset, 0x34242C0, and that one says no while the field +0x30 is set. In the source of UE 5.3 this field is `PrecachePSOsEvent`, the event of the shaders still in preparation. [AI] The name of the field is from memory of the engine source, the test itself is read in the code. [/AI]
3. 08:36:04. Thread 43236, `PSOPrecompilePool #13`: ACCESS_VIOLATION in the driver, nvwgf2umx.dll+0x38F762, version 32.0.16.2140 (621.40). It reads a field of an object whose address is null (`mov rax, [r14+0xD378]`, r14 from `[rcx+0xB8]`). The driver catches it itself.
4. `ID3D12Device::CreatePipelineState` returns 0x8007000E, E_OUTOFMEMORY, the code lies on the stack of the thread. The engine goes the way of `D3D12Util.TerminateOnOutOfMemory`, exe+0x2567550 → 0xF4F8B0 → 0xF56900 → `GetMessageW`: a message box that waits for a click. Nobody saw it, the run was made without eyes on the desktop.
5. The other 13 threads wait for a lock inside the driver (`RtlAcquireSRWLockShared` ← nvwgf2umx.dll+0xA32A62), which the fallen thread most likely never gave back. No shader is finished any more, the event of point 2 never comes, the load never ends.

For a player this is the end of the game with a message about video memory, the hanging load is only what it looks like from outside.

### What it is not

- **Not video memory:** 6.2 of 14.9 GB in use.
- **Not two threads that wait for each other,** the guess that stood here in the morning. 26516 and 40680 are loops of the engine that sleep by themselves, 38368 is the thread of LTSharpe that writes «alive» every 11 s, also during the hang.
- **Not shown to be LTSharpe.** No code of it on the stack of the game thread or of the fallen one. `TaskWaitDeadlockGuard` is about another wait, task threads that wait for a wake-up call. `PsoCompileThreadPool=-1` does make 14 threads compile at once, on the engine's own pool with stacks of 512 KB, while the task threads the game would use have 11.5 MB.
- **Not the stack.** A report on the web says the NVIDIA compiler can run over the small stack of a worker and is then refused as «out of memory». Read in both dumps with `python -X utf8 tools/hang_stack_room.py <dump> <record>`: the fallen thread never went deeper than 56 KB of its 512, the other 13 the same.
- **Not our settings of LTSharpe:** the installed ini equals the one of v2.0.2 key by key, compared on 23 December 11:49.
- **Not shown to be the voices.** They bring sound files only, no effect and no shader.

### Open

- [x] Reported to LTSharpe, [issue 125](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/125), 23 December 12:21. He confirmed the chain on 23 December 17:51 and asked for the record and both dumps, «you are right about how it gets stuck». Sent at 18:02 without private data, [run](../testcases/reports/2026-12-23_hang125_clean.md). His fix decides, watch the issue.
- [x] Series: 10 of 10 loads went well, [report](../testcases/reports/2026-12-23_komp202_loads.md). The main agent does not hold 0.4.3 for this bug, told to Nikolai at 12:02.

- [ ] Why did the driver fall: its own fault, or no memory left?
  - **For the driver:** 621.40 is on the list of a blog of 9 December 2026 about UE5 games that fail while shaders are prepared, with the very text `CreatePipelineState Failed (HR:0x8007000E)`, [DTG Reviews](https://www.dtgre.com/2026/12/nvidia-621-ue5-shader-compilation-crash-rollback-fix.html). It names 621.01 to 621.47 and says that going back to 617.42 helped some. The blog links no reports, NVIDIA has not confirmed anything. Many players name the same code in the [NVIDIA thread of 621.14](https://www.nvidia.com/en-us/geforce/forums/game-ready-drivers/13/592433/geforce-grd-62114-feedback-thread-released-11426/), seen in search results only.
  - **For memory:** Windows had 1.55 GB of commit left at that moment. The page file could still grow by 26.8 GB, it lies on drive D and is limited by the free space there. Against it: in good runs the lowest value was even less, 0.28 GB (08:54), 0.28 and 0.37 GB (10:49), 0.31 GB (11:01), and the memory of the game stood still at 13.2 GB while the shaders were compiled.
- [ ] [OWNER] 23 December 2026 11:09 Minsk, passed on by the main agent · «мод может быть и не виноват, но LTSharpe тот - что может быть заинтересован в починке таких косяков игры». A draft for his tracker follows after the series, it goes out only on Nikolai's word. His tracker on 23 December: nothing under «out of video memory» or «nvwgf2umx», the titles of the last 60 issues read.
- [x] **Series on the pack with the voices, 23 December 11:37 to 11:56: 10 of 10 starts reached the world,** no fault of the driver, no window. Windows had 0.27 to 0.52 GB left at the lowest point of each, less than at the hang. The seat water had four more good starts on this pack at 11:01, 11:09, 11:17 and 11:21. [Report](../testcases/reports/2026-12-23_komp202_loads.md). So: one hang in 17 loads of this pack, not repeated, the cause of the driver's fall not proven. Neither the voices nor little memory alone bring it back. The series does not call for a second page file.
- [ ] If it comes again: `komp_loads.py` with more starts. When it hangs: `python -I -X utf8 tools/hang_gc.py <pid>` names the objects, look for the message box, keep the record of LTSharpe, no full dumps while drive D is short of space.
- [x] **Control, 0.4.2, 23 December 08:41 to 08:55:** eight starts in a row through Play and Continue into the same save, eight reached the world, 101 to 107 s each with the quit. With the pack of the voices two starts of the morning reached the world and one hung.

**Correction.** At 11:05 I said aloud to Nikolai that the game locks itself while it destroys effects whose shaders are not ready. That was the second half of the chain taken for its beginning. Taken back aloud at 11:08 and in the message to the main agent. Nikolai's idea of an issue for LTSharpe (11:06, passed on by the main agent) rests on that sentence and has no ground so far.

## The owner's words

- 2026-12-20 12:54 «опять зависла загрузка, уже который раз за два дня. Нужно разобраться!»
- 2026-12-20 12:56–12:57 (on «nothing may be installed on C:») «ПОЧЕМУ? КТО ЗАПРЕТИЛ?» · «для снятия дампов, для отладки и дебага НУЖНО И МОЖНО ПОСТАВИТЬ ИНСТРУМЕНТЫ!» — the debugging-tools rule in HOUSE_RULES.
- 2026-12-20 12:58 «сходи в ГХ PerfomanseFix почитай, не принисли этот баг в ишуе?»

## Symptom

The game window stops responding during the load; the process lives, ≈ 1–1.6 cores busy; UE4SS.log stops (last line 12:53:36 `[FCallbackGarbageCollector] Freed invalid callbacks!`, after BB's TesSyncMapInjector applied its overrides); LTSharpe's own thread keeps writing its minute summaries (`[streamload] 0 save loads`).

## Forensics (PID 42576, started 12:53:07)

- Three thread-stack minidumps 12:55–12:56 (`tools/hang_dump.py`, `.work/hang/hang_1255.dmp`, `hang_b.dmp`, `hang_c.dmp`): the game thread stands in the same place in all three; every other thread waits (task workers idle, LTSharpe's threads idle).
- cdb (WinDbg 1.2612, installed 12:58 by the owner's word) unwinds the game thread (`.work/hang/cdb_c_full.txt`, 83 frames): the engine tick → UE4SS's ProcessEvent hook (`UE4SS!HookUStructLink`, with the MSPR loader `hid.dll` in the chain) → nested game calls → **a UE4SS Lua mod callback** (`LuaMod::get_lua_state` → `Lua::call_function` → `process_lua_function`, the Lua code calling a game function) → game code → a spin-yield loop: `exe+0xFE6CB5` → `exe+0xFE7482` → `KERNELBASE!SwitchToThread`. The game thread waits for something nobody else is doing: a self-wait inside a Lua mod's handler. Which mod and which game function — not yet known.
- Known neighbour (game map, «Driving the character editor»): `LoadAsset` inside a UI click hook hangs the game. Only `KrinikOblivionCharacterSaver/appearance.lua:198` calls `LoadAsset`, in the import path, not at load.
- LTSharpe: issue [#51](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/51) is a different freeze (shader precompile, Proton, guard not installed); no load-hang issue in its tracker on 12:58. `TaskWaitDeadlockGuard=1` is installed in this session. The two busy-wait switches were set to 0 live at 12:57:24 (backup `.work/hang/OblivionPerfFix.ini.before_1257`); the hung game did not recover — inconclusive.

## Root cause (2026-12-20 13:04, full dump)

A full dump of the hung game (`rundll32 comsvcs.dll,MiniDump … full`, 10.75 GB, `.work/hang/full_1303.dmp`) read by `tools/hang_lua_stack.py` (Lua 5.4 closure → prototype → source on the game thread's stack): the only Lua function running is **`MoreQuickKeys/scripts/main.lua:79` — `widgetReady`**, whose one game call is `MQK_REF.LoadSlots()` (the WBP_MQK blueprint loading its slot save). It is called from the mod's hooks (`OnSaveStarted`, the quick-key wheel's `OnVisibilityChangedEvent`, the key binds): loading the mod's slot save from inside the game's own save or load waits for the game, while the game thread waits inside the hook — a self-wait that never ends. The `LoadSlots()` call inside `widgetReady` carries our English comment («Load its assignments before any assignment, menu event or autosave can replace its slots»): it came with the KOMP fixes of the extra quick-key slots (bugs 175, 179), so the hang is ours, not the author's.

Decision: [OWNER] 2026-12-20 13:04 «MoreQuickKeys» · «Удаляем иго из сборки 0.4.1» · «мне он давно не нравится». Removed from the owner's install at 13:05 (moved to `.work/mqk_removed/`, the `mods.txt` line dropped; restore = move the two folders back and add `MoreQuickKeys : 1`). The LTSharpe switches were put back to 1 (they were not the cause).

## Hypotheses before the root cause (ranked, kept for the record)

1. A Lua mod's hook calls a game function that waits for a lock or a task the game thread itself holds up the stack (a GC lock, a synchronous load, a render flush). Next: name the waiting function (`exe+0xFE6CB5`, `exe+0xFE7482`) by disassembly, and the Lua mod by a full dump or by elimination of the mods changed in the last two days.
2. The new LTSharpe 2.0.2 switches around task waits — not supported by the stack (no LTSharpe frame on the game thread), kept until the waiting function is named.

## Links

OblivionRemastered plan 139 (0.4.1); EXP-0707 (the crash before this run); `tools/hang_dump.py`, `tools/hang_stacks.py`.
