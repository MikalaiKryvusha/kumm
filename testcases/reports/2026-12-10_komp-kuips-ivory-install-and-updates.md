# KOMP Ivory installation and update notices

## Work

Verify the selected Ivory direction under [epic 65](../../plans/65_EPIC_krinik_oblivion_mod_pack.md). The first-install button opens the language and profile dialog. Setup belongs to an installed profile. Available version notices occupy the left area beneath the logo.

## Contour

Windows, Chromium at 1280 × 720, KUIPS 1.3.1 build 209 at 4×. The Stronghold single-screen source uses prepared first-install, launcher-update, installed and installed-updates states. The Conan comparison comes from `KrinikConanLauncher.cs` and `KrinikConanWidgets.cs` in the local Conan launcher source.

## Runs

- 2026-12-10 14:29 +03:00. Cropped the original ImageGen sheet, ran `upscayl-bin.exe -i <crop> -o <sharp> -m <models> -n ultrasharp-4x -z 4 -s 4`, restored the alpha masks, and measured the final assets with `magick identify` and alpha extrema.
- 2026-12-10 14:34 +03:00. Ran `node .work/komp-ivory/verify.cjs`, `node .work/komp-round2/verify.cjs`, and `node .kaif/tools/kaif-voice-lint.mjs check --genre document .work/komp-ivory/rendered-copy.txt`. Read four selected-design cases and the three comparison regression cases.
- 2026-12-10 14:34–14:35 +03:00. Ran `kuips shoot`, `layout`, `build`, and `check` for `design/flow-map/stronghold.json` and `design/flow-map-stronghold.html`. Captured five frames across first-install, About, and update scenarios.

## Checks

Hygiene: `node --check ../KrinikOblivionModPack/design/round-two.js` passed. Rendered copy had zero voice-lint hits after independent review. The ivory and bronze WebP files each keep fully transparent and fully opaque pixels.

Functional run: Chromium opened first install with the lower-right action and an empty notice area. The action opened a two-language, two-profile dialog and the preview showed the selected profile and language. Before installation only the launcher update fixture could produce a notice. An installed pack with no update fixture showed Setup above Play and an empty notice area. With both updates, the pack action appeared above the launcher action under the logo. The About links stayed visible in full. Three comparison previews retained their behaviors.

## Found

- A fixed top coordinate positioned an update notice slightly inside the title's last row. Moved title and notices into the same flow and asserted the actual bounding boxes on both update cases.
- The browser driver initially navigated away before a newly opened dialog finished painting its textures. Capturing the two dialogs before navigating kept the resource check effective.

## Traces

`../KrinikOblivionModPack/design/flow-map-stronghold.html` holds the focused KUIPS sheet. `design/flow-map/screens-stronghold/` beside it holds the five frames. The browser driver, rendered copy and visual comparison are in `.work/komp-ivory/`. The Conan source links and asset prompt are in the design references.

## Verdict

Pass for the prototype's installation and notification scenarios. The real feed and installation are implementation-phase work.
