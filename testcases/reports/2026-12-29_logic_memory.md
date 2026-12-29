# Two-copy feasibility · single process

## 1. Work

29 December 2026, 13:26 Minsk. [OWNER] «Если например, тестировать логику нужно. Графика не важна. Ставить 1080p, минимальные настройки графики, два виртуальных рабочих стола, два дев пульта. Может могло бы получиться?»

The initial measurement covered one process. [Updated order at 15:11](../../PROJECT_HISTORY.md#29-december-2026--two-concurrent-logic-stands). Permit the second Play in launcher debug mode. Keep ordinary Play and all installation changes protected. Compare useful parallel work, available RAM, charge, dedicated and shared graphics memory.

### Save selection

The current target is 1280×720 from startup with the lowest graphics settings. Verify actual texture resolution controls, memory and the window dimensions. The older 1080p data remains a baseline.

- [ ] One ordinary Play allowed. Reject duplicate ordinary Play. Accept the second debug Play from the same directory. Check for an independent process and window. Do not satisfy the waiter with the earlier window. Keep third launch, cancel-other, update and removal blocked.
- [ ] Exercise the production launcher path on a private pair of desktops with the same installation. Compare time for matched independent logic actions in one and both. Reject mixed channels. Verify restoration after both processes exit.

Apply the [29 December clarification](../../PROJECT_HISTORY.md#29-december-2026--test-save-selection) from 13:55 Minsk. Explicitly load a known full manual slot on subsequent tests. Preserve the file, hash, hero, version, place, conditions and expected state with its test. Check the loaded state. Refuse an autosave, quicksave, latest slot, Continue, duplicate, stale or partial match. Never confirm a different selection on retry.

Test sessions may suppress autosaves temporarily. Verify restoration of the original preferences and saves on exit. Shared autosave output alone does not decide whether two instances are feasible. Use separate pults, desktops and manual output slots. Keep one coordinator lease through both exits.

## 2. Contour

Windows 1.512.105.0 Full RU d15, guarded hidden Play, normal load then transient 1920x1080, requested low scalability and 30 FPS cap. One static exterior, no performance claim. Verify actual size and flags after at least 30 s.

## 3. Runs

2026-12-29 13:30 +03:00 · `python -B -u -X utf8 .work/coord33/shore37.py prepare d1537logic`. Use start and cleanup on this label only.

## 4. Checks

Hygiene: meter negative controls and process identity.
Functional run: 13:30–13:35 +03:00. Start and cleanup with the same runner, PID 30652. `python -B -X utf8 .work/coord37/logic.py <n> <action>` ops 001–003 normal graphics after 32 s. 004 requested low groups, windowed 1920x1080 and cap 30. 005–007 after 30 s confirmed all 11 scalability groups at zero, unchanged camera position, cap 30 and reflections disabled. 008 returned the standard Documents save root. 009 normal exit. `python -B -I -X utf8 .work/coord36/lake36/pid_meter.py 30652 --started 134430138438089906 --count 33 --interval 1` in the low phase. Earlier sample set used count 105.
- [x] Actual window 1920x1080 confirmed by capture dimensions. No claim about internal render resolution, actual FPS or a cold start on low.
- [x] Low phase, 33 observations over 32.08 s. Process working set 12.15–13.29 GiB, private commit 18.74–19.93 GiB, dedicated GPU 7.48–7.51 GiB. System available RAM 3.49–4.87 GiB, available commit 13.02–15.13 GiB. GPU free 6002 MiB via nvidia-smi during the interval. Working set was still growing. These are sample bounds.
- [x] Exit 0. 64 originals, receiver, preferences and 899 hashes verified with both d15 receipts. Lease FREE at 13:35.

## 5. Found

- The launcher refuses another running Oblivion instance. Private user path arguments are rejected for the OBSE launch route. Two desktops alone cannot isolate files.

## 6. Traces

Media: diagnostic only, d1537logic/time.txt on the private recording drive. Low settings unsuitable for release. Local .work/coord37/startup.jsonl and low1080.jsonl. Startup series starts 22.5 s after process creation. The switch is between the series, no measured transition.

## 7. Verdict

Partial. No headroom for another comparable process without paging or eviction. A cold low launch with independent profiles would be a different test. No second process started. The actual release guards are identified below.

## Debug launcher · shift 38

InstallTransaction.cs belongs to the earlier launcher. The released 0.6.0 build uses KrinikOblivionLauncher.cs Play, KrinikOblivionInstall.cs Launch and KrinikOblivionStart.cs Look. [Order](../../PROJECT_HISTORY.md#29-december-2026--two-concurrent-logic-stands). Branch feature/logic_stands, cc1a809 over 1cafa40 in .work/ft_logic_stands. No release. The authorization is for team logic tests exclusively.

Hygiene: Built both executables with `python -B -I -X utf8 .work/ft_logic_stands/KrinikOblivionLauncher/build.py` and the same command with `--debug`. The latter alone defines DEBUG and writes the _debug.exe. The launcher sees KOMP_STAND_ID=B before Play. The original process must match the shipping executable under the same game root. The operation lock remains. Only startup, window detection and cancellation treat the first process separately. Normal installation and update guards still see the full list. One launcher at a time. Start B after launcher A has exited, with game A still open.

Functional run: 29 December 15:19–15:21 Minsk. The current pack publisher refused synthetic old manifests without their guide. Used the matching pack publisher from launcher-v0.6.0 for the disposable fixtures in .work/coord38/test_tree with the new executable 365edb009a63. `python -B -X utf8 testcases/tools/komp060_window.py .work/coord38/regular2 G` passed G1 and G2 in RU and EN. `python -B -X utf8 testcases/tools/komp060_start.py .work/coord38/startup S1,S2,S4` passed both languages. These check normal refusal, other folders, window readiness, cancellation and retry, and returning after a failed startup. A simultaneous initial fixture exited early while LauncherInstance was occupied. Serialized subsequent tests.

At 15:22 `python -B -I -X utf8 .work/coord37/art37/play38.py` passed. At 15:23 `python -B -I -X utf8 testcases/tools/komp_debug_pair.py --tree .work/ft_logic_stands --work .work/coord38` repeated against the actual binaries with synthetic clients. The original process 38044 kept HWND 62851152 during a normal B refusal, cancellation of delayed B 25288, successful B 35032 and third refusal. Both exited. Private debug_pair_747f02bd.log. At 15:25 art37 also verified distinct desktops and state directories, PID 33164 and 29108, debug_desktops_1e22f743.log. No actual paired game yet. No measured speedup.

Next: .work/coord37/ports37/DUAL.md and .work/coord38/world38/DUAL.md. Integrate their independent receiver and meter with one shared protective wrapper. Verify cold 720p, texture residency and repeatable slot selection. Compare the same 30 independent observations on A alone and the paired interval A+B. Do not mix launcher fixtures, receiver doubles or the earlier low phase into those results.
