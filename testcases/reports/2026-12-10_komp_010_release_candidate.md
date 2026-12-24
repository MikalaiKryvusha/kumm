# Test run report — KOMP 0.1.0 release candidate

**Created:** 2026-12-10 22:02 +03:00 · **Run by:** Codex and independent reviewers · **Version/build:** KOMP Launcher and catalog 0.1.0, Windows x64, Oblivion Deluxe 1.512.105.0 (237883).

## 1. Work

Exercised the [0.1.0 release cases](../TC_komp_010_release.md), using the initial inventory from before Rabbit's Real Lights approval. The released installer source verifies archives, writes a recoverable plan and restores the original file hashes.

## 2. Contour

The published Windows binary ran in a synthetic WebView2 test and in a reconstructed isolated game copy. The owner's regular game saves and settings directory was separate. The game used a private saves and settings directory for the startup runs. The public release was not exercised.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-10 21:35 +03:00 | `node .work/komp-real-010/run-pack.cjs --russian --pause-russian` | Full RU applied and all target hashes matched. Full RU → Fixed RU succeeded after the game closed. The earlier guard refused the subsequent English step when a game from another directory was running. |
| 2 | 2026-12-10 21:41 +03:00 | `powershell.exe -NoProfile -File .work/komp-real-010/game-smoke.ps1 -Action Launch` | Full RU game startup reached a black window, then Unreal recorded a stack overflow before the title menu. |
| 3 | 2026-12-10 21:48 +03:00 | `node .work/komp-real-010/run-pack.cjs --resume-english` | Fixed RU → Full EN → clean passed with the final binary. The original hashes matched after removal. |
| 4 | 2026-12-10 21:49 +03:00 | `python -I .work/komp-real-010/archive-release.py` | Both ZIPs passed readback. The pack archive holds the catalog and its own files. |
| 5 | 2026-12-10 21:50 +03:00 | `node testcases/tools/komp-native-stand.cjs` | The executable extracted from the launcher ZIP passed all eight observation groups. |
| 6 | 2026-12-10 21:52 and 21:54 +03:00 | `powershell.exe -NoProfile -File .work/komp-real-010/game-smoke.ps1 -Action Launch` | Clean game and clean game with the missing AltarESPLocal entry removed both produced the same Unreal stack. The original plugin list was restored. |

## 4. Checks

Hygiene: Release published with zero compiler warnings/errors, the two archives passed CRC and SHA-256 readback, and the 5 GB voice archive matched its published SHA-256.

Functional run: Clicked the Windows launcher's install, language switch, downgrade, clean removal and recovery controls. Read the resulting dialogs, journal and file hashes. Compared the three actual Unreal dumps and the owner's save hashes.

| Case | Status | Observation |
|---|---|---|
| Windows choices and recovery | pass | Four combinations, both in-game language instructions, missing and corrupt originals, invalid input and a confirmed recovered case. |
| Native strict review | pass | Round eight replayed the slow folder selection and blocked writes only for a running process in the selected folder. |
| Russian on an isolated game copy | pass | The files confirmed Segnetofaza, All Original Voices Deluxe, three voice BSAs and the voice PAK. |
| Switch and clean | pass | The original Plugin list, voice archives and foreign file hashes matched. Both Altar BSAs and corresponding ESPs matched the working installation. |
| Game menu, dialogue and reload | blocked | The same recursive graphics callback crashed with Full RU and with the pack removed. The next controlled launch uses the working display configuration and omits the forced test window. |

## 5. Found

- [Startup stack overflow](../../bugs/165_DONE_komp_010_startup_game_thread_stack_overflow.md).
- The system tar rejected the exact ZIP64 from SynthVoiceRu. The final executable read and applied it through .NET. System tar handled the tested RAR and 7z inputs.

## 6. Traces

- Independent strict review `.work/komp-native/run-OVW7u7/result.json`. Extracted ZIP run `.work/komp-native/run-be4MIr/result.json`.
- Main file run `.work/komp-real-010/real-stand/run-dVlUqY` and recovery of original files `.work/komp-real-010/real-stand/run-H3lkWF/result.json`.
- Release candidates and checksums `.work/komp-real-010/release-candidates/`. Unreal reports `.work/komp-real-010/real-stand/game-user/Saved/Crashes`.

## 7. Verdict

**partial** — the launcher and file transitions pass. Gameplay, dialogue and save/reload await a run with the working display settings.
