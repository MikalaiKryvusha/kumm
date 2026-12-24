# Bug 212 · Publisher omits a required catalog payload

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.4.2 → 0.5.0 (e14bdcc)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_review.md) · [Test entry](../testcases/tools/komp042_delivery.py)
**Severity:** S2
**Fix accepted when (observable):** Both invalid exports fail before writing assets or notes. Both corrected exports install.

## Description

Publisher omits a required catalog payload. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Prepare a full export with one referenced payload absent from its transport inventory.
2. Stage a base and a patch, then correct the export and repeat.

## Expected result

Both invalid exports fail before writing assets or notes. Both corrected exports install.

## Actual result

Stage accepted the incomplete manifest. An affected profile would fail during selection.

## Forensics and root cause

The publisher checked only rows it received. It now resolves every catalog reference against the complete target.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: Both missing-row cases failed as expected, then all eight clean and skipped-patch profiles passed.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
