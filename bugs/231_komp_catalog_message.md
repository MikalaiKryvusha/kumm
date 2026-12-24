# Bug 231 · Missing catalog error names the wrong file

**Status:** PARTIAL · follow-up required
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp050_binary.ps1)
**Severity:** S3
**Fix accepted when (observable):** The message names catalog.json and makes no promise that a temporary folder survived.

## Description

Missing catalog error names the wrong file. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Install an incomplete archive without catalog.json.
2. Read the error in English and Russian.

## Expected result

The message names catalog.json and makes no promise that a temporary folder survived.

## Actual result

The original text named install.ps1 although the installer requires catalog.json.

## Forensics and root cause

The bilingual resource now names the catalog.

## Fix plan and verification

Hygiene: Source review and local fixture checks.

Functional run: I inspected both compiled strings separately. Exercise both missing-catalog dialog paths before closing.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
