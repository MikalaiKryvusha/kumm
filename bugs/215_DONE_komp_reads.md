# Bug 215 · Repeated hashing scales with total installation size

> ✅ **DONE, launcher 0.6.0.** The section at the end says how it was verified, the status lines below are history.

> 🔴 **Open, state of 24 December 2026, 22:20.** Repaired in the branch of the next launcher, finding 11 of [its backlog](../plans/launcher057_backlog.md). Closed when that launcher is public.

**Status:** PARTIAL · follow-up required
**Build:** Krinik Oblivion Launcher 0.4.2 → 0.5.0 (e14bdcc)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_review.md) · [Test entry](../testcases/tools/komp050_reads.py)
**Severity:** S2
**Fix accepted when (observable):** Eliminate redundant reads and preserve locked conflict detection and final verification. Report the cost separately from network traffic.

## Description

Repeated hashing scales with total installation size. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Upgrade a disposable Full RU or Fixed RU copy from 0.4.0 to 0.4.1.
2. Compare the managed paths and bytes hashed during each run.

## Expected result

Eliminate redundant reads and preserve locked conflict detection and final verification. Report the cost separately from network traffic.

## Actual result

The original fixture hashed 35,700,132,000 B for Full and 28,676,371,595 B for Fixed. Both include the independent verification pass.

## Forensics and root cause

Planning and execution repeated inspection. The automatic path now plans once under lock and reuses the full inspection.

## Fix plan and verification

Hygiene: Source review and local fixture checks.

Functional run: Final Full 21,428,933,493 B and Fixed 17,205,822,957 B. Commands in the second report. Remaining cost scales with installed size. Measure startup and same-profile latency separately.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)

## ✅ STATUS: DONE (2026-12-27 13:38 +03:00)

- What was done: The installer reads only what a decision needs, planning and execution share one inspection under the lock.
- Where: launcher 0.6.0.
- How verified: Counted by GetProcessIoCounters on the real Full in Russian: an update reads 17.0 GiB in place of 48.0, a removal 23.4 in place of 128.3, every file equal the catalogue behind it, [report](../testcases/reports/2026-12-25_launcher060_integration.md).
