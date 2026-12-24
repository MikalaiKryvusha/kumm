# Bug 228 · Missing prior receipt row can leave obsolete files

**Status:** PARTIAL · follow-up required
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** Reject contradictory inventories before mutation. Never infer ownership of unrelated files.

## Description

Missing prior receipt row can leave obsolete files. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Upgrade a copy whose prior receipt omits a managed file.
2. Repeat with the prior pinned catalog present, then absent, and with an unrelated personal file.

## Expected result

Reject contradictory inventories before mutation. Never infer ownership of unrelated files.

## Actual result

An outdated recipe bypassed source inventory checks. A retired path missing from both lists would be invisible.

## Forensics and root cause

The locked plan compares the receipt to the pinned source catalog when available. Specify safe recovery if the catalog is unavailable.

## Fix plan and verification

Hygiene: Source review and local fixture checks.

Functional run: The cached source discrepancy test preserved the receipt. A retired plugin with the old catalog absent remains open.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
