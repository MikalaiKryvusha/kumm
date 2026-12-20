# KOMP · Read-only death attribution in Full RU

**Created:** 2026-12-20 14:08 +03:00 · **Version/build:** development Full RU, 0.4.0 receipt c3321f649cde with the installed diagnostic KillSlowMotion script. [Cases](../TC_komp_kill_credit.md).

## 1. Work

Check which actor the game credits on kills. Compare it with the last health debit per victim. No slowdown fix in this run.

## 2. Contour

REAL WORLD: accumulated Full RU and player data on the owner's main Windows account. Normal Play from the desktop shortcut, Mainspring Loader 0.6.0 API 40. The temporary observer uses the API 39 rules header with read-only AFTER subscriptions. The remote and slowdown files matched prelaunch hashes at the title screen.

## 3. Runs

- 2026-12-20 14:06 +03:00 · MSVC x64 in `.work/killprobe`. Built `cl /O2 /MT /LD /std:c++17 /I..\komp112\manager215\sdk\src\include tracer.cpp /Fe:KrinikKillTrace203.dll` and `cl /O2 /MT /std:c++17 /I..\komp112\manager215\sdk\src\include check.cpp KrinikKillTrace203.lib`. Ran `check.exe rollback`, `check.exe`, `python -B -I -X utf8 read.py 18552` against simulated inputs.
- 2026-12-20 14:07 +03:00 · Created only the new DLL in MSPR/mods with no overwrite. Guarded `powershell -NoProfile -File testcases/tools/komp-editor/start.ps1 -Backup backup71`, 63 backed up files. Process 7476. The wrapper removes its own DLL after exit if the hash matches. `python -B -I -X utf8 testcases/tools/komp-scene/scene.py doctor`, `selftest --timeout 15`, `widgets TitleScreen`. Read `python -B -I -X utf8 .work/killprobe/read.py 7476`.

## 4. Checks

Hygiene: simulated API 38 rejection, third subscription failure and rollback, new API 40 registration, four pairs of read-only records passed. Simulation PID 18552 is excluded from all game results.

Functional run: desktop launch passed. Supported executable, active trace at 14:07:28, matching PID, one real plugin load in the trace and title widget observed. In the 14:08–14:10 sample 18 hits, no AFTER kill and no EFFECT_HEALTH_DAMAGE reached the trace. No dropped rows. Peak measured time inside the observation code was 9.1 microseconds, total 68.6 microseconds including the load row. No frame comparison in this run.

- Sword 00066C44 at FF000865, bow 00047ACA at FF000861 and fists at FF00086C. Matched weapon records in Oblivion.esm. FF000865 later attacked FF000862.
- Shock FX from the player at 14:09:42.752 and 14:09:58.529. Ragdolls of FF00086C and FF000865 respectively followed after 7 and 10 ms. Empty effect targets. No touch or projectile attribution from the health trace. No claim that these casts killed the creatures.
- At 14:11:07 and 14:11:12 the read-only remote calls `call.py killstate schema` and `call.py killstate death` inspected the current actors, using `.work/killprobe/state/probes54.lua` with the original remote restored and checked by hash after each call. All four had IsDead and IsDeadFromKilled false. IsUnconscious was true on FF000862 (sheep) and FF000865 (mudcrab), false on FF000861 and FF00086C. The observation was after combat. It is not a trace of the transition.

### Follow-up on the same live process

2026-12-20 14:15–14:21 +03:00 · `call.py touchtrace on` recorded the pawn and game speed after a fall. The player ran the fights by preference («я не играю, я помогаю тебе тестировать. мне сильно проще бегать и убивать крабов»). At 14:17 [OWNER] «дай мне там сметрную крысу». `call.py mortalrat first` added one CreatureRat, FormID 00025314. `call.py killstate death` verified the fresh FF0008EC with 4 HP. At 14:19 `call.py beforetrace` added a second read-only SDK subscriber. The developer actions file was restored by hash after each use. `python -B -I -X utf8 .work/killprobe/read.py 74762` reads that subscriber's file. Its suffix denotes the second stream for PID 7476. Its KILL rows are BEFORE only.

| Time | Input | Recorded result |
|---|---|---|
| 14:15:34 | Player shock touch | FF00086C matched Target Actor and the falling actor. Empty CollidedActor. KO true, dead false, speed 1.0. |
| 14:15:50 | Crab hits sheep | FF000865 attacked FF000862. KO true, dead false, speed 1.0. |
| 14:17:58 | Player frost touch on rat | KILL AFTER 39 for FF0008EC, killer 14. Spell 000A97EF, FRDG, range 1, health taken 4. KO false, dead true, speed 1.0. |
| 14:20:26 | Player frost touch on crab | EFFECT applied. KILL BEFORE 48 for FF000865, killer 14, essential, 0 HP. No AFTER death. KO true, dead false, speed 1.0. |
| 14:20:33 | Player shock touch on crab | EFFECT applied. KILL BEFORE 49 for FF00086C, killer 14, essential, 0 HP. No AFTER death. KO true, dead false, speed 1.0. |

## 5. Found

- The first observer build lacked the wide formatting header. Added it and rebuilt before launch.
- The loader reported existing content overlap warnings. No observer activation error at startup.

## 6. Traces

`.work/killprobe/trace_7476.bin`, `MSPR/logs/MSPR.log`, `ue4ss/UE4SS.log`, `.work/komp-editor/backup71.hashes.json`. Observer SHA-256 `FD68BCCC20E403C3905879D28DA3F0E47600303CB73A407EEC838F38C3D2E135`. A target or killer of FFFFFFFF means the SDK did not return actor traits. Zero means no actor or no FormID. Treat both as unknown.

## 7. Verdict

Partial. Verified attribution for two touch knockouts and one genuine touch kill. The existing slowdown missed them. Return to normal speed with a corrected mod, cost and negative cases remain open.
