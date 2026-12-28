# KOMP · Verify the player's launcher before publishing

First verify [KRINIK's commissioned build](../../GOAL.md#who-komp-is-for) under [rule 62](../../HOUSE_RULES_REFERENCE.md#rule-62). Apply the following public distribution checks separately. A verified download alone provides no evidence of what runs on his machine.

> **Created:** 2026-12-20 · [Decision](KOMP_RELEASE_TRUST_ru.md) · KUMM 0b5e9d62
> **Parent:** [Hotfix and release plan](../../../OblivionRemastered/plans/139_EPIC_komp050.md)
> **Status:** Active. [Owner decision, 21 December 2026 16:36 Minsk](../../plans/launcher050_backlog.md#defender-only). This supersedes the original scan selection.
> **Outbound:** Versioned local Microsoft Defender Antivirus report, exact filename and SHA-256 at all four download buttons.

Only local Microsoft Defender is used. Do not submit the executable to external services. Prepare the report in parallel with release documentation. No publication is authorized by this procedure. [Historical 0.4.1 checks](../../testcases/reports/2026-12-21_launcher041.md).

1. List each button's actual href in the RU and EN README and the RU and EN release notes. Resolve the filename and launcher tag from the link. Pack and launcher versions can differ. The former 0.4.0 README and notes have opposite language order.
   - [OWNER] 21 December 2026 10:39 Minsk · «ты обять обложку забыл на релизноутсах». Start each launcher release body with the centered 960-pixel `art/storefront/komp-cover.webp` banner from the public raw URL. GitHub already supplies the release title. Use the [language-button checklist and examples](KOMP_RELEASE_NOTES.md#чек-лист-выпуска) for both products. Open each language destination as well as the four download links. After publishing, run `node testcases/tools/komp-launcher-cover.cjs <launcher-version>` and inspect the first screen in `.work/launcher-<launcher-version>-cover.png`. Check the image above the first language and all four localized download links.
2. Freeze the final bytes after building and any signing. Compute the full SHA-256 with `Get-FileHash -Algorithm SHA256 -LiteralPath $exe`. Match every uploaded asset name and digest against the local sums and release asset list. Compare both launcher copies if the pack includes the same EXE.
3. With Microsoft Defender active, scan the final file locally. Check the exit status and read the complete output. Record file name and size, SHA-256, UTC start and end, platform, engine and signature versions and signature update time. Remove local paths and account identifiers. The result applies only to these bytes. A scan is not a certification.
4. Save the report in docs/releases/KrinikOblivionLauncher_X.Y.Z_Defender.txt. Immediately below each download button in the README and release notes put the exact filename, digest and a link pinned to launcher-vX.Y.Z pointing at the matching report.
5. Before publication verify all four placements. A replaced binary, wrong tag, stale checksum, wrong hash in the link or missing button in one language fails the check. If bytes changed, start again with the final EXE. A changed pack version with unchanged launcher bytes preserves the launcher filename and digest.
6. After publication check the rendered GitHub pages, download the exact linked assets, recompute SHA-256 and open the reports. Record the version, filename, digest, scan date, URL and any exceptions in the release evidence.
