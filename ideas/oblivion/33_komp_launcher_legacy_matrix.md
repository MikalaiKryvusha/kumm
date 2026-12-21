# Idea 33 · Verify the transition from installed launchers to the current version

> **Created:** 2026-12-21 · [AI] second launcher review
> **Parent:** [Launcher compatibility plan](../../../OblivionRemastered/plans/154_EPIC_launcher_compatibility.md)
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
