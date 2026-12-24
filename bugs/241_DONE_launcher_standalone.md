# Bug 241 · Incomplete standalone release passes discovery

**Status:** DONE · verified locally
**Build:** Launcher 0.5.0, epic 159
**Environment:** Windows, isolated fixture data, 21 December 2026
**Evidence:** [Primary results](../testcases/reports/2026-12-21_launcher159.md) · [Test entry](../testcases/tools/komp042_model.py)
**Severity:** S2
**Fix accepted when (observable):** No actionable offer appears until all declared units resolve.

## Description

A valid manifest asset was enough to offer a modern standalone pack.

## Steps to reproduce

1. Check a compatible full release without the catalog transport.
2. Repeat with one missing payload, then restore both.

## Expected result

No actionable offer appears until all declared units resolve.

## Actual result

The model returned a pack action when the catalog transport was absent.

## Root cause and correction

Use the same unit resolution for standalone and cumulative releases.

## ✅ STATUS: DONE (21 December 2026 14:42 Minsk)

Hygiene: Source review and fixture validation.

Functional run: Catalog and payload omissions were refused. The corrected inventory passed.

## Decisions made without the owner

[AI] I kept all tests local and preserved the release hold.

## Links

[Operational plans](../../OblivionRemastered/plans/159_DONE_EPIC_launcher_quality.md) · [Launcher backlog](../plans/launcher050_backlog.md)
