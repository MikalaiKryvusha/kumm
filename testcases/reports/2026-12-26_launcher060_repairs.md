# Test run report · launcher 0.6.0, the repairs after the first review

> **Created:** 2026-12-26 22:20 +03:00 Minsk · coordinator 14
> **Parent:** [epic 84](../../plans/84_EPIC_launcher060.md), the table of findings · [bug 304](../../bugs/304_DONE_komp_ue4ss_fault_at_start.md)
> **Version:** KrinikOblivionLauncher_0.6.0.exe, SHA-256 7bc6d983593be88f338054608cfc07b8eb20dd5ecfa31cbc8fc79eb8f522f749, branch feature/launcher-dead-ends c0f160a. Local, not published

## Work

The findings I1, I2, I3, M1, M2, M4, M5, M7, M8, M9 and M11 of the independent review of 5a620b6, and one more defect found by these runs: a button pressed in the moment the loader has just made the game ended in a NullReferenceException of .NET, `Process.MainModule` of a process without modules.

## Contour

Made-up games of small files under `.work/tmp`, the built EXE, its installer called one process per step. Windows of the launcher on a private desktop. The red control is the EXE built again out of 5a620b6, its digest bd647c7ce4c7 equals the file the first reviewer had. The real start: Full RU t24 28537dfa20c5 by the game seat, [its report](2026-12-26_launcher060_slow_start.md).

REAL WORLD: accumulated, his installation of t24 with its saves guarded; data and machine, his machine; path, the button «Играть» of this EXE on a hidden desktop.

## Runs

| Moment | Command | Outcome |
|---|---|---|
| 2026-12-26 21:57 +03:00 | `komp060_manifest.py`, `komp056_settings.py`, `komp_arch045.py` | exit 0 three times, on b102a795, the same source without the repair of the just-made game |
| 2026-12-26 22:02 +03:00 | `komp_hidden.py <log> python komp060_failed_start.py <sources>` | 16 rows, one over its time limit: 794 ms, the wait of .NET itself. The limit of that artificial row is 2500 ms since. Again at 22:29: cases 16 bad 0 |
| 2026-12-26 22:02 +03:00 | `komp060_ways_back.py <sources>` | 6 of 6 |
| 2026-12-26 22:02 +03:00 | `KOMP_LAUNCHER_EXE=<bd647c7c> komp060_ways_back.py <sources>` | red in five, green in `lost`, the refusal that has to stay |
| 2026-12-26 22:03 +03:00 | `komp-feedback-report.cs` against FeedbackReport.cs, `komp159_feedback.ps1` | 65 checks, 0 failures · the letter in both languages |
| 2026-12-26 22:03 to 22:11 +03:00 | `komp060_window.py <folder>`, H1 also at 300 percent | H1, H2, H3, H4, G1, G2 pass in Russian and English |
| 2026-12-26 22:28 +03:00 | `komp060_window.py <folder> H5`, then `F5`, while the installed game of another seat was running | pass in Russian and English, four of four |
| 2026-12-26 22:06 to 22:07 +03:00 | `Komp.StartHeld` of this EXE asked every 3 s, read only, while the real loader held the real game | held from 22:06:33 to 22:06:57, not held from 22:07:00, when the loader had let the game go. 15 to 41 ms a question |

## Checks

- Hygiene: the build, the digests, `git diff --check`.
- Functional run: the buttons «Играть», «Обновить сборку», «Проверить», «Удалить сборку» with a start that hangs · read: the question, both processes untouched before the answer and gone after it, the work that goes on by itself. The question looked at in Russian at 100 percent and in English at 300 percent.

| Finding | Status | Seen |
|---|---|---|
| I1 a start that hangs | pass | asked, «Подождать» leaves both processes, «Завершить» ends both and the press goes on. A game that has come through meanwhile is left alone |
| I2 the way back | pass | a file gone or changed no longer stops it, «Проверить» repairs it afterwards. The last original of the game is not given up |
| I3 an odd INI | pass | 26 combinations, 8 refused with the name of the file, 18 as wanted byte for byte |
| M1 «Восстановить» | pass | a start that hangs is asked about, the box of a failed one is answered without a question, the way back goes on by itself both times. The first tries were red by the stand, it cut the installation after the launcher had looked at it |
| M2 a game of another folder | pass | «Играть» starts the game of this folder, the other start stays. H5 and F5 worked beside the real running game |
| M4, M5, M7, M8, M9 | pass | stands above |

## Found

1. The NullReferenceException above. Repaired, rows `just_made` and `just_made_and_ended`.
2. The window stands cannot run side by side: the launcher allows one copy in a session of Windows. Two runs of 22:04 and 22:05 failed for that reason and were repeated.

## Traces

`.work/coord14/runs1` to `runs6`, `pics`, `pics300`, the red control in `.work/coord14/base`. To be deleted after the release.

## Verdict

pass for the repairs named above. Not part of it and open: the second review, the control on the real game with the published 0.5.6, the new window of the start.
