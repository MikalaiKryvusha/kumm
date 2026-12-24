# Bug 245 · Repeated repair duplicates player backups

**Status:** DONE · verified locally
**Build:** Launcher 0.5.0 at 1e23b0d
**Environment:** Windows, isolated process, 21 December 2026
**Evidence:** [Results](../testcases/reports/2026-12-21_launcher245_recovery.md) · [Test](../testcases/tools/komp159_recovery.py)
**Severity:** S2
**Fix accepted when (observable):** Every distinct player edit has one complete backup after interruption and retry. A later edit to one path preserves its old version.

## Description

An interrupted repair retains the first set of backups. Retry copies the same data again.

## Steps to reproduce

1. Start Verify on a Full profile with two edited files and one missing file.
2. Confirm repair and terminate the disposable host after the first actual replacement.
3. Recover in a new process and retry. Count backup contents and confirm a clean installation.

## Expected result

Recover the exact prior state, then preserve the two original edits once. Never overwrite an existing conflicting backup.

## Actual result

On the exact built binary the state restored correctly. The final backup directory contained four files totaling 54 bytes instead of two totaling 27.

## Root cause and correction

A random directory per audit gave identical input distinct destinations. Check prior copies under the writer lock and publish a new copy only after complete verification. The existing journal remains responsible for rolling back managed paths.

## Decisions made without the owner

[AI] Keep the prior layout readable on disk. Do not remove historical backups.

## Links

[Plan 161](../../OblivionRemastered/plans/161_DONE_epic159_2_repair.md)

## ✅ STATUS: DONE (21 December 2026 15:01 Minsk)

Hygiene: Source review and fixture comparison.

Functional run: Seven real process stops passed. After recovery and retry, two edits retained two backups. A new edit retained its predecessor. A modified backup refused replacement.
