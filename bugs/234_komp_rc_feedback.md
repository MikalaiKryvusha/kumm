# Bug 234 · A release candidate can appear uninstalled in feedback

**Status:** OPEN · static review finding, reproduction pending
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_binary.ps1)
**Severity:** S2
**Fix accepted when (observable):** Both valid versions appear as installed. A genuinely absent installation stays distinct.

## Description

A release candidate can appear uninstalled in feedback. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Open feedback on an isolated installation with a valid release candidate receipt.
2. Inspect the unsent draft and compare it with a stable receipt.

## Expected result

Both valid versions appear as installed. A genuinely absent installation stays distinct.

## Actual result

Static review found a stable-only expression in FeedbackReport.cs that omits an RC suffix. I have not reproduced the draft.

## Forensics and root cause

Align the bounded receipt version parser with supported launcher versions. Keep filtering private data.

## Fix plan and verification

Hygiene: Source and requirement comparison.

Functional run: NONE for this failure path. Extend the embedded reporter probe to collect a real disposable RC receipt. The current test supplies a stable number.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_EPIC_launcher_compatibility.md)
