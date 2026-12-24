# Bug 235 · Embedded guide is skipped before installation

**Status:** PARTIAL · follow-up required
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_binary.ps1)
**Severity:** S2
**Fix accepted when (observable):** Use the embedded PDF for its matching version only. Never label an older guide as current.

## Description

Embedded guide is skipped before installation. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Open the launcher offline on a clean profile with no PDF cache.
2. Open the guide before installing the matching pack and repeat for a different version.

## Expected result

Use the embedded PDF for its matching version only. Never label an older guide as current.

## Actual result

LocalGuide previously required the installed state even for the matching guide.

## Forensics and root cause

The local check now uses the requested pack version independently of installation status.

## Fix plan and verification

Hygiene: Source review and local fixture checks.

Functional run: The embedded bytes match the guide. The clean offline guide click and mismatched version path still need a functional run.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
