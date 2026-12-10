# KOMP launcher mockups in KUIPS

## Work

Check the four visual directions requested on 2026-12-10 under [epic 65](../../plans/65_EPIC_krinik_oblivion_mod_pack.md). Each direction shows the same first-install state. Verify pack, language and voice selection, preview confirmation, navigation and KUIPS registration.

## Contour

Windows, local `KrinikOblivionModPack` checkout, KUIPS 1.3.1 build 209, local Playwright Chromium at 1280 × 900. Each 1120 × 700 prototype is captured by KUIPS at 4×. The stand uses preview options for the two Russian voice variants.

## Runs

- 2026-12-10 13:19 +03:00. With the KOMP checkout as `--root`, ran `node ../KUIPS/bin/kuips.mjs shoot --root ../KrinikOblivionModPack`, then `layout`, `build` and `check` with that root. Read the capture count, sheet path and zero defects.
- 2026-12-10 13:20 +03:00. Ran `node .work/komp-inspection/verify.cjs` and `node .kaif/tools/kaif-voice-lint.mjs check --genre document .work/komp-inspection/rendered-copy.txt`. Read all four PASS lines and the rendered-copy verdict.
- 2026-12-10 13:20 +03:00. Read the KUIPS project registry and visually inspected the montage of the four regenerated frames at the same scale.

## Checks

Hygiene: `node --check ../KrinikOblivionModPack/design/mockups.js` passed. Voice lint returned zero hits on rendered text; an independent semantic pass preceded final revisions.

Functional run: Chromium opened the local prototype page and exercised every variant. All four started with the full pack selected. Switching to Fixed Vanila, English text and the second sample Russian voice produced those three values in the confirmation dialog. Mods, Updates, Report and Change folder each opened a preview dialog and Escape dismissed it. No article form overflow, browser errors or HTTP requests were observed.

KUIPS captured four frames, laid them out in two rows, built a self-contained HTML sheet and checked it with zero defects. Exactly one registry entry for the pack checkout references the sheet. All frames showed a legible setup panel, definite selection and unobstructed primary action.

## Found

- Early review found ambiguous sample voice labels and copy that read like a live installer. Revised the labels and added the preview note on the source page.
- Two early harness attempts matched both radio labels or targeted a span covered by its own radio. Corrected the locators and ran the same assertions. No remaining failures in the tested scope.

## Traces

`../KrinikOblivionModPack/design/flow-map.html` is the built sheet; `design/flow-map/screens/` beside it has the four generated frames. `.work/komp-inspection/` contains the browser driver, rendered copy and contact sheet.

## Verdict

Pass for the preview controls and KUIPS registration. On 2026-12-10 Nikolai declined all four visual directions because they do not match Oblivion Remastered.
