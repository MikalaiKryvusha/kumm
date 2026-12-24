# Bug 237 · Partial build resources can silently disable the launcher skin

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Results](../testcases/reports/2026-12-21_launcher245_recovery.md) · [Test](../testcases/tools/komp159_assets.py)
**Severity:** S2
**Fix accepted when (observable):** Reject an incomplete required resource set before producing an executable. A complete build must open the intended skin.

## Description

Partial build resources can silently disable the launcher skin. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Build in a disposable checkout missing a secondary skin asset but retaining the reporter images.
2. Start locally and inspect the active skin.

## Expected result

Reject an incomplete required resource set before producing an executable. A complete build must open the intended skin.

## Actual result

The old disposable build returned success and Skin.On=False without plate-secondary.png.

## Root cause and correction

Read make_res.py JOBS, check presence and size, then decode with System.Drawing before building.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)

## ✅ STATUS: DONE (21 December 2026 15:01 Minsk)

Hygiene: Source review and fixture comparison.

Functional run: Five missing or damaged cases were refused. All ten resources and Skin.On=True were confirmed. A failed rebuild preserved the previous EXE.
