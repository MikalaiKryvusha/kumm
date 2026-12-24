# Bug 220 · Fixed 0.1.0 packaging rejects its own small files

**Status:** PARTIAL · follow-up required
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp042_sources.py)
**Severity:** S2
**Priority:** Low · historical export only. See [work order](../plans/launcher050_backlog.md#work-order).
**Fix accepted when (observable):** Sources relative to the historical payload directory resolve. Unreferenced modern objects are still rejected.

## Description

Fixed 0.1.0 packaging rejects its own small files. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Run make_manifest.py on pack/fixed-0.1.0 with --tag v0.1.0 --version 0.1.0 --check-only.
2. Compare with a modern release containing an unrelated payload.

## Expected result

Sources relative to the historical payload directory resolve. Unreferenced modern objects are still rejected.

## Actual result

The builder rejected payload/plugins-fixed-en.txt as unreferenced.

## Forensics and root cause

The historical exporter prefixes archive-relative paths. Restrict normalization to the archive-based 0.1.0 catalog.

## Fix plan and verification

Hygiene: Source review and local fixture checks.

Functional run: The five checked-in files passed make_manifest.py --check-only. A complete historical archive build has not been exercised.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
