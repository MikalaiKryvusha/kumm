# Bug 337 · Stock reader reports 64 real Deluxe records as absent

**Status:** DONE · fixed and verified · S2 verification gap · 1 January 2027, Full RU and EN d39 and 0.5.0

INTENT: stock_forms accepts only the exact master count. The check must find every defined live record of the requested type. The tool's documented plugin_file.resolver rule counts slots at or above the local master count as own.

Run tools/pack050/sync_map_check.py with --assets and --stock but without --base. All 64 d39 invalid entries name AltarDeluxe.esp. Its 12 masters and 675 own forms at slot 13 produce zero stock definitions. plugin_file.walk found all 64 distinct IDs with matching live types. A comparison with 0.5.0 skips unchanged overrides. Do not waive missing map rows.

- [x] Share structured header parsing and ownership between both paths, retaining the group skip for the large ESM. Reject deleted, ambiguous and reserved records.
- [x] Test slot below, equal, above, reserved, repeated and deleted, misleading MAST text and a real missing override. Retry both versions and compare the entire missing and invalid sets.
- [x] Re-run owners and the 0.5.0 → d39 comparison. The check is private and does not change the game.

Hygiene: test_stock_definitions_match_plugin_slots failed before the change. All ten tests then passed, including 21 + 28 + 82 removals of individual rows in the three archived cases under .work/team21/life21/crash09. The test also rejects a missing key and exercises recovery after malformed inputs.

Functional run: [comparison](../testcases/reports/2027-01-01_coord58.md#stock-forms). In all four Full variants 64 false positives disappear. The five other invalid records of 0.5.0 are still flagged there. All 39 inherited missing rows remain visible on d39. The absolute scan still fails and the change check passes. No changes to either tested catalog.
