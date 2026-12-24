# Bug 226 · Installed status hides missing required configuration history

**Status:** DONE · verified locally
**Build:** Krinik Oblivion Launcher 0.5.0 (48fff93)
**Environment:** Windows, isolated KUMM review, 21 December 2026
**Evidence:** [Local verification](../testcases/reports/2026-12-21_launcher050_round2.md) · [Test entry](../testcases/tools/komp110_settings.py)
**Severity:** S2
**Fix accepted when (observable):** Distinguish unknown history from confirmed completion. Preserve explicit choices, apply a missing default once and verify a no-op retry.

## Description

Installed status hides missing required configuration history. The scope is the local candidate and its delivery tools.

## Steps to reproduce

1. Open a legacy Full 0.4.1 installation whose receipt lacks the Quickbar edit history.
2. Inspect with the same catalog in RU and EN. Repeat after changing the setting manually.

## Expected result

Distinguish unknown history from confirmed completion. Preserve explicit choices, apply a missing default once and verify a no-op retry.

## Actual result

Both languages produced status=installed required=1 recorded=0. A later upgrade retained the explicit choice.

## Forensics and root cause

Inspect validates immutable files without auditing required edit history. Separate the audit from the mutable setting value and reuse the transactional edit path.

## Fix plan and verification

Hygiene: Source and requirement comparison.

Functional run: I reproduced the gap on 48fff93. An absent history entry alone cannot establish what the player chose.

## Decisions made without the owner

[AI] I scoped this ticket to the observed behavior and its regression checks. Publication stays deferred.

## Links

[Launcher backlog](../plans/launcher050_backlog.md) · [Plan 154](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)

## ✅ STATUS: DONE (21 December 2026 14:42 Minsk)

Hygiene: Receipt comparison and the independent review of the launcher.

Functional run: [Plan 161 verification](../testcases/reports/2026-12-21_launcher159.md). In both languages the same 0.4.1 release returned incomplete. Verify reconciled the missing history, preserved a manual value and recovered a missing default without payload transfer. The next verification left the receipt timestamp unchanged. The settings suite passed 43 checks.
