# Bug 236 · A cumulative offer can precede inventory validation

**Status:** PARTIAL · follow-up required
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp042_model.py)
**Severity:** S2
**Fix accepted when (observable):** No invalid pack offer appears. Reuse verified inventory bytes only after rechecking the base.

## Description

A cumulative offer can precede inventory validation. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Keep the target inventory intact but change the published digest of one required base asset.
2. Open the launcher and retry after correcting the digest.

## Expected result

No invalid pack offer appears. Reuse verified inventory bytes only after rechecking the base.

## Actual result

The first model explicitly expected Pack before Resolve rejected the mismatched unit.

## Forensics and root cause

Validate cumulative metadata off the UI thread, block unresolved offers, and revalidate against a refreshed feed.

## Fix plan and verification

Hygiene: Source review and local fixture checks.

Functional run: The model now refuses the invalid inventory and counts metadata requests. Complete the same matrix on the visible button in the real window.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_EPIC_launcher_compatibility.md)
