# 324 · Restore collisions and unresolved Fixed load checks

28 December 2026 · S2 · KOMP development stand, outside the shipped pack.

## Reproduction and expected behavior

### Single-stand overlay after the seal · 29 December 17:30 Minsk

INTENT: the old private guard copies over saved metadata even if a separate writer changed it after verification. A stand must preserve all versions and refuse the launch on a conflict. The actual d153738pier39a returned 64 matching files. The race was exposed only by a synthetic writer in guard39/test_early39.py.

- [x] Before Play check both manual inputs and compare each destination with the sealed list. For the one existing target retain the displaced file through the swap and verify its bytes. Create the absent slot without replacement. Keep the ordinary full guard and both retained ZIPs.
- [x] Check the two-file operation in isolation with late and unexpected input and retry on a new tree. No frame work. Check the actual run and restoration separately. Historical and paired guards remain outside this private replacement.

At 17:38:22 Minsk [high40a](../testcases/reports/2026-12-29_coord40.md) passed admission across the two volumes. The private manual40 adapter used a random staging name on the destination volume and retained the displaced metadata with the backup on the work volume. Both digests matched 94944e06. No staging files remained. Only the operator writes the private seed and the game profile. Keep that isolation. The inner PowerShell fragment alone does not detect a renamed slot with unchanged bytes or a writer deliberately occupying its generated backup name. The driver validates the exact slot and metadata before starting and before selecting. No broader protection claim.

### 28 December · Recovery destinations, shift 33

INTENT: the PowerShell reader compares known hashes but misses unlisted and hidden files. R4 requires a complete comparison and refusal before displacing ambiguous player data. The rule applies to existing files and missing destinations.

- [x] On a disposable 50-file run with a changed save, an extra save and a missing Config/Windows/private/missing.ini, the reviewed 24+25 proposal wrote into a hidden parent and reported success. With a directory at missing.ini it replaced another slot before reporting an incomplete set. It also accepted a digest wrapped in a one-element array. The Windows file listing and the missing-file loop used different checks.
- [x] Rebuilt the proposed inventory check and preflighted every destination on isolated trees. The normal missing-file restore, dry run and read-only retry passed. Unchanged guard and pack15 pins. See [R4](../testcases/TC_quality_m_051.md).

**Independent review, 17:04 Minsk.** Reproduced on disposable trees with PowerShell 8d943dbd46c5. A single JSON object with a Count property of 50 left one file out of 51 and reported verified 50. Replacing a hard-linked save changed its unrelated sibling. A hidden Saved root passed. Corrupting the source after preservation copied damaged bytes before refusal. A newer timestamp with the same bytes did not stop the write. No player data affected. Require a real array of unique rows, plain inputs, rejection before writing and fresh evidence after preparing copies.

TWINS: the PowerShell inventory pattern also occurs twice in the pinned komp_run.ps1 and twice in the private slow060/guard.ps1. Both call Unlock-Game before restoring the guarded trees. The legacy Python manual entry trusts a subset of the list. Hold those separate paths for a protected integration, including pre-overlay measurement and exact exit evidence.

The manual PowerShell reader now requires a real array, compares both inventories, refuses linked entries and hidden changes, rechecks times and bytes after preservation and publishes verified copies on the same volume. The receipt is exclusive. [Review and retest](../testcases/reports/2026-12-28_coord33.md). A failure during publication may leave intermediate state. Preserve the evidence and inspect it before proceeding. No live recovery is claimed.

### 28 December · Temporary plugin ownership

INTENT: the old altar and soul stands remove named DLLs after any returned stop. The staves stand removes two files and restores a shared load order. Each run may retire only its own temporary additions. A packaged plugin and its log must survive a stale or unrelated stop. Use the existing machine lease and the real session checks as separate requirements.

- [x] Reproduced on disposable paths with a returned session double. Two pre-existing DLLs became zero on the earlier altar stop.
- [x] Isolated the temporary files, preflighted the set and checked the lease, file identity, immutable content and load order before cleanup. On the separate bare staff run a new receipt represents an empty set.
- [x] Nine groups on copies, including an unrelated run, wrong lease, a same-byte replacement, a changed DLL, an interruption after unlink, a new file during retry, a late collision, a pre-existing log, log archival and the bare control. [Report](../testcases/reports/2026-12-28_coord32.md). Live process and restoration remain open.

TWINS: searched unlink and plugin placement in komp-souls. Two additional drivers, souls.py and staves_run.py, now share trial_files.py. The independent sentence.py also uses the souls start and stop. Keep the tests on one volume. Hard-link support, exclusive lease and a closed game are required. No package should use these legacy install routines. Never treat a file rollback as proof that the game exited cleanly or that saves were restored.

**Shift 32 follow-up.** A refused launch before run creation used to strand the temporary DLLs. A death between links or an error after load order replacement could prevent recovery. Reproduced on disposable paths. The current stand now distinguishes staged files from an incomplete attempt, requires an exact readiness receipt, and restores the original order before removing temporary links. Sixteen interruption tests passed. Inspect an interrupted staging directory before another attempt. The PowerShell recovery still needs independent verification of extra backup files and hidden directories before use. The Python recovery change and the late-session guards remain isolated proposals.

### 28 December · Frozen d8 and d9 inputs

At 14:03 Minsk, `python -B -I -X utf8 .work/coord31/migration31/recovery9/baseline.py` reproduced a false success on an isolated Fixed EN replica. The target receipt named the 125-file voice variant, but its file list contained the 53 original-voice files. The primary receipt claimed d9 while the backup still identified d8. Keep the unmodified stand away from player data. Validate the selected catalogue, file inventory, launch information and both receipts. Refuse uncertain compensation until inspected. The separate desk stand also accepted a stale mirror before the 14:05 check. See .work/coord31/transfer9_plan.md.

Use an isolated installation, one changed file, one removal, one addition and a saved receipt. Place a foreign file at the receipt or payload staging path. Restoration must refuse before modifying the installation or that file. Interrupt replacement before and after the write. Expect the original bytes and receipt with no staging residue. Retry with a fresh backup and verify the full resulting tree. Repeat on the f17 and d8 payload differences.

For Fixed, inject a lost channel response in the world readiness check. The original loop catches the stop as if the world were still loading. The client guard blocks the next delivery. Require immediate propagation, even when the error derives from RuntimeError. A valid loading response may be sampled again. The same read must show a live pawn outside the main menu and an unfrozen world before success. Keep the 32 second hold.

## Cause and scope

The original restore routine opens a predictable sibling for writing without claiming it. It can overwrite a pending file or leave its own partial data on error. Recovery can collide with that same path. The Fixed readiness probe catches process, assertion and channel failures together, then reads the controller again on success. Exercise both corrections at the real Python entry points with isolated dependencies. No changes to the retail launcher, saves or pack logic.

## Result

The staging name is exclusively reserved. Each rollback write uses its own directory. A failed operation attempts each independent repair and verifies the previous installation before returning the prior receipt. A failure during recovery reports the original exception, failed repairs and backup location. Leave the backup intact. Inspect and restore from that backup and verify the full original tree before any retry with a fresh backup.

The Fixed probe reads the controller, pawn, health and pause state in a single request. Only an explicit loading response authorizes another sample. The Full status-line path is unchanged. [Replica and fault tests](../testcases/reports/2026-12-28_stand_recovery.md) passed. Keep the Fixed game path open until a fresh protected launch.
