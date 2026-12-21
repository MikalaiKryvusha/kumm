# Bug 217 · Test dialog reached the owner desktop

[OWNER] 21 December 2026 13:26 Minsk · «Там ошибка открылась». [AI] I identified Review050.exe PID 16880 as the .NET dialog owner and closed its window. UI Automation reported a disposed MetalWindow.

## Reproduction and correction

I used the snapshot harness for an interactive case. Snapshot mode posts Close after saving the image. With KOMP_REPRO_CLOSE=1 the private desktop trace repro_window050.log confirms MetalWindow.OnLoad closed the form before confirmation. I could not reproduce the exact original exception. No player launch was involved.

[Review harness](../testcases/tools/komp050_review.py) now assigns a private desktop before WinForms runs, fails if unavailable, captures thread exceptions and removes snapshot auto-close for the Apply test. A full rerun and separate window run each recorded one prompt and an installed receipt. No visible dialog was required. [Results](../testcases/reports/2026-12-21_launcher050_review.md).
