# Plan 86 · Integrate launcher 0.6.0 with the pack

> 24 December 2026 Minsk · [Epic 84](84_EPIC_launcher060.md) · “Integrate and measure.” · [Phase 1 evidence](../testcases/reports/2026-12-24_launcher060_manifest.md)

## Goal and acceptance

A real update selects the correct instructions in all eight variants. A slow start reaches the menu, interrupted updates recover and the owner keeps ray-traced water after a run. Verify actual I/O on the same input before and after the launcher update.

- [x] Use an internal test package built by komp_candidate.py from the current development branch. This does not establish pack readiness. Run the existing settings, recovery and update stands with the published readers and launcher 0.6.0. Verify new operations are refused before writes on unsupported readers. Test removal by 0.5.6 after 0.6.0 and detection of a stale receipt copy.
- [x] Extend komp060_manifest.py with process termination during a grouped INI update. Compare both receipts, both files and original settings after recovery and retry. Keep the exception test.
- [ ] Reproduce the 70 s boundary in a disposable loader stand for bug 304. Observe entry to the main menu, the loader exit and the absence of a stale process. Do not induce a game crash on the owner's installation.
- [ ] Run Full and Fixed, both languages, both voices. Check actual launch and Verify on the UI. Compare full-size reads with the baseline in komp_arch045.py. Keep frame time measurements separate from hidden runs.
- [ ] Finish on the newest personal build. Require receipt, hash and saved plus live water checks from the [owner run](../testcases/reports/2026-12-24_komp_owner_rays.md). Run one independent review for the integrated batch.


## Evidence from the development snapshot

[Results, controls and limits](../testcases/reports/2026-12-25_launcher060_integration.md). All eight combinations were installed and checked. Only Full RU with the Russian voice was a full-size update from 0.4.6 in the I/O comparison. The controlled 70 s wait passed. Real delayed entry to the main menu stays open. Do not equate this evidence with readiness for a pack release.
