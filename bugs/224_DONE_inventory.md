# Bug 224 · Staging accepts inconsistent release metadata

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp042_delivery.py)
**Severity:** S2
**Fix accepted when (observable):** Reject each malformed release before output. Valid metadata and all selected payloads remain installable.

## Description

Staging accepts inconsistent release metadata. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Stage a release with a duplicate voice variant, mismatched game fingerprint or wrong ZIP member.
2. Retry with the corrected profile matrix and inventory.

## Expected result

Reject each malformed release before output. Valid metadata and all selected payloads remain installable.

## Actual result

The original checks considered transport identities without resolving all profile keys or ZIP members.

## Forensics and root cause

Validate the eight effective profiles, launch entries, release marker and grouped member sizes and hashes.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: Base and patch rejection cases and corrected retries passed. Real 0.4.1 replay yielded 23 assets and 61,793,943 B.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
