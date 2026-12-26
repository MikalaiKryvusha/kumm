# Full artwork review over Tailscale Serve

## Work

[Owner request](../../plans/komp050_icons.md). Resume two private review pages without losing decisions. [Browser cases](../TC_komp050_icon_review.md).

## Contour

Windows, Node 24, Chrome mobile emulation at 390 × 844. RemoteLLM remains on its original port. Tailscale Serve proxies each review to its own loopback listener. No public sharing.

## Runs

- 2026-12-26 12:45 Minsk · `tailscale serve status`. For (i, port) = (5, 50974), (6, 50975), from KUMM, if the listener is absent start `node tools/icon_review.mjs --html reports/KrinikOblivionIcons_<i>.html --out interviews/decisions/KrinikOblivionIcons_<i>.json --port <port> --no-open --tailnet` in a hidden window. Confirm the local decisions endpoint. For an unused HTTPS port run `tailscale serve --bg --https=<port> http://127.0.0.1:<port>`. Never run a second writer on the same decisions.
- 12:46 · Read / and /decisions via both HTTPS URLs. Sent an empty JSON object from the matching origin to /decision, which failed validation with HTTP 400. No owner decision used for a test write.
- 12:49–12:50 · `node testcases/tools/test_icon_review.cjs` with isolated files. In Chrome open each live HTTPS page, select the undecided filter and all entries per page, decode each article image and compare the viewport width with the document.

## Checks

Hygiene: local tests covered 1,011 icons, undo, conflict, failed writes, reload, restart and export.

Functional run: HTTPS 200 on both pages. Owner files at startup contained 24 of 267 and 2 of 3 decisions. The filtered lists rendered 243 and 1 cards. All 1,137 and 5 remaining images decoded. Both widths matched at 390. No direct observation of the phone.

## Found

- The first start refused the owner because numeric ID conversion lost precision. Reading the exact token fixed the match. The local device account is resolved once at startup and never written to the project.

## Traces

`.work/crash311/icons5.log` and `icons6.log`. Owner data remains in the original decision files. The HTTPS listeners can be removed separately with `tailscale serve --https=<port> off` when review ends.

## Verdict

Pass on the owner's computer through both private URLs. Phone access requires Tailscale under the same account.

## Slow connections, 13:02–13:09 Minsk

The original HTTPS body held the same embedded images as the offline file. HTML lazy image decoding alone still required a 46,516,185 byte download. For HTTP, serve the current template with inventory metadata and a catalogue-specific URL per item. One IntersectionObserver tracks the viewport and a 240 px lookahead. One worker loads all distinct variants of one item before taking the next visible item in display order. Offline snapshots still include their own artwork.

- 13:05 · Chrome with delayed artwork responses on a disposable copy of page 5. The second request failed deliberately. The first card accepted a decision, the third loaded, manual retry succeeded and a search fetched the final item directly. The initial search by count found no item because numbers are original IDs. Used the last actual ID. The detail view had three 512 px pictures and reload restored the decision.
- 13:06 · Replaced both loopback servers with the new version. Both decision file hashes were unchanged. Page 6 now has all three decisions.
- 13:07 · Cold Chrome mobile emulation at 390 × 844 via HTTPS. CDP `Network.emulateNetworkConditions` with 64,000 B/s down, 32,000 B/s up, latency 200 ms. Page 5 sent 43,242 compressed bytes, cards at 2.84 s and first decoded art at 4.46 s. Page 6 sent 17,684 bytes and first art at 4.42 s. Both requested 0 then 1 with a peak of one simultaneous transfer. After filtering and skipping down the list, page 5 fetched 30, 31, 32 without fetching 2–29.
- 13:08 · `node testcases/tools/test_icon_review.cjs` passed. Browser exercises lazy loading, failure, retry, zoom, state, search and offline mode. A separate direct check decoded the 1,011 bundles. The real owner's decision files were untouched by that check.
