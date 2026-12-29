# Two-copy feasibility · single process

## 1. Work

29 December 2026, 13:26 Minsk. [OWNER] «Если например, тестировать логику нужно. Графика не важна. Ставить 1080p, минимальные настройки графики, два виртуальных рабочих стола, два дев пульта. Может могло бы получиться?»

Assess memory for logic tests. Keep the existing single-instance guard, do not launch a second process. First check an installed process with a disposable hero. Compare available RAM, charge, dedicated and shared graphics memory. Working set includes shared pages. A second process may share some of them.

### Save selection

Apply the [29 December clarification](../../PROJECT_HISTORY.md#29-december-2026--test-save-selection) from 13:55 Minsk. Explicitly load a known full manual slot on subsequent tests. Preserve the file, hash, hero, version, place, conditions and expected state with its test. Check the loaded state. Refuse an autosave, quicksave, latest slot, Continue, duplicate, stale or partial match. Never confirm a different selection on retry.

Test sessions may suppress autosaves temporarily. Verify restoration of the original preferences and saves on exit. Shared autosave output alone does not decide whether two instances are feasible. Any future paired test would need distinct manual output slots and verified isolation. Keep the single-instance policy in effect.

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

Partial. No headroom for another comparable process without paging or eviction. A cold low launch with independent profiles would be a different test. No second process started. See InstallTransaction.cs Play and the protected stand's single save root.
