# Bug 227 · A different executable version can satisfy a newer release digest

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp040_selfupdate.py)
**Severity:** S2
**Fix accepted when (observable):** The old executable stays in place. Correct version metadata permits the update.

## Description

A different executable version can satisfy a newer release digest. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Offer the current launcher bytes under a higher tag with the correct digest and size.
2. Repeat for both the versioned filename and generic alias.

## Expected result

The old executable stays in place. Correct version metadata permits the update.

## Actual result

Digest and readiness alone did not identify the release. A mislabeled working EXE could be offered repeatedly.

## Forensics and root cause

Check the product name, launcher description and embedded version after verifying the file digest and before replacing the launcher.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: Both wrong versions were rejected under the offered 9.0.0 tag. Both correct names reached ready.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
