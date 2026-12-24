# Selective delivery on the isolated 0.4.1 stand

Basis: [plan 147, step 3](../../OblivionRemastered/plans/147_DONE_EPIC_launcher110.md). Use full05 and the actual launcher assembly against loopback. Keep the owner's game read-only. Count the manifest and catalogue separately. Derive expected bodies independently from catalogue sources, the prior objects and actual transfer group sizes.

- [x] Equivalence partitions. Update from each 0.4.0 profile. Fixed has no missing payload with the complete 0.4.0 cache. Full RU needs 5,208,300 bytes and Full EN needs 5,207,952. Preserve original language, check settings, removed paths, unrelated files, receipt and every selected hash. Unselected paths must stay absent in a new bundle.
- [x] Failure and retry. Interrupt a Full object halfway. Keep the old receipt. Retry with exact Range offset and the corresponding smaller confirmation. Decline a download before writing, retry, and compare request logs.
- [x] State transitions. Change only voice with a partial cache, then switch back offline. Keep prior verified objects. A mismatched catalogue or release must fail before changing the game. A damaged object should cause just its unit to be fetched if no local source remains.
- [x] Extensibility. Add a fixture mod to Full with shared data and two translations at the same installed path. Build the actual manifest and exercise the unchanged executable on both texts and voices. Fixed must never request the mod. Reject duplicate destinations and a missing translation before registering either language. Check corrupted and overlong cached units, refusal, retry, and offline reuse from a different bundle.
- [x] Direct upgrades. From the same Full RU installation with original speech, offer only a version two, three or four increments ahead. Preserve the mixed pair. Require only transfer units containing missing content, an obsolete path removed, untouched user file, and all applicable one-time edits.
- [x] Cold setup and compatibility. Exercise mixed pairs with no prior payload. Read a genuine old receipt, test the old client against new metadata. Reinspect and remove. Record any untested paths separately, including live game dialogue.

## Execution and coverage

[Observed results and exact commands](reports/2026-12-20_komp110_delivery.md). The initial scope covered upgrades, retry, state changes, cold setup and legacy compatibility. The bilingual mod and release skips extend it following the owner's questions. Negative cases below are regressions from review. Keep these cases with the feature.

| Case | Stand and action | Pass condition | Status |
|---|---|---|---|
| Upgrade | full05, old EXE and new EXE, four primary rows | Selected paths and expected bytes above. Fixed still asks at 0 bytes | Pass |
| Resume | full05, drop the Full response at 2,254,592 bytes | Same offset for 206, smaller proposal, old journal until success | Pass |
| Switch | full05, decline then accept voice change, disconnect and remove | 616 payload bytes with prior pack present, seven original hashes after removal | Pass |
| Profile matrix | Small files, all 8 × 8 transitions | Correct receipt after reopening, no duplicate destinations | Pass |
| Language | Fixture mod, change text then speech | Only the intended transfer units, unchanged common file and translation on voice change | Pass |
| Skip | Synthetic targets 0.4.3–5 from 0.4.1 | No intermediate URL, five requests including the shared ZIP, two edits, obsolete file removed | Pass |
| Protocol | 200 after Range, 416, 404, malformed 206 | Revised confirmation, verified manifest retained, prefix preserved | Pass |
| Cache | Same-length corruption, missing marker and payload, other bundle, interrupted update | Repair from verified bytes or fetch only missing units. No writes to the receipt on refusal | Pass |
| Lock | Exclusively lock unrelated same-size objects in current and previous bundles, then the actual installed translation | Ignore the unrelated objects. A locked destination must preserve the receipt and old text. Retry after unlock | Pass |
| Space | Small real transfer and separate simulated drive budgets | Account for expanded files, copies and reserve. Refuse insufficient capacity on each drive | Pass |
| Release acceptance | Native confirmation, live game audio, physical volume exhaustion, tag order | Separate plan 147 release gate | Open |
