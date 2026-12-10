# KOMP Imperial Stronghold and About

## Work

Verify the selected Stronghold direction and its About modal under [epic 65](../../plans/65_EPIC_krinik_oblivion_mod_pack.md). Use Conan's placement for versions and actions, preserve the selected 4K splash and display both full HTTPS addresses in About.

## Contour

Windows, KUIPS 1.3.1 build 209, Chromium at 1280 × 720, source mockup with `?screen=stronghold`. Launcher version 1.0.0 is the owner's number. Pack version 0.1.0 is an example and is identified as such in the KUIPS sheet and accessible text.

## Runs

- 2026-12-10 14:09 +03:00. Cropped the two generated components with `magick <sheet> -crop <bounds> +repage <crop>`. Enlarged each using `upscayl-bin.exe -i <crop> -o <sharp> -m <models> -n ultrasharp-4x -z 4 -s 4`. Restored the alpha masks in WebP and read both ranges with `magick <webp> -alpha extract -format '%[fx:minima] %[fx:maxima]' info:`.
- 2026-12-10 14:13 +03:00. Re-ran `node .work/komp-stronghold/verify.cjs`, `node .work/komp-round2/verify.cjs` and `node .kaif/tools/kaif-voice-lint.mjs check --genre document .work/komp-stronghold/rendered-copy.txt` after implementing the final positions and visible addresses.
- 2026-12-10 14:14 +03:00. Re-ran `kuips shoot`, `kuips build` and `kuips check` with `--manifest design/flow-map/stronghold.json` and `--out design/flow-map-stronghold.html` for the focused sheet. In the comparison sheet, captured only the changed Stronghold frame and rebuilt the sheet.

## Checks

Hygiene: `node --check ../KrinikOblivionModPack/design/round-two.js` passed. Rendered copy yielded zero voice-lint hits. Both asset files had transparent and opaque pixels. The public email is listed in the published Conan README. Both GitHub destinations were verified on GitHub.

Functional run: Chromium observed the pack number below the title, launcher number in the upper right, About in the lower left and install in the lower right. Clicking About opened the textured modal with all three clickable addresses. The two GitHub link names exactly matched their full HTTPS destinations and the contact region did not overflow. Escape and Close dismissed the dialog and restored focus. The Mods dialog retained its normal appearance. The four earlier scenarios also passed.

## Found

- Nikolai rejected grouping versions and About in an extra lower-right strip. Repositioned them to match the Conan layout.
- The first modal showed abbreviated GitHub labels. Expanded the visible text to the two full HTTPS addresses and placed each on its own line.
- No remaining failures were observed in the tested scope.

## Traces

`../KrinikOblivionModPack/design/flow-map-stronghold.html` contains the home and About states and their link. `design/flow-map/screens-stronghold/` contains the two actual browser captures. `.work/komp-stronghold/` holds the browser driver, rendered copy and paired frame preview.

## Verdict

Pass for the selected layout and About interaction. The release pack number remains open.
