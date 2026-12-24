# Bug 222 · Replacement interruption can leave the shortcut without an executable

**Status:** DONE · local verification
**Build:** Krinik Oblivion Launcher 0.5.0 (e14bdcc → 48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp040_selfupdate.py)
**Severity:** S2
**Fix accepted when (observable):** The original path reaches a runnable launcher without manual renaming.

## Description

Replacement interruption can leave the shortcut without an executable. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Start self-update on an isolated launcher copy.
2. Interrupt between renames or make the new process exit before readiness. Reopen through the original path.

## Expected result

The original path reaches a runnable launcher without manual renaming.

## Actual result

Source review found two distinct moves. A first correction also reproduced IOException when the running backup was the source for File.Replace.

## Forensics and root cause

Promote with a single File.Replace and roll back using MoveFileEx after the failed child exits.

## Earlier verification

Hygiene: Source review and local fixture checks.

Functional run: Early exit restored the original bytes. Forced interruption at every boundary and startup fallback remain open.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)

## ✅ STATUS: DONE (21 December 2026 15:20 Minsk)

Hygiene: Source inspection and isolated fixture checks.

Functional run: The five instrumented stop points retained a launchable path and an unchanged receipt. Normal startup, early exit and retry also passed. The result does not cover an arbitrary unlaunchable download or a power cut during filesystem internals. [Results and limits](../testcases/reports/2026-12-21_launcher160_pressure.md).
