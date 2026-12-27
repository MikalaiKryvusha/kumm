# Bug 320 · UE4SS crash while preparing an Arena take

**Status:** open. **Severity:** S2. Steam 1.512.105.0, Full RU d5 24c5e387fe26 with the developer remote, 27 December 2026 22:27:36 Minsk.

## Symptom and reproduction

Run f5d. After Kvatch, enter ArenaMatchCell. Verify the two live fighters and preview the camera, then start a fresh Arena take. The process exited with code 3 before a movie existed. The reserved name is spent. Occurrence once, repeatability unknown. The save guard restored and verified 64 files.

## Forensics

- UECC-Windows-6CDF531F4C597C8648E61F8D8BBE7EC8_0000, GameThread, invalid read, frames UE4SS+c74028, +2de7f0, +2f0e3a. No proof of which mod caused it.
- The client journal `.work/komp_remote/6b3164b034cad0c1.jsonl` shows dispatch and no_reply on tempmenu f7e24ae068654c2881106112c76985d2. UE4SS.log line 1385 records receipt. The previous request returned, the next start was not observed. Never replay a command from a blocked session.
- The installed and source main.lua SHA-256 both began c4d5b6811467. Its worker callback shared Lua state with game-thread callbacks and async replies. [Bug 281](281_DONE_komp_lua_second_thread.md) describes the same risk. Causation for this crash is unconfirmed.

## Fix plan and acceptance

**Second occurrence outside the Arena, 28 December 2026 00:19:17 Minsk.** [Full RU d6, d629magic2](../testcases/reports/2026-12-28_komp060_live29.md). The installed receiver had reverted to c4d5b6811467. During D4 setup the game exited with code 3. Crash UECC-Windows-248AAA524B9666BB357C6F9BDACA5ED2_0000, PID 25540, read at 0x65, UE4SS+c74028, +2de1fc, +2dac7a. The top frame and mailbox stage match f5d. The subsequent frames differ. In session 6b317fc31083c134, tempmenu 88532313c24f44f79aee249b63c4ee0f reached received, never started. The previous request returned. The client blocked at 00:19:31. No replay. The last native deletion completed at 00:18:56. A shared cause is plausible, still unconfirmed. Verify a fresh independent workload with the single-thread receiver. Channel suite 16/16 and receiver fixture 10/10 passed before the switch.

Run the existing 350 ms mailbox poll, dispatch and reply on the game thread. Keep session, self-test, expiration, rejection, atomic reply and no-replay guards. Test the actual Lua mailbox against the Python client with refusal, timeout, lost response and new boot. Check idle and active cost. On a fresh guarded boot verify the actual installed script, menu, world hold, ordinary and refused actions, actor identities, clean Arena take, no channel errors and save restoration. Compare frame times with the old remote. Keep the issue open until the live checks.

## Decisions made without the owner

No player-facing feature or footage removed. The change concerns the local developer stand only.

## 22:35 · source and offline checks

The sender's tempmenu request corresponds to the BOX visibility read after three no-window replies. The same sequence completed in the Arena preview. Dispatch now records loading, queueing, entered, initializing and checking under the request ID before started. The receiver uses LoopInGameThreadWithDelay and ExecuteInGameThreadAfterFrames. The caller still blocks on any unknown outcome.

Ran `python -B -I -X utf8 testcases/tools/komp-scene/test_channel.py` against the working pair and against a temporary copy combining receiver cf77b8a23330 with installed actions 5a74959b92d8. All 16 cases passed on both. The idle probe issued no job in 1,000 calls. The standalone clock quantized samples to milliseconds, so no frame-cost verdict. The installed receiver still starts with c4d5b6811467. Preserve its private actions file on deployment. No live retry.

## 22:57 · protected f5e smoke

The operator installed receiver cf77b8a23330 with unchanged actions 5a74959b92d8 on a fresh process. The coordinator checked both hashes and read the guard and client journals. World loaded at 22:54:43, STAYED 32 s. Session 6b316ce010cdf9cb accepted self-test, rejected an unknown action and answered 60 numbered requests in 21.7 s. Three passes over WINDOW, WINDOW, POPUP and BOX returned. The isolated timing probe averaged 28 microseconds per idle poll and 2.22 ms per load of the action file. No frame-rate comparison yet.

Further evidence on 28 December. [Three fresh boots in Full d6](../testcases/reports/2026-12-28_komp060_live29.md), updated receiver cf77b8a23330, unchanged actions, 271 successful replies and three clean exits. D4 completed. The old session remains blocked. No Arena repeat or frame comparison, so the cause stays open.

The pilot capture in the diagnostic script concatenated two Lua chunks without a separator. Request 4ee20853ea4a4a7fa98b19b2f3409c9e stopped at loading, and the sender journal confirms REJECTED before execution. The operator fixed the join, checked the bad and good syntax offline, then completed the remaining capture on a new path. No unacknowledged operation was repeated. `hold320b.mp4` has 120 frames, 3840 × 2160, two seconds. The following alive check passed. Of 91 requests, 89 completed, one intentional rejection reached checking, and one syntax refusal stopped at loading. See `.work/film4/kit/f5e_remote320_225524.out` and `f5e_remote320_225702.out`. No conclusion yet about the Arena crash.
