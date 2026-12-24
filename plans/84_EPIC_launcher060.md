# Epic 84 · Launcher 0.6.0

> 24 December 2026 Minsk · [Research and owner decision](../researches/84_launcher060.md) · [Master plan](../MASTER_PLAN.md) · [Phase 1](85_epic84_manifest.md)

## Goal and acceptance

A pack author changes launch switches, mod settings and delivered files by shipping the pack. With one unchanged 0.6.0 EXE, two catalogues must produce different launches and settings, then a third must remove the flags. Old catalogues still work. Installing a malformed update leaves the last working game intact. A retry applies the intended change once. An uninstall leaves player-owned preferences. No work enters the game thread.

## Order and gates

1. [x] **Carry the pack instructions from catalogue to installation, recovery and Play.** Use the [phase plan](85_epic84_manifest.md). Close with executable evidence and independent review. This precedes real builds so a pack cannot promise missing actions.
2. [ ] **[Integrate and measure](86_epic84_integration.md).** Start with the pack and launcher together. Run both editions, languages and voice choices. Prove bug 304 on a slow stand, new and published readers, power interruption, changed receipt, clean uninstall including the old launcher and a full-size update I/O comparison. Keep the player's ray build in place.
3. [ ] **Release readiness.** Revisit the [remaining backlog](launcher057_backlog.md), then the [release checklist](../researches/oblivion/KOMP_RELEASE_NOTES.md). Check the two language buttons and launcher and pack downloads. Publish only by explicit decision.

## Decisions made without the owner

Use existing catalogue, receipts and rollback. Keep optional flags compatible with old readers. Require explicit support for new writes. No change to download strategy.
