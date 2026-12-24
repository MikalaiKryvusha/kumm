# Bug 232 · Unsupported schema values are coerced to integers

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** Reject invalid types before choosing a payload. Accept supported integer formats.

## Description

Unsupported schema values are coerced to integers. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Load a manifest whose format is true, a fraction or a numeric string.
2. Retry with the correct integer and a valid inventory.

## Expected result

Reject invalid types before choosing a payload. Accept supported integer formats.

## Actual result

The first control accepted true as format 1.

## Forensics and root cause

Use the strict integer reader and reject malformed part lists.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: All three schema refusal checks and valid cumulative installations passed.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
