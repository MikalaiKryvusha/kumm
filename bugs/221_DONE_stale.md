# Bug 221 · A stale setup can replace a newer installed release

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** PARTIAL · follow-up required
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** The newer installation and profile stay unchanged. A new valid request still works.

## Description

A stale setup can replace a newer installed release. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Prepare 0.5.1 in a first window.
2. Install 0.5.3 in a second window. Submit the first request.

## Expected result

The newer installation and profile stay unchanged. A new valid request still works.

## Actual result

The original disposable request replaced 0.5.3 with 0.5.1.

## Forensics and root cause

The old flow classified every different version as outdated. Refresh selection, compare versions and receipt identity before applying the locked plan.

## Fix plan and verification

Hygiene: Source review and local fixture checks.

Functional run: The prepared-request case passed with equal receipt hashes after refusal. Repeat simultaneous two-process clicks and interrupted folder selection.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: one launcher for one session, his word of 21 December 14:07 in [the backlog](../plans/launcher050_backlog.md), so a second window with an older offer cannot exist. The offer is read again at the click.
- Where: public since launcher 0.5.0.
- How verified: `komp159_instance.py`, two starts at once and a minimized window, [release run](../testcases/reports/2026-12-21_launcher050_release.md), again with [0.5.6](../testcases/reports/2026-12-24_launcher056_settings.md).
