# Idea 33 · Exercise both historical update orders with actual clients

> **Created:** 2026-12-21 · [AI] second launcher review
> **Parent:** [Launcher compatibility plan](../../../OblivionRemastered/plans/154_EPIC_launcher_compatibility.md)
> **Status:** Verification backlog under plan 154. No public delivery.
> **Outbound:** Local implementation and verification planning only.

## Goal and acceptance

Source-extracted parsers cannot prove that the two installed executables follow the expected update order.

Record exact binaries, tags, requests, receipt and settings for launcher-first, pack-first, decline, restart, interrupted replacement and retry. A legacy reader must not fetch a cumulative patch. The new launcher must preserve Play and never silently downgrade.

## Implementation sketch

Add an isolated release rehearsal for the actual historical and candidate executables. Use approved artifacts in a disposable Windows environment. Keep the flagged historical EXE off the owner machine.

## Fit and boundaries

[Launcher backlog](../../plans/launcher050_backlog.md) · [Related defect](../../bugs/222_replace.md). Preserve independent pack and launcher versions, the offline game and the publication hold. No product scope change follows from this proposal.
