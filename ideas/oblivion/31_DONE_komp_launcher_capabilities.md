# Idea 31 · Check required launcher operations before offering a pack

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 2026-12-21 · [AI] second launcher review
> **Parent:** [Launcher compatibility plan](../../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
> **Status:** Implemented and tested on staged complete and cumulative manifests.
> **Outbound:** Local verification only. Publication deferred.

## Goal and acceptance

A launcher can recognize a pack version without knowing a required operation. The old Quickbar case left the version correct and the settings history incomplete.

Test a known operation, an unknown required operation, optional metadata and a missing declaration on a legacy full release. Unknown mandatory work must leave Play available with no pack transfer. Corrected metadata must recover on retry.

## Implementation sketch

Describe mandatory operations and supported schema in the release metadata. Compare with the running launcher before offering a pack. Use the existing decision mechanism instead of a version-pair table.

## Fit and boundaries

[Launcher backlog](../../plans/launcher050_backlog.md) · [Related defect](../../bugs/226_DONE_komp_same_version_history.md). Preserve independent pack and launcher versions, the offline game and the publication hold. No product scope change follows from this proposal.

[Operational plan and results](../../testcases/reports/2026-12-21_launcher159.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:12 +03:00)

- What was done: a release names the operations it needs, a launcher that does not know them offers nothing and keeps «Играть».
- Where: public since launcher 0.5.0.
- How verified: the published launchers 0.5.0 to 0.5.4 never see a pack of pieces and offer their own update first, cases U9 to U12 of [0.5.5](../../testcases/reports/2026-12-23_launcher055_pieces.md).
