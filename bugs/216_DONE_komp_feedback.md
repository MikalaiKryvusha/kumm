# Bug 216 · Feedback labels the reporter version as the launcher

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.4.2 → 0.5.0 (e14bdcc)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_review.md) · [Test entry](../testcases/tools/komp050_binary.ps1)
**Severity:** S2
**Fix accepted when (observable):** Launcher and reporter identify their own versions. The game and pack keep theirs.

## Description

Feedback labels the reporter version as the launcher. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Compose feedback in Russian and English from the launcher.
2. Compare the draft with standalone feedback without sending either.

## Expected result

Launcher and reporter identify their own versions. The game and pack keep theirs.

## Actual result

The old embedded form displayed Launcher 0.4.0 for a different launcher version.

## Forensics and root cause

The form reused the reporter assembly number. It now reads a separate launcher identity provided by the caller.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: Both local drafts identified launcher 0.5.0 and tool 0.4.0. The test supplies the child environment directly.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
