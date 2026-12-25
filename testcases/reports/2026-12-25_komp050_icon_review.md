# Full inventory review, both locales and owner feedback

Created 25 December 2026 Minsk. [Cases](../TC_komp050_icon_review.md), [plan](../../plans/komp050_icons.md). Codex.

## Work

Review the 1011 paths of KrinikOblivionIcons and KrinikOblivionRings, keep the owner's decisions private and publish a static public gallery. Verify the corrected assets separately.

## Contour

Windows, Node 24, Python 3, Chrome. The coordinator's t9 catalogue 7a1b18c5ed1a and the earlier t9_chosen have identical six icon archive digests. UI checks use separate test data, never the owner's answers. No launch or change to the installed game.

## Runs

- 2026-12-25 19:30 `python -B -X utf8 tools/icon_review.py --extract` and 19:33 `python -B -X utf8 tools/icon_review.py --reuse`. Counts cross-checked against the input catalogues and the full item index.
- 2026-12-25 19:36 `node testcases/tools/test_icon_review.cjs`. Chrome tests and a private standalone file session.
- 2026-12-25 19:38 `node tools/icon_review.mjs --no-open` on port 50968, confirmed by reading /decisions and the owner's actual saved answers. No auto-open via Start-Process, the explicit Chrome launch was blocked.
- 2026-12-25 19:43 and 19:56 `python -B -X utf8 tools/public_icon_gallery.py .work/icon_public` with the original and then the updated snapshot. 19:44, 19:46 and 19:57 `node .work/icon_review/public.cjs`, also with the public URL. 19:59 fresh network fetches of both published pages, compared byte for byte, and eight changed image hashes per locale.
- 2026-12-25 19:56 `python -B -X utf8 .work/icon_review/recook.py`, packaging 29 corrected assets using the stock shells and verifying the new top mips and IDs. At 19:57 the revision page on 50969 decoded 29 of 29. This is a separate review stream, with the original numbering preserved.
- 2026-12-25 19:58 `node docs/guide/render.cjs` in the words worktree. Two reader checks via readme_builds.run and readme_mods.run, then PyMuPDF link inspection.

## Checks

Hygiene: A passed. Both archives matched the signed path list. All 1006 paths named by records and five retained entries have individual controls. The 987 distinct encoded pictures share storage only. Removing the last path and duplicating the first each raised ValueError in prepare(), using the extracted captions as the test input. Public output scanned for local addresses, write endpoints and the fields of personal choices. Two published README links verified by GitHub API.

Functional run: B–E passed. All 1011 entries decoded in both locales. Search, zoom, modal navigation, first and last pages, simultaneous display and the 88, 146 and 224 pixel sizes worked. Chrome covered 390, 1280, 1920 and 3840 pixel widths. Repeat votes cleared, undo restored, comments with markup, quotes and Cyrillic survived reload and export. Distinct paths with identical art accepted independent votes. Offline interruption retained the pending change, a server restart persisted it. A stale tab saw a conflict. An incorrect origin, missing ID and invalid vote were rejected. The public pages stored a choice locally across language switches. The PDF has 49 pages with URI links to the Russian and English views on pages 10 and 34.

## Found

- The initial English cover text had an untranslated storage-error message. Translating longest phrases first fixed it before publishing.
- KrinikOblivionIcons was missing in the guide's build rows. Rendering previously failed at render.cjs:235. The asset version now follows the pack. The date comes from the actual art packaging pass. Both readers and the PDF render succeeded.
- Several shields used the original pose instead of the upright pass, and the head of the Akaviri key pointed down. The local revision and static gallery now carry the corrected art. The original owner review stays on the original revision so earlier comments continue to refer to the same pictures.

## Traces

.work/icon_review/{test.txt,public.log,online.log,github_test.log,guide.html}, local HTML files under reports, .work/team047/FROM_CODEX.md. Owner decisions remain local in interviews/decisions/komp050_icon_review.json and komp050_icons_revision_01.json. The latter is created on the first change.

## Verdict

Pass for the browser, public pages and draft PDF links. New game assets await composition and in-game inspection by the coordinator. This did not publish the pack or the release draft.
