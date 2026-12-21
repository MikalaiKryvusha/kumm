# Bug 237 · Partial build resources can silently disable the launcher skin

**Status:** OPEN · static review finding, reproduction pending
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp042_ui.py)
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

Static review found that build.py embeds whatever files exist while the runtime may disable Skin.On. I have not removed production resources.

## Forensics and root cause

Check the build input list against the actual required artwork. Exercise a copied incomplete resource tree and then repair it.

## Fix plan and verification

Hygiene: Source and requirement comparison.

Functional run: NONE for this failure path. The normal UI stand verifies a complete local resource set. An incomplete build test remains outstanding.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_EPIC_launcher_compatibility.md)
