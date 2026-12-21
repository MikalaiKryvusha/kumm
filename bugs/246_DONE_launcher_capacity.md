# Bug 246 · Launcher requests an executable that cannot fit

**Status:** DONE · local verification
**Build:** 0.5.0 · 9959fdd to 60fad99
**Environment:** Windows, private loopback feed and a new disposable VHDX
**Evidence:** [Capacity report](../testcases/reports/2026-12-21_launcher160_pressure.md)
**Severity:** S2
**Fix accepted when (observable):** A known shortage produces zero file requests and a late shortage permits an intact retry.

## Description

The self-updater wrote a partial replacement before reporting that the volume could not hold it.

## Steps to reproduce

1. Open the disposable updater on a volume with 6 MiB available.
2. Offer the 0.5.0 launcher and request an update.
3. Repeat with sufficient initial space and reduce it only after the request arrives.
4. Restore capacity and retry from the original path.

## Expected result

Detect insufficient space before transfer when possible. On a late failure keep the original and remove incomplete bytes.

## Actual result

The original client requested /file despite insufficient space. The corrected client made zero requests for that case.

## Root cause and correction

SelfUpdate did not use the pack updater's capacity probe. It now checks free space after clearing a stale partial and before download. A failed download also discards the unusable partial.

## ✅ STATUS: DONE (21 December 2026 15:20 Minsk)

Hygiene: Source and transfer path comparison.

Functional run: [Volume stand](../testcases/tools/komp160_volume.ps1) and [launcher worker](../testcases/tools/komp160_pressure.py). Early refusal, late failure, preserved bytes and successful retry passed.

## Decisions made without the owner

[AI] I bounded the fixture at 192 MiB and isolated the diagnostic output from the volume under pressure.

## Links

[Work order](../plans/launcher050_backlog.md)
