# Full 0.5.0 review, mapped models and arrow retention

## Work
[Owner decisions](../../plans/komp050_icons.md) and [arrow requirement](../../ideas/oblivion/nexus-3787.md). Investigate differences after closing a review tab, preserve the active pages and test the actual player-facing result on disposable data.

## Contour
26 December 2026 Minsk. Solo. KUMM, private release worktree .work/ft_047 on 0.4.7. Installed Full RU ce11a27500d2. No live game or public push. Earlier [inventory report](2026-12-26_komp050_inventory.md).

## Runs and checks
- Arrow count. The old stand rejected the recorded behavior of 210 remaining. The new stand reports first-arrow state and requires enough projectiles for the stress scene. Ran komp_common047_fake.py arrows manyarrows and test_arrows.py. All expectations passed, including retention at 200 and 210, too few projectiles, early and missing expiry, and failed pickup. No gameplay change. Foreground frame timing remains open.
- .work/coord10/batch16.py validated 13 choices, applied 10 and verified three retained originals. icons16.py and check16.py cooked twice, unpacked both versions and checked all ten changed levels. Trial a4e773472725. Private worktree through 208/267, 590 main changes from 8c825ee.
- komp_shared_icons.py on t16, output .work/coord10/split7. Active SyncMap links supplied 334 item appearances including three potion links, 330 with one model, four with multiple pieces or variants. The parent of BlackHood supplies the mesh, its own blueprint the material. The old race filter incorrectly hid Argonian Bloodwine. Protect LLLeipaKey against a borrowed skull until reviewed. Out of 8,374 records, 847 draft overrides per Full profile. Names and descriptions can differ by language. Require matching non-text fields, all reference targets and matching output across voices of each language. Nine tests passed. 162 capture candidates, 39 material checks, 108 open audit rows. No generated substitute used.
- komp_reuse_icons.py composed .work/coord10/reuse_trial4 twice. check_reuse4.py verified 87 retargeted references per Full profile, 21 existing picture paths, unchanged remaining fields, links and Fixed variants. The reused shots have no evidence of the new 30 s warm-up. These results establish record routing only.
- Page 5 completed 267/267, page 6 3/3. At 16:06:55 Minsk the main page had seven returns. Page 6 supersedes the earlier book 707. Outstanding 537, 538, 590, 765, 839 and 971. Guarded batch17.py stage and icons17.py produced an isolated t17 archive trial 5c5de9e46c07. check17.py confirmed exactly 53 changed textures and 53 matching levels. Four new decisions retain the original. Do not apply this staging blindly while phone discrepancies remain open.
- The pasted phone export ended at 20,000 characters, midway through 489. All 58 complete entries matched the backup on path, SHA, number, vote, letter, note, revision and time. 209 entries could not be verified against that export. Do not interpret matching counts as matching choices.
- Chrome test_icon_conflict.cjs passed dropped replies with and without reload, a real difference surviving tab closure, both thumbnails and choice recovery. test_icon_review.cjs passed 1,011 cards, the other resolution and restart. test_icon_compare.cjs passed full and light file and HTTP runs, invalid input, two differences, retry and no upload. Simulated proxy tests refused unknown identities and writes. The two private comparison exports remain ignored.

## Found
Original Tailscale address on port 50974 returned HTTPS 200 for the page, decisions and first art bundle at 16:21. All 267 answers matched the backup. The running process still serves the old template from memory. Current project-only session could not read Tailscale control status. Never stop the existing writer before verifying that the new service can use the same owner credentials and port.

## Traces
The scripts and verified snapshots are under .work/coord10. Phone exports, private answers, server identity and launch credentials must not be committed. Rule 57 applies to future interactive pages.

## Withdrawal and replacement review, 16:24–16:29 Minsk

The phone screenshot established the owner selected Replace for item 522. Server revision 13 still held yes, letter В and a truncated note. The owner authorized edits at 16:24. Posted no and the exact question from chat to the original decision endpoint with revision checking. Verified revision 14 on disk and via the original HTTPS address. All 266 other answers matched the private backup. The old phone draft itself is inaccessible and its remaining text was not reconstructed.

After this correction page 5 reports 259 accepted and eight returned. With page 6 superseding the book, the reshoot has seven source cards. The generator expands them to 16 distinct cards and 48 exposures. A missing or cold receipt for the first shot stopped page creation before writing anything. Retain the selected Varla side view and use the three intermediate exposure levels for 971. Current session denied the machine lock. No fresh pictures or replacement page published.

Updated mobile template uses a quiet comparison button for different votes. Two nonempty comments for the same choice merge if the result fits. Test case 522 used an isolated server, closed and reopened the tab, checked both comments persisted once and that the banner and comparison button stayed hidden. The original process has the older template in memory.

## Verdict
Local verification passed. Live reload of the main review, comparison with remaining phone choices, warm captures and the in-game inventory remain outstanding.
