# Bug 219 · Stable launcher layout reallocates button fonts

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** The column raises no FontChanged event on an unchanged layout.

## Description

Stable launcher layout reallocates button fonts. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Open the skinned window.
2. Repeat its layout twenty times without changing scale or button roles.

## Expected result

The column raises no FontChanged event on an unchanged layout.

## Actual result

The control reported 120 changes for 20 identical layouts.

## Forensics and root cause

The general column reset preceded the skin override. Assign the final role size once and reuse the pixel font.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: FontChanged count fell from 120 to zero. The separate six-scale suite passed. No process-wide allocation claim.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
