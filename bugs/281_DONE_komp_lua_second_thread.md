# Bug 281 — our own Lua runs on a second thread and can crash the game inside UE4SS

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 the counter is out since 0.4.5, the manager and the character saver pass in the game, [report](../testcases/reports/2026-12-24_komp046_lua281.md), closed with the release of 0.4.6
**Severity:** S1, a crash to the desktop, the code is in every Full from 0.4.1 to 0.4.4
**Version/build:** UE4SS 4.0.0 30afe5ff, KrinikOblivionTweaks builds 1 to 10 · **When/context:** 23 December 2026 23:13 +03:00, the control run m1 of [the amulet](../testcases/TC_komp_amulet.md)
**Goal:** Avoid. No Lua of ours runs outside the game thread while the player plays.
**Fixing:** this session, pack 0.4.5.

## Symptom

Half a second after a travel into a cave the game is gone: EXCEPTION_ACCESS_VIOLATION, reading 0x10068746206, at UE4SS.dll+C81470, the whole upper stack is UE4SS. No module of ours or of OblivionPerfFix stands on it.

## Forensics

- `OblivionPerfFix-crash.1.txt` of 23:13:46, record `UECC-Windows-E07AC3E2…`. The travel began 3.9 s before, cell 0002EE57.
- The run had `watch.lua` of the stand in KrinikOblivionTweaks: five hooks and three delayed calls for every event of the body of the hero, 238 events in two minutes. The amulet module itself was NOT loaded.
- The same mod starts `LoopAsync(500, …)` for the FPS counter, since 0.4.1.

## Root cause

