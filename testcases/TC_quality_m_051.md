# quality_m | Recovery and release guard regressions

Created 2026-12-27. Parent: KUMM plan 189 review R4, R5, R7 and R10.
Goal: stop before displacing ambiguous player data, protect an already published release,
accept only a real media file or a documented exception, verify the draft by language.
No change to the phone servers. No production recovery, remote release or live draft calls.

- R4. Run both dry and apply against 50 synthetic backup entries. One file changed and one extra.
  A completed run can restore and preserve both, previous copies survive. A missing end, a newer
  player file or an invalid backup stops before any file moves. A verified retry is a no-op.
  - [x] On first recovery, reject unexpected backup files, changed hidden data and missing targets under hidden directories before preservation. Check the source of each replacement as well. A regular absent file under a visible directory can return. An occupied directory at a file destination blocks the entire operation.
  - [x] Repeat on an exact set using either supported receipt, with extra, missing or changed data in either tree and each protected leaf. Include hidden files and directories. Check bytes and modification times, plus an unrelated sibling.
  - [x] Compare the two incremental PowerShell proposals and the independent Python reader on 64 synthetic entries. Keep exit status, receiver identity and file recovery separate.
  - [x] Rebuild the historical vault checks from the V3 zip separately from the current tools. Keep old pins and the pack15 launch chain unchanged.
  - [x] Refuse a single JSON object claiming 50 rows, hidden Saved root, hard links to unrelated files, backup drift during preservation and a later write time with identical content. Neither an archive nor an error message authorizes a partial write.
  - Cost is confined to explicit offline recovery. Index the manifest once, inspect both mutable trees per decision and copy only changed files. Measure elapsed time at 50 and 64 entries. No per-frame work.
- R5. Fake all gh, curl, timing and release requests. A matching asset after reply loss needs
  no second upload. A public release or a changed release ID cannot be deleted from or edited.
  Validate both obsolete and replaced assets, retries and optimized Python. A valid draft still completes.
- R7. Exercise the hook with a private test repository. Empty, missing and directory paths must
  be refused. A SHA in prose is not a payment. A real Media-for plus a new wait is valid.
- R10. Synthetic rendered HTML with two language buttons and animated or static images.
  A missing or misdirected button and a language without animation must fail. Check the positive
  path with matching sections. No network access.

Use the commands and observations at the end of this note. Owner files and online GitHub remain outside scope.

[28 December review, retests and limits](reports/2026-12-28_coord33.md).

## Stand and run report

KUMM, 27 December 2026, Windows PowerShell, Python 3.14, Node, Chrome and the existing KUIPS Playwright.
Run from the root with TEMP and TMP in a private scratch folder.

```powershell
python -B -X utf8 testcases/tools/test_quality_m_051.py
node testcases/tools/quality_m_media_test.cjs
```

Hygiene: source comparison and isolated tests against the previous files. Functional run: real recovery script
on a substituted owner root, real local Git hook entry point, real draft browser with all remote responses
stubbed. Python release operations use a simulated service. No live owner profile or publication test.

- 16:02–16:03 original R4/R5. Eight of ten cases failed. A previous version was overwritten.
  The same-boot and missing-end cases moved files. Five publisher failures included deleting a public
  asset after an interrupted request and uploading a matching asset again.
- 16:04–16:05 new R4 and R5 passed those ten cases. 16:08–16:09 all thirteen passed including
  an invalid receipt, an exact tag check under optimization and a transition while pruning two files.
- 16:05 original R7/R10 failed nine cases. Empty file, empty path, directory, directory payment and a SHA
  in prose passed. The viewer accepted two still-only variants and two damaged button variants.
  16:07–16:08 the repaired entry points passed all fifteen cases including real decoding of a generated
  two-frame WebP and a two-frame GIF. The tests print each case and remove their temporary fixtures.

Verdict: pass on these local use cases. A lost exit receipt with divergent files now requires manual inspection.
Recovery records displaced data at after/<unique-id>/<relative path>. The publisher needs a single writer
because remote state may change between a read and a write. The draft check observes animation frame count,
not whether a movement looks right. The public page still needs its separate post-publication navigation check.
