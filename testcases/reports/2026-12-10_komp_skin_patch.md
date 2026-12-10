# Test run report — KOMP selected skin patch

## Work

[Cases P1–P3](../TC_oblivion_face_mod_comparison.md#selected-face-and-body-patch) verify the selected Realistic 1.0 body textures and the complete Young 1.4 face archive. [Plan 66](../../plans/66_epic65_phase1_baseline_and_catalog.md#skin-and-face-compatibility-patch) records the owner's selection and deferred editor comparison.

## Contour

REAL WORLD: accumulated — existing partial Oblivion build, installed mods and player settings. Data and machine — owner's main Windows account. Path — existing OBSE launcher through the Russian main menu.

## Runs

| # | Moment | Command or action | Observed result |
|---|---|---|---|
| 1 | 2026-12-10 ≈18:44 +03:00 | `retoc to-legacy --no-shaders` on the stock body materials of Imperials, Bretons, Dunmer and Nords | Both `T_Mehrunes_Chest_DN` and `T_Mehrunes_Leg_DN_01` are referenced by the sampled humanoid body materials. |
| 2 | 2026-12-10 ≈18:47 +03:00 | `python tools/build-oblivion-skin-patch.py <retoc> <game Paks> <Realistic.utoc> <Young.utoc> <new output dir>` | Two body packages retain their original four chunk hashes. Young's three files match the upstream digests. Both containers pass `retoc verify`. Repeated builds produced identical SHA-256 for all six files. Changed input, an existing output directory and a missing body `.pak` were rejected. Renamed source files preserved the six expected output names. |
| 3 | 2026-12-10 ≈18:48 +03:00 | `retoc list --hash --path` over the two candidates and the installed mod containers, then copied the six files into `Paks/~mods/KOMP_SKIN_PATCH` | 64 candidate asset paths and 66 chunk IDs had zero overlaps with 20 installed mod containers. All installed files matched the built files. |
| 4 | 2026-12-10 18:48–18:50 +03:00 | `.work/komp_catalog/face_window.ps1 Launch`, four-second game-window capture, then `Stop` | Russian main menu observed. Exclusive reads of both selected `.ucas` files worked before launch, returned Windows sharing violation 32 while the game was at the menu, and worked after graceful exit. Machine lock released. |

## Checks

Functional run: the existing OBSE launcher reached the Russian main menu with both container data files in use. The matching menu frame from the four-second capture was read. The selected files remain in the local working build.

Hygiene: source SHA-256 checks, exact output inventory, original body chunk identity, unchanged Young archive, repeated build and conflict scan all passed. The fixture changed a source digest and omitted the generated body `.pak` in separate negative runs.

## Found

- The maps use creature package names. References from the stock humanoid bodies confirmed that the body-only selection affects humanoid skin assets.
- UE4SS reported that Rabbit's Real Lights and Landscapes passed three arguments to `ExecuteConsoleCommand`, which expected four. The menu still opened. This run establishes a startup observation for that script and does not isolate its behavior in a lit scene.

## Traces

- Build: `.work/komp_catalog/selected_skin_pair/`.
- Clip: `.work/komp_catalog/face_frames/selected_skin_menu.mp4`. Readback: `selected_skin_menu_frame.webp`.
- Archive identities: [previous comparison report](2026-12-10_komp_face_comparison_partial.md#traces).

## Verdict

Pass for P1–P3. Appearance checks remain in the owner's larger playtest batch.
