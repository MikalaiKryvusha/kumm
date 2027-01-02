# Bug 323 · Unexplained health loss in a neutral sword trial

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** stand corrected, [full matrix passed in one run](../testcases/reports/2026-12-28_komp060_combat30.md). Full RU d8, Steam 1.512.105.0. No confirmed player defect. 28 December 2026 01:06 Minsk. [First 30 contacts and controls](../testcases/reports/2026-12-28_komp060_combat29.md).

## Evidence

Protected d829hits, ordinary steel longsword against a fresh brown bear at Strength 100 and Luck 50. Both damage tables were neutral before and after the strike, inventory 13, Blade 99, target ff0009a7, Spine2_M. Health 140 to 104.77696991, loss 35.22303009. Expected single contact 12.66864485. First four cases at 0, 25, 50 and 98 passed. The script stopped at the first discrepancy and cleared the target. No hidden or headshot event was recorded. Logs in .work/pack15/d829hits_komp_combat_skills_010049.out and .work/sliders8/runs/d829hits. Do not count this series as passed.

## Next checks

- [x] Observe HP timing on new targets. The diagnostic 99 hit on ff0009a9 dropped from 140 to 127.33135223 at 0.713 s and stayed there. At skill 100, ff0009ab dropped from 140 to 127.09985352 at 0.734 s, followed by 41 more decreases through 119.59985352 at 1.483 s. Loss rate after contact 10.01 HP/s. At the final read 102.09985352 remained. See HitTrace in the run's UE4SS.log. The first 99 trial was not instrumented. Its cause is still an inference. Exit 0, 64/64 originals and separate preferences restored.
- [x] Used independent timed samples to detect sustained post-contact loss on an eligible light blade hit. NEW_combat_skills.md, Ranks, secondary effects and costs, identifies a chance of damage over three seconds at floor(skill / 10) per second starting at rank 75. Log these extra trials separately. Only an observed sustained loss can trigger a bounded new trial on a fresh target. Never retry a plain mismatch, an unrelated loss profile, a loadout or transport failure. Keep the 0.002 and 0.02 checks unchanged.
- [x] Require both difficulty tables, exact loadout, real inventory rows, combat log and per-hit losses before accepting any new series. Verify guard restoration.

## d829blades, 28 December 01:19–01:28 Minsk

The sustained loss check recorded an extra effect on ff0009a7 at Blade 98, 120.92349243, 114.56927490, 111.32913208, 100.41311646 HP. Total loss 39.58688354. The next fresh target lost 12.58688354, a difference of 27. The measured rates match the three-second perk at nine HP per second. Regular contacts at 99, 100, 101, 150 and 200 passed. The first nine accepted rows remain in the sealed prefix_before_400.csv, SHA-256 f34e4f552f5298f2592be82cba48e1f0cc46e0445153c3378d36bfc4bd58aea9.

The setup stopped before the first 400 contact. A direct setav 400 read back 245, modav then stopped at 299. The live base and adjusted skill were 99 and 299. A one-point change to the base let the normal surplus transfer reach 300. In the same protected test process, raising the base in increments bounded to 0–200 reached a stable 400 twice and returned to zero both times. This is a setup issue. It does not establish a progression ceiling for players. The new setter reads base and total together, waits for transfer, checks the total again and refuses drift. No game code changed. Fourteen offline checks passed.

Continue only from the verified setup refusal, after revalidating all nine rows against the unchanged oracle and matching the process, overlay, uncapper and neutral tables. No previous target may count a second time.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the stand was corrected, the pack never had the fault.
- Where: pack 0.6.0.
- How verified: [the full matrix of hits in one run](../testcases/reports/2026-12-28_komp060_combat30.md). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
