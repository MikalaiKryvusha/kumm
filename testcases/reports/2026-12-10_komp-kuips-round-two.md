# KOMP launcher mockups, second KUIPS round

## Work

Verify four new first-install designs for [epic 65](../../plans/65_EPIC_krinik_oblivion_mod_pack.md), the classic and Remastered reference library, and the 24 wallpaper exports. The final mockups use the owner's Digital Art 4K choice for launcher 1.0.0. All four variants share the same game-found state.

## Contour

Windows, KUIPS 1.3.1 build 209, source page in local Playwright Chromium, four 1280 × 720 designs captured at 4×. The final shared raster is a lossless WebP of `KOMP_Wallpaper_1_v1_digitalart_4K_3840x2160.png`, made from the owner's chosen Upscayl master. The button plates and divider are individual transparent WebP assets from an original ImageGen sheet.

## Runs

- 2026-12-10 13:48 +03:00. For the interim sunset mockup, ran `upscayl-bin.exe -i <owner image> -o <working PNG> -m <Upscayl models> -n ultrasharp-4x -z 4 -s 4 -t 256 -f png`. Read the GPU output and the 6688 × 3764 intermediate. The owner later chose the Digital Art wallpaper below.
- 2026-12-10 13:56 +03:00. Ran `node ../KUIPS/bin/kuips.mjs shoot --root ../KrinikOblivionModPack`, then `layout`, `build` and `check`. The archived layer was built and checked explicitly with `--manifest design/flow-map/first-round.json --out design/flow-map-rejected.html`.
- 2026-12-10 13:56 +03:00. Ran `node .work/komp-round2/verify.cjs` and `node .kaif/tools/kaif-voice-lint.mjs check --genre document .work/komp-round2/rendered-copy.txt`. Read the four functional PASS results and the voice check. Inspected both contact sheets and resolved all local image links in the reference index.
- 2026-12-10 13:59–14:01 +03:00. Copied and hash-checked all eight user Upscayl masters. Ran `magick <master> -filter Lanczos -resize '<size>^' -gravity center -extent <size> -strip <export>` and `magick identify -format '%wx%h' <export>` for 24 exports. Encoded the chosen 4K PNG with `magick <png> -define webp:lossless=true -quality 100 <webp>`. `magick compare -metric AE <png> <webp> null:` returned zero differing pixels.
- 2026-12-10 14:01 +03:00. Re-ran KUIPS `shoot`, `build`, and `check`, then `node .work/komp-round2/verify.cjs` with the selected background. Read four rendered-frame paths, zero defects and warnings, and four functional PASS lines. Inspected the new four-frame montage.

## Checks

Hygiene: `node --check ../KrinikOblivionModPack/design/round-two.js` passed. Rendered copy had zero voice-lint hits after independent language review. All eight indexed reference images and the contact sheet exist. There are eight exact source copies and 24 exports with the dimensions specified in their file names.

Functional run: Chromium opened the local page in a 1440 × 900 viewport. All four alternatives fit their article bounds. The setup button allowed switching pack, text language and sample voice, and confirmed the expected values. Inline pack selections also updated the summary on Chronicle and Imperial Seal. Mods, updates, report and folder buttons opened their preview dialogs in each mockup. No browser errors or failed requests.

KUIPS captured four frames and checked both active and archived sheets. The finished mockups were compared at the same scale. The full scene stays visible and the primary action remains distinct in each frame.

## Found

- Captures in a shared output directory caused four unused-frame warnings. Assigned the active sheet its own output directory and re-ran both checks. No outstanding KUIPS defects or warnings.
- Early copy described interactive choices as though they were available on the delivered game launcher. Reworded the page note and setup dialogs to describe the mockups. The four browser cases then passed again.

## Traces

`../KrinikOblivionModPack/design/flow-map.html` and `design/flow-map-rejected.html` are the local KUIPS sheets. The active captures are in `design/flow-map/screens-round-two/`. `.work/komp-round2/` holds the browser driver, rendered copy and the launcher contact sheet. `../OblivionRemastered/_references/launcher-ui/INDEX.md` lists the reference screens and their sources.

## Verdict

Pass for the four mockups, the two sheets and the local reference library. The second round is ready for the owner's visual review.
