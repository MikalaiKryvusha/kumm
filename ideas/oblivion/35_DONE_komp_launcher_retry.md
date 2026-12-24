# Idea 35 · Explain an unavailable update and offer a visible retry

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 2026-12-21 · [AI] second launcher review
> **Parent:** [Launcher compatibility plan](../../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
> **Status:** Visible retry implemented locally. Unsupported operations and unavailable files have distinct messages.
> **Outbound:** Local verification only. Publication deferred.

## Goal and acceptance

When a release is incomplete the safe refusal can look like an up-to-date installation. F5 is hard to discover.

Show both languages at the supported scales. Test a missing EXE, a broken base, an unavailable feed and a corrected response without restart. No stale action or payload request during retry.

## Implementation sketch

Distinguish current, offline and incomplete states in the existing update area. Offer a retry that only refreshes metadata and leaves Play available.

## Fit and boundaries

[Launcher backlog](../../plans/launcher050_backlog.md) · [Related defect](../../bugs/233_DONE_komp_changed_feed.md). Preserve independent pack and launcher versions, the offline game and the publication hold. The owner decides the visible presentation.

[Operational plan and results](../../testcases/reports/2026-12-21_launcher159.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:12 +03:00)

- What was done: an update that cannot be loaded says why, with «Проверить ещё раз» beside «Играть».
- Where: public since launcher 0.5.0.
- How verified: by the buttons in both languages, cases W1 to W3 of [0.5.5](../../testcases/reports/2026-12-23_launcher055_pieces.md).
