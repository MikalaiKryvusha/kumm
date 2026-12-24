# Bug 243 · Release can require a missing Quickbar plugin

**Status:** DONE · verified locally
**Build:** Launcher 0.5.0, epic 159
**Environment:** Windows, isolated fixture data, 21 December 2026
**Evidence:** [Primary results](../testcases/reports/2026-12-21_launcher159.md) · [Test entry](../testcases/tools/komp042_delivery.py)
**Severity:** S2
**Fix accepted when (observable):** Refuse invalid inputs before publication and before installing any payload.

## Description

The operation was validated without checking that the profile ships its plugin.

## Steps to reproduce

1. Stage a release with a valid Quickbar edit but no plugin in Full.
2. Repeat with non-array configEdits and a valid control.

## Expected result

Refuse invalid inputs before publication and before installing any payload.

## Actual result

Static review traced a late rejection in StageSettings.

## Root cause and correction

Check dependencies in the publisher and the catalog loader.

## ✅ STATUS: DONE (21 December 2026 14:42 Minsk)

Hygiene: Source review and fixture validation.

Functional run: Invalid recipes and malformed edits failed during staging. The launcher refused the missing plugin in the local catalog test.

## Decisions made without the owner

[AI] I kept all tests local and preserved the release hold.

## Links

[Operational plans](../../OblivionRemastered/plans/159_DONE_EPIC_launcher_quality.md) · [Launcher backlog](../plans/launcher050_backlog.md)
