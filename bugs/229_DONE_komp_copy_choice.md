# Bug 229 · Copy picker can confirm an offscreen or unrelated row

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** The selected row remains visible. Only a valid left double-click activates that row.

## Description

Copy picker can confirm an offscreen or unrelated row. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Scroll a ten-copy list to the bottom, cancel and reopen.
2. Change display scale. Double-click empty space and then right-click a row.

## Expected result

The selected row remains visible. Only a valid left double-click activates that row.

## Actual result

The first selection remained outside the viewport. The double-click handler dispatched without checking button or row.

## Forensics and root cause

Reveal the selected item on reset or scale change. Validate the hit row and button.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: Reopen, scale change, blank space, right double click and one valid selection passed on the private window.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
