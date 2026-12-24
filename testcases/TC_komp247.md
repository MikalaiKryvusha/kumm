# Launcher 0.5.0 · Steam detection and version warning

Basis: [issue](../bugs/247_DONE_komp_steam_detection.md), [owner decision](../interviews/interview_059_komp_version.md).
Run on isolated copies, no changes to live files. Recheck the same cases after correction.

- [x] Control 60fad99. Steam discovery of signed Bethesda 1.512.105.0 should currently reach noversion against 0.4.1. The development file should get an offer.
- [x] Partition by origin. Both copies of 1.512.105.0 and an independent byte variation should offer 0.4.1 without warnings, including warm discovery.
- [x] Boundary. Different runtime number or unreadable version metadata in an otherwise valid game should receive one nonblocking summary warning in RU and EN. No duplicate confirmation.
- [x] Failure. Reject missing game files, incomplete downloads, damaged executables, absent required content, malformed releases and changed input during installation. Restore files and retry.
- [x] Verify actual digest in receipt, settings and repair, uninstall and unchanged game bytes. Check local and feed offers, release selection, malformed manifests, rollback and update paths.
- [x] Review the candidate independently and recheck any findings before publication.

[Local results](reports/2026-12-21_komp247.md). Independent review covers issue 1 only.
