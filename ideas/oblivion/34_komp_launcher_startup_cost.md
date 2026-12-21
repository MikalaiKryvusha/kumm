# Idea 34 · Measure and reduce repeated work when showing an installed game

> **Created:** 2026-12-21 · [AI] second launcher review
> **Parent:** [Launcher compatibility plan](../../../OblivionRemastered/plans/154_EPIC_launcher_compatibility.md)
> **Status:** Initial discovery and changed folder fingerprinting moved to a worker. Physical end-to-end latency remains open.
> **Outbound:** Local verification only. Publication deferred.

## Goal and acceptance

A warm launch or redraw can synchronously read a receipt, fingerprint or font resources. Transfer totals hide this cost.

Compare cold and warm runs with Full and Fixed on the same machine. Record UI latency, managed bytes, allocations and retained handles. Verify external edits, a second copy, DPI changes and missing files. Ordinary unchanged interaction should fit the 16 ms house budget.

## Implementation sketch

Measure initial startup, refresh, settings and recovery separately. Reuse unchanged presentation data and invalidate it on a real source change. Keep writer-lock and final integrity checks.

## Fit and boundaries

[Launcher backlog](../../plans/launcher050_backlog.md) · [Related defect](../../bugs/215_komp_reads.md). Preserve independent pack and launcher versions, the offline game and the publication hold. No product scope change follows from this proposal.

[Operational plan and results](../../testcases/reports/2026-12-21_launcher159.md)
