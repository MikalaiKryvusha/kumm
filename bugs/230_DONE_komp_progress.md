# Bug 230 · Progress can divide by zero during a stage switch

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** The percentage stays within zero to one hundred without division errors.

## Description

Progress can divide by zero during a stage switch. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Start a transfer and sample progress while it switches to installation.
2. Alternate nonzero transfer totals with a zero total during UI reads.

## Expected result

The percentage stays within zero to one hundred without division errors.

## Actual result

The source read the shared denominator twice. The second read could observe zero after the first tested positive.

## Forensics and root cause

Capture the denominator once per sample.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: Halfway and reset checks passed with 100,000 concurrent transitions. Original race frequency is unknown.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
