# Idea 32 · Audit and repair incomplete same-version installations

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 2026-12-21 · [AI] second launcher review
> **Parent:** [Launcher compatibility plan](../../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
> **Status:** Implemented locally. Confirmed backup and repeat verification passed. Mid-commit process interruption remains open.
> **Outbound:** Local verification only. Publication deferred.

## Goal and acceptance

A player needs to know whether a previous installer finished every required operation even when all pack bytes match.

Verify Full RU and EN with a missing key, missing history and a manual override. Check the second run, Fixed transition and return. Zero new payload when the bytes are intact. An interrupted repair must restore settings and receipt together.

## Implementation sketch

Use the active catalog and receipt to identify completed, missing and ambiguous operations. Keep explicit player choices, offer repair for missing state and avoid reapplying one-time edits.

## Fit and boundaries

[Launcher backlog](../../plans/launcher050_backlog.md) · [Related defect](../../bugs/226_DONE_komp_same_version_history.md). Preserve independent pack and launcher versions, the offline game and the publication hold. No product scope change follows from this proposal.

[Operational plan and results](../../testcases/reports/2026-12-21_launcher159.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:12 +03:00)

- What was done: «Проверить» finds a missing file and a missing step of the settings and repairs both without a new installation.
- Where: public since launcher 0.5.0.
- How verified: interrupted repairs, [recovery run](../../testcases/reports/2026-12-21_launcher245_recovery.md), and a power cut after every change in cases S5 and S6 of [0.5.6](../../testcases/reports/2026-12-24_launcher056_settings.md).
