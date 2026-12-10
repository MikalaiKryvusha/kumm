# KOMP read-only Windows executable

## Work

Verify [plan 67](../../plans/67_epic65_phase1_komp_launcher_development_entry.md) against the [native case set](../TC_komp_launcher_readonly.md). Run automatic search, game fingerprinting, the installation choices and the two removal destinations. Verify the selected layout and its contacts in the actual Windows shell.

## Contour

KOMP `0.1.0` probe, `net10.0-windows` x64 Windows Forms and WebView2 SDK 1.0.4370.26, installed runtime 158.0.4370.61. Synthetic game fixtures in a new `.work/komp-native/` directory, a Steam library map with an unfinished game entry, local CDP only in stand mode. One pass ran per-monitor aware at 288 DPI, one in the Windows DPI-unaware test configuration at 96 DPI.

## Runs

- 2026-12-10 15:21 +03:00. Ran `dotnet build ../KrinikOblivionModPack/launcher/Komp.Launcher.csproj --no-restore -v:q` (0 warnings and 0 errors), then `node testcases/tools/komp-native-stand.cjs`. Native window 1280 × 720, runtime startup 428 ms. Driver results are in `run-UghDAz`.
- 2026-12-10 15:21 +03:00. Set `KOMP_STAND_DPI_UNAWARE=1` and `KOMP_STAND_MULTI=1` and re-ran `node testcases/tools/komp-native-stand.cjs`. Native window 1280 × 720, runtime startup 410 ms. Driver results are in `run-tyLUJv`.
- 2026-12-10 15:22 +03:00. Observed the native `CapturePreviewAsync` screenshots at actual viewport size and enlarged chrome/dialog crops. Rechecked the sole selected KUIPS sheet with `kuips check --manifest design/flow-map/stronghold.json --out design/flow-map-stronghold.html`.

- 2026-12-10 15:46–15:47 +03:00. Closure re-run: zero-warning Windows build, native stand passed at 288 DPI (`run-ww3CV4`) and at 96 DPI (`run-i92fSj`), unchanged fixtures, Ivory preview pass, and one KUIPS sheet with zero defects. Both hosts had a 1280 × 720 client. WebView2 reported a 1281 × 720 raster at 288 DPI and 1280 × 720 at 96 DPI. KUMM syntax checks, all four pure-core suites and the npm package inventory also passed.

## Checks

Hygiene: build has zero warnings/errors. The sole registered KOMP KUIPS sheet has five frames and zero defects. The current installed binary was fingerprinted read-only and its empty version resources and Deluxe plugin were observed. Its fingerprint is preserved privately for reconciliation.

Functional run: CDP drove the native WebView2 buttons. The probe found a complete Steam copy, excluded an unfinished one, and offered a choice between two valid-structure copies in the second run. Explicit folder actions handled invalid, unsupported, cancelled and recognized selections. Four profile and language choices produced independent expected plans. Configuring Fixed/EN from Full/RU honored EN. Removing Full to Fixed preserved RU. Full → Clean and Fixed → Clean restored the original assets in the plan. Occupied destinations, missing originals and damaged installation records blocked unsafe plans. Both runs compared all fixture file hashes and directories with their original inventory and found zero differences. An absent runtime was diagnosed in the local stand and the process exited.

## Found

- The independent review found a stand-output hole via automatic discovery, mixed configure/remove language handling, malformed journals, and misleading plans for occupied or missing stock destinations. Tests in both final passes covered the corrected behavior.
- A CDP snapshot did not represent the host raster at scaled Windows DPI. The host-native WebView2 capture proved the actual viewport and was used for the visual review.
- The runtime and game fingerprint were proved with synthetic planning catalogs. The December executable is evidence for the baseline, and its supported edition and manifest are still gated by plan 66.

## Traces

`.work/komp-native/run-UghDAz/` and `.work/komp-native/run-tyLUJv/` contain the fixture trees, exit diagnostics, `result.json` and native PNGs in `runtime/`. `.work/komp-native/native-review.webp` is the frame comparison. `observed-game.json` is the local read-only fingerprint evidence. The driver is `testcases/tools/komp-native-stand.cjs`.

## Verdict

Pass for the read-only engineering preview. The next implementation gate is the approved baseline and file-application stand.
