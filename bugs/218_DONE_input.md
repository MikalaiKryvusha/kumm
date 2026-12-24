# Bug 218 · Keyboard cannot reach setup options

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** All visible choices can be reached without the mouse. Escape cancels the pending change first.

## Description

Keyboard cannot reach setup options. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Open setup on a disposable installation.
2. Use Tab to reach Browse, language, voice and edition. Change them with arrows, Enter or Space and cancel a pending selection with Escape.

## Expected result

All visible choices can be reached without the mouse. Escape cancels the pending change first.

## Actual result

The input stand failed setup keyboard focus. Nonselectable controls had only mouse activation.

## Forensics and root cause

Use selectable interactive controls, ordered tabs and a pending popup value. Read-only text and popup items stay outside the tab chain.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: WinForms message preprocessing passed Tab, Escape, independent language and voice selection and profile change. Native physical input was not simulated.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
