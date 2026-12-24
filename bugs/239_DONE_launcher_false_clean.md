# Bug 239 · Verify reports success for an unusable installation

**Status:** DONE · verified locally
**Build:** Launcher 0.5.0, epic 159
**Environment:** Windows, isolated fixture data, 21 December 2026
**Evidence:** [Primary results](../testcases/reports/2026-12-21_launcher159.md) · [Test entry](../testcases/tools/komp050_review.py)
**Severity:** S2
**Fix accepted when (observable):** Each fault prevents a clean result. A valid repeat leaves settings and receipt alone.

## Description

Integrity checks skipped the launch entry, game identity, required stock files and receipt byte counts.

## Steps to reproduce

1. Verify a disposable copy with a wrong launch entry.
2. Repeat for a changed Shipping file, missing required file and wrong byte count.

## Expected result

Each fault prevents a clean result. A valid repeat leaves settings and receipt alone.

## Actual result

The first three negative controls returned false clean status. The reviewer also identified a missing count check.

## Root cause and correction

Share game prerequisites with Inspect, compare launch and size metadata, and keep clean verification read-only.

## ✅ STATUS: DONE (21 December 2026 14:42 Minsk)

Hygiene: Source review and fixture validation.

Functional run: All four negative controls passed. Normal verify, repair and unchanged retry passed.

## Decisions made without the owner

[AI] I kept all tests local and preserved the release hold.

## Links

[Operational plans](../../OblivionRemastered/plans/159_DONE_EPIC_launcher_quality.md) · [Launcher backlog](../plans/launcher050_backlog.md)
