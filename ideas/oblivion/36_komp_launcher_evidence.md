# Idea 36 · Bind every verification run to the executable and test inputs

> **Created:** 2026-12-21 · [AI] second launcher review
> **Parent:** [Launcher compatibility plan](../../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
> **Status:** Partial evidence in the local report. Automatic per-run capture remains open.
> **Outbound:** Local verification only. Publication deferred.

## Goal and acceptance

A green log without binary identity can describe a previous build. Some cases use source hosts and others use a compiled launcher.

Swap the expected binary and require a refusal. A network fault test must distinguish the intended refusal from an unrelated crash. Capture split cancellation, low space, retry and unchanged saved files.

## Implementation sketch

Record the source revision, changes, executable hash, fixture tree, catalog digest and test mode at the start of each run. Keep distinct evidence for dry controls, direct calls and real processes.

## Fit and boundaries

[Launcher backlog](../../plans/launcher050_backlog.md) · [Related defect](../../bugs/225_dry.md). Preserve independent pack and launcher versions, the offline game and the publication hold. No product scope change follows from this proposal.

[Operational plan and results](../../testcases/reports/2026-12-21_launcher159.md)
