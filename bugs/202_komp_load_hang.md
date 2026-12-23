# Bug 202 — Oblivion: the game hangs while loading a save («уже который раз за два дня»)

**Status:** 🔬 research · **Severity:** S1 (the owner's play is lost each time; HOUSE_RULES 38: a hang is critical)
**Version/build:** Full RU 0.4.0-rc1 install + the 0.4.1 work (LTSharpe 2.0.2 since 2026-12-19, KrinikOblivionTweaks, «Облики» 0.9.0, KillSlowMotion 0.7 s, Better Infoboxes Outlined, MagicProjectileLights 5758 since 12:50)
**When/context:** 2026-12-20 12:53, Nikolai loading his save after the restart; reported 12:54
**Fixing:** this session

## 23 December 2026 08:35 · a hang while loading, without MoreQuickKeys

- **Seen once,** the stand of the voices, pack 7adb21c33264 (0.4.3 with the voices, not published), Full RU, Continue from the title into the test save `.work/save276/overlay_clean`. The same save had loaded on this pack at 08:31, and on 0.4.2 in about ten starts of the night. MoreQuickKeys has not been in the pack since 0.4.1, so this is another case than below.
- The window did not answer from 08:35:44 on, UE4SS.log stands still at that moment, about one core busy, the process alive at 08:39.
- Two dumps 30 s apart show the same stack of the game thread: `NtDelayExecution` ← `SwitchToThread` ← exe+0xF2F726 ← exe+0xF5ED14 ← exe+0x3D7D93E ← exe+0xDF2130 ← exe+0x102F175 ← exe+0x102F3DD and further into the engine tick. It turns in a waiting loop of the engine itself. No Lua function and no mod stands on that stack, only the ProcessEvent hook of UE4SS far below.
- **The other threads,** `python -I -X utf8 tools/hang_groups.py <stacks.txt>`: 224 threads are 64 different stacks, nearly all asleep. Three stand out. tid 26516 and 40680 turn in the same waiting function as the game thread (return address exe+0xF5ED1E, called from exe+0xDF2130 ← exe+0x37F7571, and from exe+0x26B3B0B). tid 38368 waits in exe+0xE32330, called through version.dll+0x220798, the hooks of LTSharpe. [AI] So it looks like threads that wait for each other, and LTSharpe takes part in one of these waits. Neither is proven. [/AI]
- Traces: `KUMM/.work/hang_0835`, `h.dmp`, `h2.dmp`, `h.cdb.txt`, `stacks.txt`, `UE4SS.log`.
- [ ] Next: name exe+0xF2F726 and its caller, which queue or task it waits for, and look at the other threads in `stacks.txt` for the one that should have finished it. Then count loads on the pack with the voices as below, before 0.4.3 with the voices goes out.
- [x] **Control, 0.4.2, 23 December 08:41 to 08:55:** eight starts in a row through Play and Continue into the same save, eight reached the world, 101 to 107 s each with the quit, `python -B -X utf8 testcases/tools/komp_loads.py v042 08:55`. With the pack of the voices two starts of the morning reached the world and one hung. Too few to blame the voices.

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
