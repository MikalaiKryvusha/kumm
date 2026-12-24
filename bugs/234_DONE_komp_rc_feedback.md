# Bug 234 · A release candidate can appear uninstalled in feedback

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Results](../testcases/reports/2026-12-21_launcher245_recovery.md) · [Test](../testcases/tools/komp159_feedback.ps1)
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

The embedded draft labelled a real fixture receipt at 0.5.0-RC1 as not installed.

## Root cause and correction

Use a bounded RC-aware display pattern. Keep unknown receipt versions distinct from a missing receipt.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)

## ✅ STATUS: DONE (21 December 2026 15:01 Minsk)

Hygiene: Source review and fixture comparison.

Functional run: 14 embedded RU and EN checks and 59 collector checks passed. No mail was sent.
