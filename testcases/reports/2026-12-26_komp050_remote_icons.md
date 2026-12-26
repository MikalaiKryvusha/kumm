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
