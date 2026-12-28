# 324 · Restore collisions and unresolved Fixed load checks

28 December 2026 · S2 · KOMP development stand, outside the shipped pack.

## Reproduction and expected behavior

Use an isolated installation, one changed file, one removal, one addition and a saved receipt. Place a foreign file at the receipt or payload staging path. Restoration must refuse before modifying the installation or that file. Interrupt replacement before and after the write. Expect the original bytes and receipt with no staging residue. Retry with a fresh backup and verify the full resulting tree. Repeat on the f17 and d8 payload differences.

For Fixed, inject a lost channel response in the world readiness check. The original loop catches the stop as if the world were still loading. The client guard blocks the next delivery. Require immediate propagation, even when the error derives from RuntimeError. A valid loading response may be sampled again. The same read must show a live pawn outside the main menu and an unfrozen world before success. Keep the 32 second hold.

## Cause and scope

The original restore routine opens a predictable sibling for writing without claiming it. It can overwrite a pending file or leave its own partial data on error. Recovery can collide with that same path. The Fixed readiness probe catches process, assertion and channel failures together, then reads the controller again on success. Exercise both corrections at the real Python entry points with isolated dependencies. No changes to the retail launcher, saves or pack logic.

## Result

The staging name is exclusively reserved. Each rollback write uses its own directory. A failed operation attempts each independent repair and verifies the previous installation before returning the prior receipt. A failure during recovery reports the original exception, failed repairs and backup location. Leave the backup intact. Inspect and restore from that backup and verify the full original tree before any retry with a fresh backup.

The Fixed probe reads the controller, pawn, health and pause state in a single request. Only an explicit loading response authorizes another sample. The Full status-line path is unchanged. [Replica and fault tests](../testcases/reports/2026-12-28_stand_recovery.md) passed. Keep the Fixed game path open until a fresh protected launch.
