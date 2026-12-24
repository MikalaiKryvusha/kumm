# Bug 242 · Unknown requirements can fall through to ZIP

**Status:** DONE · local negative and corrected retry
**Build:** Launcher 0.5.0, epic 159
**Environment:** Windows, isolated fixture data, 21 December 2026
**Evidence:** [Primary results](../testcases/reports/2026-12-21_launcher159.md) · [Test entry](../testcases/tools/komp042_model.py)
**Severity:** S2
**Fix accepted when (observable):** Refuse before transfer, preserve local play and support legitimate archive-only releases.

## Description

A release containing a manifest and an archive allowed a fallback even after an unsupported declaration.

## Steps to reproduce

1. Check an unmarked release carrying a manifest, an unknown action and a ZIP.
2. Repeat with archived parts already present.

## Expected result

Refuse before transfer, preserve local play and support legitimate archive-only releases.

## Actual result

Static review identified an unconditional fallback. The offer test now refuses a mixed inventory.

## Root cause and correction

Make an advertised inventory authoritative and remove the fallback.

## ✅ STATUS: DONE (21 December 2026 14:46 Minsk)

Hygiene: Source review and fixture validation.

Functional run: The decision test and normal ZIP-only installation passed. [Direct install](../testcases/tools/komp042_delivery.py) requested only /0.6.0/manifest.json with empty and partial ZIP caches. The partial file was unchanged. The message identified an unsupported operation. The corrected target installed on retry.

## Decisions made without the owner

[AI] I kept all tests local and preserved the release hold.

## Links

[Operational plans](../../OblivionRemastered/plans/159_DONE_EPIC_launcher_quality.md) · [Launcher backlog](../plans/launcher050_backlog.md)
