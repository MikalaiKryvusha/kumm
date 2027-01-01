# Bug 334 — the game stands still for seconds when a garbage pass begins

**Status:** 🔴 OPEN, research only
**Severity:** S2 · **Fixing:** after the release of 0.6.0, unless it is seen more often
**Version/build:** Steam 1.512.105.0, Full RU d32 with OblivionPerfFix 2.1.0, and the stock side of a flight of 12 December 2026 · **When/context:** 1 January 2027, found by coordinator 56 while the frames round the Imperial City were measured

## Symptom

One frame takes 0.9 to 5.1 seconds while the hero travels. No loading screen, no crash, the game goes on afterwards.

## Repro

None on demand. Three such frames in 239 measured flights, 111 minutes, `python -X utf8 .work/coord56/long56.py 500`:

| Flight | At second | Length | Build |
|---|---|---|---|
| 20261212-151253-icflight-1212-1512-stock-r1 | 66.9 | 2296 ms | stock side, OblivionPerfFix switched off |
| 20270101-004343-p55ab1b-now-r1 | 84.4 | 907 ms | d32 |
| 20270101-012724-l56d32pace0127-now-r1 | 128.8 | 5125 ms | d32 |

## Forensics

- Both of the logged ones begin within the same second as a garbage pass, 00:49:26.946 `[gcprepahead] GC pass` and 01:34:22.272 `[gcafterbusy] timer pass put off 29 frames … then run`.
- perf-threads.csv: in the five seconds every thread of the game is idle, the background workers fall from 490 % to nothing, 0.7 MB/s are read. So something waits, nothing works.
- MsCPUWait of the frame is 0.3 ms, the game thread itself is the one that waits.
- It is older than the thirteen mods of 0.6.0 and needs no OblivionPerfFix.

## Root cause / Hypotheses

1. The mark of the garbage pass waits for a worker, and all workers wait for something the game thread owns. A timeout ends it, 5125 ms is close to 5 s. Related, [bug 202](202_komp_load_hang.md), a load that never ended.
2. The pass waits for the loader of assets to let go of its lock.

## Fix plan

1. A flight with `-Stacks` for all threads until one is caught, the stacks of the waiting threads name the two sides.
2. Compare with the notes of LTSharpe on garbage passes, `GcMarkPriority`, `GcPassAfterBusy`, `TaskWaitDeadlockGuard`, then tell him.

## Decisions made without the owner

It does not hold 0.6.0, it stood in the game before. Sent as [issue 138](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/138) by the word of KRINIK at 03:36. KRINIK was told on 1 January 2027 at 01:58.

## Links

[Report](../testcases/reports/2027-01-01_coord56.md) · [bug 202](202_komp_load_hang.md)
