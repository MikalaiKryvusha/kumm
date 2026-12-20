# KOMP · Verify the player's launcher before publishing

> **Created:** 2026-12-20 · [Decision](KOMP_RELEASE_TRUST_ru.md) · KUMM 0b5e9d62
> **Parent:** [Hotfix and release plan](../../../OblivionRemastered/plans/139_EPIC_komp050.md)
> **Status:** Required from 0.4.1. Not yet executed for 0.4.1.
> **Outbound:** The final launcher EXE to VirusTotal at release, with its exact name, SHA-256 and report link next to each download button.

1. List each button's actual href in the RU and EN README and the RU and EN release notes. Resolve the filename and launcher tag from the link. Pack and launcher versions can differ. The former 0.4.0 README and notes have opposite language order.
2. Freeze the final bytes after building and any signing. Compute the full SHA-256 with `Get-FileHash -Algorithm SHA256 -LiteralPath $exe`. Match every uploaded asset name and digest against the local sums and release asset list. Compare both launcher copies if the pack includes the same EXE.
3. At release, submit the exact launcher EXE on [VirusTotal](https://www.virustotal.com/gui/home/upload) for analysis. If a matching report exists, request a fresh analysis. Wait for completion and open the result. Compare the report SHA-256 to step 2. Do not mark an absent, queued, stale or failed report as a pass. Investigate unexpected detections before publication. This authorization covers the launcher only.
4. Put the exact Windows filename, full checksum and a clickable VirusTotal report link immediately below every corresponding download button. Generate the repeated blocks from the verified file data. The report URL is `https://www.virustotal.com/gui/file/<sha256>`. Constructing a URL alone does not establish that the report exists.
5. Before publication verify all four placements. A replaced binary, wrong tag, stale checksum, wrong hash in the link or missing button in one language fails the check. If bytes changed, start again with the final EXE. A changed pack version with unchanged launcher bytes preserves the launcher filename and digest.
6. After publication check the rendered GitHub pages, download the exact linked assets, recompute SHA-256 and open the reports. Record the version, filename, digest, scan date, URL and any exceptions in the release evidence.