`LoopAsync`, `ExecuteAsync` and `ExecuteWithDelay` call the Lua of a mod on a worker thread of UE4SS. The hooks and the delayed calls of the game thread run in the same Lua state without a common lock. When both meet, the memory of Lua is damaged and the next access falls, UE4SS issue 1180. UE4SS marks both functions as deprecated for this reason ([upgrade guide](https://github.com/ue4ss-re/re-ue4ss/blob/main/docs/upgrade-guide.md)) and offers `LoopInGameThreadWithDelay`, which our build has.

We had paid for it in Conan: EXP-0062, [bug 85](85_DONE_conan_crash_keybind_lua_races_game_thread.md), guard `ConanExiles/_config/check-lua-game-thread.py`. The rule never came over to the Oblivion pack.

[AI] That this very crash came from the loop is likely and not proven: a race leaves no witness, and the remote of the stand, KompScene, uses `LoopAsync` too, in a state of its own. [/AI] The repair does not depend on it, the pattern is a fault by itself. The seat mods045 read the source of UE4SS 30afe5ff on 23 December: neither the hook of a native function nor the background thread takes the lock, so the cause stands.

**INTENT:** code does two calls a second on a foreign thread; the counter needs one call a half second; UE4SS says such work belongs to the game thread.

## Fix

- [x] KrinikOblivionTweaks: `LoopInGameThreadWithDelay` in place of `LoopAsync` with `ExecuteInGameThread` inside, build 12, branch `0.4.5`, public 4d9ce6a.
- [ ] KrinikOblivionManager, for 0.4.6, branch `feature/lua-one-thread` of both repositories. ✅ Written on 24 December 2026: the pipe of the button «Отзыв» is kept for the session and never closed, so nobody waits for it, the retry for UE4SS 3.0.1 is gone. All eight variants of c6 bring the same UE4SS.dll, 3843d81a8280, with both timers of the game thread. Open: the row in the composer, the game.
- [ ] KrinikOblivionCharacterSaver: `portrait.lua` and `shutter.lua`, only while a hero is saved, for 0.4.6, the same branch. ✅ Written: `ExecuteInGameThreadWithDelay`. The replay `testcases/tools/komp_shutter107.lua` passes, the old file fails it. Open: the row in the composer, a run in the editor.
- [x] **The row in the composer,** 24 December 2026, 03:46, seat lua046: `tools/pack050/one_thread.py`, row `one_thread`, build 2 of both mods. Fed with the sources of before it makes the released files again, both languages, but for the line ends. The guard names KrinikOblivionHideUI alone and is green, 21 tests pass. The step refuses another base and a changed script without a row in its list. The trial pack cf6813a56d57, `.work/lua281/t1`, differs from candidate c6 in two files of Fixed Vanilla and six of Full, all of them of these two mods.
- [x] **The run in the game,** 24 December 2026 08:35 to 08:41, [report](../testcases/reports/2026-12-24_komp046_lua281.md): the menu in both languages, the button, the portrait, a cancelled one, a failed one. One command, `testcases/tools/komp_lua281.py turn <folder of the installed pack>`, [cases](../testcases/TC_komp_lua281.md), after the release of 0.4.5.
- [x] **Found by that run, old, build 1 has it too:** a cancelled export left its picture of 0.5 MB in the folder of the presets, the library writes on a thread of its own and was later than the removal. KrinikOblivionCharacterSaver build 3 goes on looking for two seconds, private 7751b0f, public 6ce064a, `test_portrait.py`. Seen gone at 09:06, build 3 stands in `0.4.6`.
- [x] A guard in the composer, `test_no_lua_of_ours_loops_on_a_second_thread`: it sees the fault of 0.4.4 and names the three files above and KrinikOblivionHideUI, one key and no hook.
- [ ] 🔴 **The rewritten AutoLocalMap opened the world map in a town,** run r1 of 24 December 2026: `GetWorld()` of the view models is empty in the game. It asks the window of the game now, branch `0.4.5` ead8369, tests pass, not in the game yet. [Report](../testcases/reports/2026-12-24_komp045_r1.md).
- [x] AutoLocalMap polled five times a second from the foreign thread, the map closed or not. No loop any more, the mod answers the native calls of the menu, seat mods045, `feature/mods045` aa54be8. MToCloseMap closed the menu from the thread of the keys, repaired by the same step. Not in the game yet.
- [ ] The counter in the game: it counts, the switch of the game turns it on and off, its cost line comes once a minute.

**TWINS:** searched `LoopAsync|ExecuteAsync|ExecuteWithDelay` in all Lua of the installed Full — found in ours 5 places in 4 files, above; in mods of others AutoLocalMap (7), DynamicMagicCrafting (1, only without the new functions), TesSyncMapInjector (2, before the world), the remote of the stand (4, never shipped). MToCloseMap was found by the seat mods045.

**The foreign ones,** read whole on 24 December 2026: DynamicMagicCrafting calls the second thread only where the new functions are missing, never in our pack, [card](../ideas/oblivion/nexus-3484.md). TesSyncMapInjector writes the list of models from the second thread at every start, and the loader MSPR has written the same before it: take it out, [card](../ideas/oblivion/nexus-1272.md), Nikolai decides. Without it no Lua of Full works on a second thread any more, but for single keys: KrinikOblivionHideUI, MToCloseMap, which hands its work to the game thread, and BPModLoaderMod of UE4SS.

**Hygiene:** 21 tests of the composer, the replay of the shutter, `luac` over all Lua of both mods. **Functional run:** two starts of the trial pack of 0.4.6, Full RU and Full EN, [report](../testcases/reports/2026-12-24_komp046_lua281.md). A third start for the editor alone, all its cases pass, the hero walks afterwards.

## Links

[the amulet](../ideas/oblivion/nexus-5865.md) · [plan 178](../../OblivionRemastered/plans/178_komp045.md) · [bug 171](171_DONE_komp_manager_worker.md), an earlier crash of the manager on a worker

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The manager and the character saver work in the game thread alone, the counter had left with 0.4.5.
- Where: pack 0.4.6.
- How verified: Cases M1 to M5 and S1 to S9 in the game, [report](../testcases/reports/2026-12-24_komp046_lua281.md).
