# Bug 238 · Repeat operation reports another launcher

**Status:** DONE · verified locally
**Build:** Launcher 0.5.0, epic 159
**Environment:** Windows, isolated fixture data, 21 December 2026
**Evidence:** [Primary results](../testcases/reports/2026-12-21_launcher159.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** The three tasks complete without a second-window warning.

## Description

The form and worker both handled parts of one request.

## Steps to reproduce

1. Apply unchanged settings with a missing file.
2. Verify the same folder and repeat the check.

## Expected result

The three tasks complete without a second-window warning.

## Actual result

The worker took the mutex on thread 9. Thread 1 failed to release it, then the next operation reported a conflicting launcher.

## Root cause and correction

Return to the UI thread through the form handle before acquiring the lock.

## ✅ STATUS: DONE (21 December 2026 14:42 Minsk)

Hygiene: Source review and fixture validation.

Functional run: I read three matching lock request and release pairs on thread 1.

## Decisions made without the owner

[AI] I kept all tests local and preserved the release hold.

## Links

[Operational plans](../../OblivionRemastered/plans/159_DONE_EPIC_launcher_quality.md) · [Launcher backlog](../plans/launcher050_backlog.md)
