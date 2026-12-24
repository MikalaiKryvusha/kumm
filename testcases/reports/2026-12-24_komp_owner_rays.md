# Taking over KOMP and restoring the owner's water

> **Created** 24 December 2026, 23:37 Minsk. **Parent** [House rules 47 and 54](../../HOUSE_RULES.md). **Version** 0.4.6 Full RU, SynthVoiceRu, Graphics build 34. **Run by** Codex.

## Work

- [x] Verify public and personal builds, preserve saves and restore ray-traced water in the owner's installed game. The switch must already be on after loading, without changing settings in the test.
- [x] Retire closed work on D. Preserve the active build, unpublished changes, release tags, archives and saves. Compare every removed branch with the released trunk.
- [x] Take 0.4.6 into both development lines. Run the inherited lightweight checks and repair the guide checks for 0.4.7. No release.

## Contour

Real machine, launcher shortcut, hidden desktop, player's latest save and settings. The owner asked to stop recognition. Stopped the repeat driver, listener and both Vosk processes for item 014, checked that they were gone and released their lock. No restart. The two version repositories were integrated in detached worktrees.

## Runs

Before installation, 827 files matched catalogue 1f3b4955aff8. The launcher switched to 392dc2dc78ee after backing up five changed files. The PowerShell 5.1 wrapper failed at Get-FileHash after the transaction. The new receipt was already on disk. A separate Python SHA-256 pass verified all 828 files. Restoring the Windows PowerShell module search path for the child process restored Get-FileHash.

The game reached the world at 23:31:08. At 23:31:53 the developer remote read the saved choice as 1, r.Lumen.HardwareRayTracing as 1, r.Lumen.Reflections.Allow as 1 and both ScreenTraces and DistantScreenTraces as 0. The log reported water on twice. No frame time claim on a hidden desktop. At 23:32:23 normal exit restored and verified 64 files. After exit all 828 files still matched.

## Checks

All 261 archived save checksums matched after cleanup. Of 1,268 copies in the first inventory, none was unique outside the retained files. The four prison saves and the graphics inventory inputs stayed at their original paths. The inventory output matched before and after. The library gained 32 byte-verified archives from nexus31. Removed 19 old worktrees and the two temporary integration worktrees, 15 private and 18 public local branch names. Each tip is an ancestor of origin/main. Remote branches, tags and the uncommitted changes in both 0.5.0 worktrees were unchanged. Private a13ed00 and public d60e22c merge the release. Both 0.4.7 heads already included it.

## Found

The 0.4.7 lightweight suite passed on that line. Its requires, menu166 and hands182 checks cannot certify 0.5.0, which currently has the release's graphics files, lacks the 0.4.7 requires test and has no 0.4.7 slider work. The merged composer imports as 0.5.0 with 44 features. No game or full pack claim for either development branch.

Two independent mod-list cases had tripped the same Russian inflection guard before reaching their assertions. The new fixtures isolate a foreign row and a voice mark. All seven passed before review. All eight passed with the added regression case. The candidate refused a 0.4.7 render over the 0.4.6 guide. After updating the guide version, the real texts command rendered 47 pages and verified 155 entries in each language.

## Traces

Local run own4a, .work/game045/own4a.out, .work/cleanup24/active_water.txt, owner_install.log, guide.txt, branches.log, trees.log, the refs snapshots and .work/saves_kept_20261224/index.json. Use the Windows PowerShell module directories when calling the legacy launcher scripts from pwsh.

The game log UE4SS.log recorded water on at 23:30:41.319 and 23:31:06.685, reflection level 3, light by rays 0. The log rotates. The persistent run logs .work/game045/owner_stop.out and .work/mods045/runs/own4a.out.txt record normal exit, restored Save_Settings.sav and verification of 64 files. The first independent hash pass is in owner_install.log. The second was observed in the console after normal exit.

## Independent review and corrections

The reviewer reproduced three gaps. First, an edit in the middle of a paragraph could escape the PDF check. Full fragments are now compared across page breaks after clipping running headers and footers. The new komp_guide_cases.py rejected all eight substitutions in two languages, including descriptions, table cells and introductions. Both unchanged guides passed. Second, duplicate README rows did not produce a difference. Third, changing category order could put names under the wrong heading. The checker now reports duplicate rows and rejects a different category order against category_keys.json shared with the PDF renderer. Re-rendered the guide and checked 168 text fragments per language.

Two archive tests also passed full decompression and matched 19 extracted files by path, size and CRC. Removed these redundant extracts and old temporary directories. The archives, legacy voice fixture and film material remain. The D volume changed from 85,351,153,664 to 125,766,746,112 free bytes at 23:51, a net increase of 37.64 GiB. External writers can change the total.

## Verdict

The installed personal build passed the water check. Release checks for the next versions remain open. No remote branch deletion or publication.
