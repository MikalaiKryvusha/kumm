# Bug 210 · Pack completion can launch an unrelated executable

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.4.2 → 0.5.0 (e14bdcc)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_review.md) · [Test entry](../testcases/tools/komp042_ui.py)
**Severity:** S2
**Fix accepted when (observable):** The current launcher stays open with Play available. No secondary launcher starts.

## Description

Pack completion can launch an unrelated executable. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Open a pack folder containing an old launcher beside a valid catalog.
2. Complete an installation and then an upgrade.

## Expected result

The current launcher stays open with Play available. No secondary launcher starts.

## Actual result

The dry trace recorded a start from Krinik_Stand with --old-bundle and a disposed form.

## Forensics and root cause

The completion handler trusted a namesake in the bundle. Only explicit self-update may hand off the process.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: Both dry callbacks kept the window and inert file. The incomplete release case now lives in ticket 223.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
