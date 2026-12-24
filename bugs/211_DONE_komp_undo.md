# Bug 211 · Rollback needs extra space to copy the displaced file

**Status:** DONE · local verification
**Build:** Krinik Oblivion Launcher 0.4.2 → 0.5.0 (e14bdcc)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_review.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** The same-volume backup restores the original without another file-sized allocation. A second recovery is safe.

## Description

Rollback needs extra space to copy the displaced file. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Remove a large file on a constrained disposable volume.
2. Interrupt before the receipt commits and start recovery twice.

## Expected result

The same-volume backup restores the original without another file-sized allocation. A second recovery is safe.

## Actual result

Recovery attempted to create 0.undo before restoring a valid 0.previous. Occupying the destination forced a failure.

## Forensics and root cause

Undo copied a verified backup. The corrected path moves or replaces it after validating both states.

## Earlier verification

Hygiene: Source review and local fixture checks.

Functional run: Replacement, removal and partially completed recovery passed. Test a real capacity limit with a disposable volume before closing.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)

## ✅ STATUS: DONE (21 December 2026 15:20 Minsk)

Hygiene: Source inspection and isolated fixture checks.

Functional run: An actual 24 MiB displaced file was restored with 6 MiB free. Fresh recovery and retry preserved the expected contents. [Results and limits](../testcases/reports/2026-12-21_launcher160_pressure.md).
