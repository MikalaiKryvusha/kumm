# Bug 223 · Incomplete launcher evidence can authorize a pack update

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp042_model.py)
**Severity:** S2
**Fix accepted when (observable):** No pack upgrade is authorized by incomplete evidence. A valid newer launcher alone becomes actionable. Play remains available.

## Description

Incomplete launcher evidence can authorize a pack update. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Check a compatible newer pack when the launcher row or binary metadata is missing.
2. Restore the correct tagged launcher asset and retry.

## Expected result

No pack upgrade is authorized by incomplete evidence. A valid newer launcher alone becomes actionable. Play remains available.

## Actual result

The original model selected Pack with no launcher evidence and Launcher without a usable file.

## Forensics and root cause

Require positive launcher version evidence, completed asset state, unique name, matching repository path, size and digest for a new launcher.

## ✅ STATUS: DONE (21 December 2026 13:59 Minsk)

Hygiene: Source review and local fixture checks.

Functional run: Missing tag, missing state, duplicate names, wrong URL and bad metadata refused. Both supported names and corrected retries passed.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
