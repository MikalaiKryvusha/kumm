# Idea 33 · Verify the transition from installed launchers to the current version

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 2026-12-21 · [AI] second launcher review
> **Parent:** [Launcher compatibility plan](../../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
> **Status:** Direct transition remains required. Tagged readers and surrogate activation passed. Historical binary rehearsal pending.
> **Outbound:** Local verification only. Publication deferred.

## Goal and acceptance

An existing player must be able to upgrade the launcher without reinstalling the pack. Extracted parsers prove discovery only.

Record exact binaries, tags, requests, receipt and settings for direct upgrade, decline, restart, interrupted replacement and retry. With an equal or newer local version, there must be no self-update offer. A legacy reader must not fetch a cumulative patch. The new launcher must preserve Play and never silently downgrade.

## Implementation sketch

Keep archive reconstruction and the broader historical order matrix separate and low priority. Use a single current installer after restart. Add an isolated release rehearsal for the actual historical and candidate executables. Use approved artifacts in a disposable Windows environment. For our published launchers the [owner authorization](../../HOUSE_RULES.md) in rule 11 applies to the private desktop with disposable files.

## Fit and boundaries

[Launcher backlog](../../plans/launcher050_backlog.md) · [Related defect](../../bugs/222_DONE_replace.md). Preserve independent pack and launcher versions, the offline game and the publication hold. No product scope change follows from this proposal.

[Operational plan and results](../../testcases/reports/2026-12-21_launcher159.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:12 +03:00)

- What was done: every published launcher becomes the newest one by its own button.
- Where: public since launcher 0.5.0.
- How verified: the real files from GitHub: 0.4.0 and 0.4.1 to 0.5.2, run 23 of [0.5.2](../../testcases/reports/2026-12-23_launcher052.md), 0.5.0 to 0.5.5 to 0.5.6, [release run](../../testcases/reports/2026-12-24_launcher056_release.md).
