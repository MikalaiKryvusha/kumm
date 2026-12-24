# Bug 213 · Invalid numeric receipt fields stop discovery

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.4.2 → 0.5.0 (e14bdcc)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_review.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** The damaged copy is marked invalid while the other can be selected.

## Description

Invalid numeric receipt fields stop discovery. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Open a copy with an oversized, fractional or nonnumeric file length in its receipt.
2. Discover a second intact copy.

## Expected result

The damaged copy is marked invalid while the other can be selected.

## Actual result

The oversized value caused OverflowException. An object caused InvalidCastException. A fraction was rounded.

## Forensics and root cause

Unrestricted numeric conversion escaped the reader. The reader now accepts nonnegative integers and reports other values as invalid data.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: All three invalid cases were isolated. Games.Describe identified the intact second copy.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
