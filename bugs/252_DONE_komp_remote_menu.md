# Bug 252 · Optional quick keys widget blocks the developer remote

> ✅ **DONE, the developer remote, never in a pack.** The section at the end says how it was verified, the status lines below are history.

21 December 2026 · Full RU 0.4.1 · KompScene on game 1.512.105.0 · Windows · S2 developer workflow

[OWNER] 17:57 «неужели нет возможности выполнять команды через твой дев пульт? не забирая управление» · 17:59 «чини, я пока поиграю немного».

## Reproduction and scope

In the owner's game the installed actions.lua called slotWidget before querying the UI subsystem. With no WBP_MQK_C it raised “no widget” at line 393. UE4SS logged action-error for 8c54cf32bc3049e49ae1485176fd5abc. The client journal 6b2939752dbc0a26 recorded ERROR. Doctor confirmed the block on PID 25236. Preserve that pending file and the ongoing game. No foreground input, restart, gameplay change or save operation. See [transport rules](../testcases/tools/komp-scene/REMOTE.md).

INTENT: Отсутствие виджета срывало чтение меню. Пульт должен вернуть доступные сведения и сохранить блокировку при неизвестном результате команды.

The repository lacks the installed menustate action. The editor overlay alone defines kcscmd and catches dispatch errors as success. Share the stable actions between the development install and repository, preserve the other local probes and protect the 45-second travel interval. No release pack changes.

## Cases and checklist

- [x] Reproduce the failure on a copy of the exact installed Lua files with the real sender and receiver.
- [x] Test absent, invalid, hidden, visible and throwing widgets and absent subsystem. Distinguish unknown from false. Check recovery in the same boot.
- [x] Check an unknown action and refused console input before dispatch, then a valid command once without input or window activation. Check travel at 44 and 45 seconds. Verify the local player context and no frame callbacks added.
- [x] Retain the block on side effect followed by failure, lost reply, wrong boot and attempted retry. Exercise the assembled editor probes and the installed pair in isolation.
- [x] Back up both installed scripts. Check the deployment by hash and verify no new requests or changed pending lock on the owner's game.
- [ ] On a fresh game session, check menustate with and without the optional widget, then a harmless engine read and independent output. No automatic replay.

## Run report · 21 December 2026 18:06 Minsk

Update 18:15 Minsk. New game process 3584, session 6b2942344a9f31f7. Self-test passed. The same menustate operation returned OK visible=unknown ui=false twice around a background r.VSync query with no value supplied. The receiver returned OK submitted once and doctor stayed READY. Class field readback followed. No keyboard, mouse or focus changes. This proves continuity on missing WBP_MQK_C. A visible overlay and independent console output are still unverified in game.

Installed locally, engine verification pending. Windows, Python 3.14 and Lua 5.4.6. Source and installed sender/receiver tested with simulated UE4SS objects in temporary directories. The pre-fix installed copy reproduced actions.lua:393 “no widget” in test_menu_then_background_command. The editor overlay also needed its NotifyOnNewObject registration represented in the fixture.

Run python -B -I -X utf8 testcases/tools/komp-scene/test_channel.py with the default scripts, then KOMP_TEST_LUA_DIR set to each of .work/remote252/stage, .work/remote252/editor and the installed KompScene/Scripts. Results in order were 12/12, 12/12, 12/12 and 12/12. The editor copy included 14 probe files. The CLI with the isolated channel returned OK visible=unknown ui=true, then OK submitted with one player.getlevel dispatch, then the existing bow action with one item command. The fixtures did not touch the live player. Travel rejected at 44 seconds and passed at 45. A dispatch throwing after the command kept the client blocked. No new frame callbacks or polling loops. Actual frame time unmeasured.

Backups and the original journal are in .work/remote252/before. All 121 installed handlers retained. Installed SHA-256 prefixes c4d5b6811467 (main.lua), 5a74959b92d8 (actions.lua) matched staging. Passive doctor returned CHANNEL_BLOCKED on 25236 as expected. The process responded, and pending and journal bytes matched the snapshots.

Review covered six installed callers of the strict quick-key helper, the editor override, the shared controller path, preflight boundaries, failure after execution, session changes and the release boundary. Menu visibility now tolerates missing objects. The six other operations require the widget before dispatch. The editor inherits the base action. The receiver continues to block on ambiguous failures. No changes to the distributed pack.

## Reply read · 21 December 2026 21:48:24 Minsk

INTENT: One PermissionError interrupted a completed observation. A denied read should retry only the same reply within the original timeout. A permanent failure must leave the session locked. ChannelTest.test_locked_reply and test_permanent_reply_lock cover both. Boot 6b29741854a16f02, f45af6bb3f404fdbb651d767eb13dbcc, Lua returned, Windows denied access at channel_guard.py:195, then the matching file was readable. Cause of the transient lock unknown. Series stopped, closed via its window, 64 files verified. TWINS: one reply.read_text in testcases/tools. No resend or clearing the pending lock.

21:52 Minsk. Same-ID read retry within original deadline. All 14 channel tests passed. Fresh game completed five group sweeps and quit. [Evidence](../testcases/reports/2026-12-21_komp_fps259.md#fifth-command-and-reader-recovery).

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: a missing widget is reported as unknown and no longer ends the command, a denied read of an answer is tried again.
- Where: the developer remote, never in a pack.
- How verified: 14 tests of the channel and a fresh game with five sweeps, [run](../testcases/reports/2026-12-21_komp_fps259.md). More Quick Keys, whose widget was missing, left the pack with 0.4.1, so every later run is this case.
