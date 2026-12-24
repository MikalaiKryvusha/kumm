# Bug 214 · Missing pack file prevents repair from cache

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.4.2 → 0.5.0 (e14bdcc)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_review.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** An absent pack-only file is restored. An edited file remains untouched.

## Description

Missing pack file prevents repair from cache. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Open settings for a pack missing one managed file without a stock original.
2. Apply the same profile or upgrade. Repeat with a manually edited file.

## Expected result

An absent pack-only file is restored. An edited file remains untouched.

## Actual result

Settings skipped the unchanged selection. The upgrade treated a missing file as an edit.

## Forensics and root cause

Check absence off the UI thread, pin the recipe and stage only missing pack-owned files. Preserve conflicts on modified bytes.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: The real Apply control prompted once and ended installed. Direct same-release and upgrade checks passed for missing and modified files.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
