# Bug 217 · Interactive test error reached the owner desktop

> ✅ **DONE, the stands of the launcher, never in a release.** The section at the end says how it was verified, the status lines below are history.

**Status:** PARTIAL · follow-up required
**Build:** Krinik Oblivion Launcher 0.4.2 → 0.5.0 (e14bdcc)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_review.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** The test must keep the window through confirmation. No test dialog reaches the interactive desktop.

## Description

Interactive test error reached the owner desktop. The affected program is the test host.

## Steps to reproduce

1. Run the disposable settings test with automatic snapshot closure on a private desktop.
2. Repeat with snapshot closure disabled.

## Expected result

The test must keep the window through confirmation. No test dialog reaches the interactive desktop.

## Actual result

[OWNER] 21 December 2026 13:26 Minsk · «Там ошибка открылась». I read the disposed MetalWindow message from Review050.exe PID 16880 and closed it.

## Forensics and root cause

Snapshot OnLoad posted Close before the live callback. Assign a private desktop before WinForms creates handles and separate snapshot and interaction.

## Fix plan and verification

Hygiene: Source review and local fixture checks.

Functional run: The private control confirmed early closure and zero prompts. Two normal runs produced one prompt and installed status. The original exception site remains unconfirmed.

## Decisions made without the owner

[AI] I restricted the interactive stand to a private desktop. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: every stand that opens the window of the launcher starts it on a private desktop.
- Where: the stands of the launcher, never in a release.
- How verified: the runs of launchers 0.5.1 to 0.5.6 walked the buttons that way and nothing came to his screen, for example [0.5.5](../testcases/reports/2026-12-23_launcher055_pieces.md).
