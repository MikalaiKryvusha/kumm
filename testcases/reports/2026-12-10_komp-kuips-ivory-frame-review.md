# KOMP Ivory close-up visual review

## Work

Correct the window corner, modal ornament, secondary button frame and close icon criticised by Nikolai. Compare the re-rendered controls with the chosen Ivory reference and verify the existing installation and update flows.

## Contour

Chromium at 1280 × 720, device scale 3 for close-ups, KUIPS 1.3.1 build 209 at 4× for the sheet. The approved 4K splash and existing installation fixtures are used by the mockups. Five new transparent UI assets were processed with Upscayl UltraSharp 4× and their alpha-masked edges retained.

## Runs

- 2026-12-10 14:40 +03:00. Ran `node .work/komp-ivory-polish/capture.cjs .work/komp-ivory-polish/before` and compared the native corner and edges with `02_ivory-inlay.png`.
- 2026-12-10 14:42 +03:00. Cropped both ImageGen sheets, ran `upscayl-bin.exe -i <crop> -o <sharp> -m <models> -n ultrasharp-4x -z 4 -s 4`, restored the alpha masks, and measured the output dimensions and alpha ranges.
- 2026-12-10 14:43 +03:00. Ran `node .work/komp-ivory-polish/capture.cjs .work/komp-ivory-polish/after` and `node .work/komp-ivory/verify.cjs`. Also ran `node .work/komp-round2/verify.cjs` after the visual changes. Read the resulting crops and case verdicts.
- 2026-12-10 14:44 +03:00. Ran KUIPS `shoot`, `build` and `check` for the focused sheet and recaptured the Stronghold frame on the comparison sheet.

## Checks

Hygiene: `node --check ../KrinikOblivionModPack/design/round-two.js` passed. Each new WebP has transparency from zero through fully opaque.

Functional run: Chromium opened the four Stronghold states and exercised install selection, About, Setup and the two update notices. Three comparison previews retained their flows. At 3×, the chosen corner and revised render were inspected alongside both modal close buttons, the ivory panel corners, the primary install action, About and Setup. An independent visual review inspected the final browser crops and found the straight edge, aligned icons and intact corner details.

## Found

- The previous ivory window stretched part of the button's corner ornament into a rail. A dedicated panel now has fixed corners and uniformly straight rails.
- Reusing a stretched small plaque and a text chevron produced flat chrome and a low arrow. The new complete skins are rendered in their own proportions, with centred CSS glyphs. The same close skin appears in both dialogs.
- The previous dark About skin had a visibly jagged border. Replaced it with a cutout drawn at its own four-to-one ratio.

## Traces

`.work/komp-ivory-polish/before/`, `.work/komp-ivory-polish/after/` and `.work/komp-ivory-polish/visual-review.webp` hold browser close-ups and the comparison. The KUIPS output is `../KrinikOblivionModPack/design/flow-map-stronghold.html`.

## Verdict

Pass on the specific visual defects and the unchanged prototype interactions. The owner's visual acceptance remains open.
