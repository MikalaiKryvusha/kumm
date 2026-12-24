# Bug 305 · a leftover installation receipt after removing the pack with an older launcher

> 25 December 2026 Minsk · [Plan 86](../plans/86_epic84_integration.md) · fixed and retested on development launcher 0.6.0, not published.

## Symptom

The main window shows a clean game after a legacy removal while the installer sees an incomplete pack. A foreign file under the old path can make Play available. A separate path loses recovery when only the copy survives and removal is interrupted.

## Repro and forensics

Run testcases/tools/komp060_manifest.py against the built EXE. Install with 0.6.0 and remove with 0.5.6. Inspect, then add a same-size foreign file. Finally reinstall, lose the primary receipt, interrupt removal after the first file or the last receipt and recover. The earlier outputs are in .work/main047/phase2-before.txt and recovery-before.txt.

## Root cause and fix

The old version knew only installation.json. The copy reader trusted a path alone. The transaction staged a missing journal as a deletion and deleted the surviving copy outside Undo. Unify detection, check file contents and remove only existing receipts inside the transaction. [Run and independent review](../testcases/reports/2026-12-25_launcher060_integration.md).

## Decisions made without the owner

A lone receipt needs file evidence. Keep the primary path inexpensive and look at the smallest files first only on fallback.
