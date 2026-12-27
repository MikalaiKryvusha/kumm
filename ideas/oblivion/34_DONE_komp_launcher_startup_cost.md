# Idea 34 · Measure and reduce repeated work when showing an installed game

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 2026-12-21 · [AI] second launcher review
> **Parent:** [Launcher compatibility plan](../../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
> **Status:** Initial discovery and changed folder fingerprinting moved to a worker. Physical end-to-end latency remains open.
> **Outbound:** Local verification only. Publication deferred.

## Goal and acceptance

A warm launch or redraw can synchronously read a receipt, fingerprint or font resources. Transfer totals hide this cost.

Compare cold and warm runs with Full and Fixed on the same machine. Record UI latency, managed bytes, allocations and retained handles. Verify external edits, a second copy, DPI changes and missing files. Ordinary unchanged interaction should fit the 16 ms house budget.

## Implementation sketch

Measure initial startup, refresh, settings and recovery separately. Reuse unchanged presentation data and invalidate it on a real source change. Keep writer-lock and final integrity checks.

## Fit and boundaries

[Launcher backlog](../../plans/launcher050_backlog.md) · [Related defect](../../bugs/215_DONE_komp_reads.md). Preserve independent pack and launcher versions, the offline game and the publication hold. No product scope change follows from this proposal.

[Operational plan and results](../../testcases/reports/2026-12-21_launcher159.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:12 +03:00)

- What was done: the first look at the game folder and its fingerprint run beside the window, an unchanged picture is not drawn anew.
- Where: public since launcher 0.5.0.
- How verified: twenty refreshes in 4.77 ms, a change of scale in 3.10 ms at most, [release run](../../testcases/reports/2026-12-21_launcher050_release.md).
- Not covered: the time from the click on the shortcut to the finished window on a slow disk. The reading of the whole pack during an installation is [bug 215](../../bugs/215_DONE_komp_reads.md).
