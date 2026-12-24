# Bug 233 · The update button can act on a withdrawn offer

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** PARTIAL · follow-up required
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** Fetch current metadata, keep Play and suppress stale actions. A corrected feed must be usable without restart.

## Description

The update button can act on a withdrawn offer. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Open an installed game with a pack update available.
2. Publish a new launcher on the private feed before the click. Withdraw its file and recheck.

## Expected result

Fetch current metadata, keep Play and suppress stale actions. A corrected feed must be usable without restart.

## Actual result

The original click reused the window's cached feed. The missing file remained selectable until restart.

## Forensics and root cause

Requery on click, compare selected release identity and allow F5. Check cumulative metadata against its base before enabling the action.

## Fix plan and verification

Hygiene: Source review and local fixture checks.

Functional run: Four local requests, zero payload transfers and no receipt mutation in dry mode. Test the actual non-dry click-to-transfer process on a disposable desktop.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the click asks for the list of releases again, a withdrawn or incomplete release keeps «Играть» and offers «Проверить ещё раз».
- Where: public since launcher 0.5.0.
- How verified: by the buttons of the real window with a source that is gone, a draft, an incomplete and a changed one, and the retry installs, cases U5, U6 and W1 to W3 of [0.5.5](../testcases/reports/2026-12-23_launcher055_pieces.md).
