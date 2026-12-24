# Bug 240 · Stale parent argument suppresses startup recovery

**Status:** DONE · verified locally
**Build:** Launcher 0.5.0, epic 159
**Environment:** Windows, isolated fixture data, 21 December 2026
**Evidence:** [Primary results](../testcases/reports/2026-12-21_launcher159.md) · [Test entry](../testcases/tools/komp159_instance.py)
**Severity:** S2
**Fix accepted when (observable):** Honor a real waiting parent only. Restore the original launch path for an abandoned startup.

## Description

The startup guard interpreted any numeric handoff argument as a waiting launcher.

## Steps to reproduce

1. Start with the unfinished-start count at two and an available backup.
2. Launch with a stale --after-update PID.

## Expected result

Honor a real waiting parent only. Restore the original launch path for an abandoned startup.

## Actual result

The original stand failed with stale parent bypassed startup rollback.

## Root cause and correction

Require a live readiness event and preserve the one-use successor signal.

## ✅ STATUS: DONE (21 December 2026 14:42 Minsk)

Hygiene: Source review and fixture validation.

Functional run: A stale invocation recovered with a new window. The valid parent and premature exit checks passed separately.

## Decisions made without the owner

[AI] I kept all tests local and preserved the release hold.

## Links

[Operational plans](../../OblivionRemastered/plans/159_DONE_EPIC_launcher_quality.md) · [Launcher backlog](../plans/launcher050_backlog.md)
