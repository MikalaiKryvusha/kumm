# Test cases — KOMP face mod comparison

**Created:** 2026-12-10 · **Basis:** [interview #050](../interviews/interview_050_komp_face_textures.md) and the owner clarification at 17:44 +03:00 in [plan 66](../plans/66_epic65_phase1_baseline_and_catalog.md#first-engineering-passes-after-the-answers).

## Goal

Compare the effect of Realistic High Quality Skin, Young Textures Revamped and Smooth Beautiful Faces on actual faces rendered by the game. A screenshot counts when its race, body, age and enabled mod are known. Compare frames of the same preset, zoom, angle and lighting.

## Stand

Use the owner's main Windows account and existing partial build. Keep all existing pack files intact and use clearly named local test saves if needed. The control keeps the existing pack and leaves the candidate texture paks absent. Put the candidate files only in the comparison directory `Paks/~mods/KOMP_FACE_CASE`, then restore the empty control state. Use exact upstream archive versions and keep one candidate active per run. Inspect `retoc` container lists or archive content, record installed files and verify differences before launching each variant. Close the prior process before switching variants.

| Axis | Planned coverage |
|---|---|
| Variant | Control, Realistic, Young, Smooth. Optionally compare Realistic + Smooth after identifying common texture paths. |
| Race | Imperial, Dark Elf and one beast race as the coverage control. |
| Body type | Both game body types for every sampled race. |
| Age | Young and old ends of the age slider for every combination. Record any preset differences explicitly. |
| Capture | Full character-creator screen saved as evidence and consistent face crops in WebP for HTML. |

## Cases

| ID | Action and result to read | Status |
|---|---|---|
| F1 | Start the existing partial build from the main Windows account. Read its build and character creator. Confirm the executable path and preserve pre-existing saves. | [NOT-TESTED] |
| F2 | With candidate archives absent, capture all 12 race/body/age combinations and read distinct facial changes between the age endpoints. | [NOT-TESTED] |
| F3 | Repeat F2 with the pinned Realistic archive active on the copy. Read the capture set and exact installed files. | [NOT-TESTED] |
| F4 | Repeat F2 with only the pinned Young archive active. Read the young and old endpoints and compare the beast control. | [NOT-TESTED] |
| F5 | Repeat F2 with only the pinned Smooth archive active. Read both body types and inspect the same race and age samples. | [NOT-TESTED] |
| F6 | Open the comparison page, select each race/body/age, and read the matched variants. The complete planned matrix has 48 observations across four variants. Name any missing or unmatched capture in the page and report. | [NOT-TESTED] |

## Controls

- Start the same copy without each candidate and confirm its files and texture changes are absent from the capture control.
- At fixed variant, select a different race or age and confirm the corresponding rendered face changes.

## Verdict

Pending the actual game and matching screenshot runs.

## Selected face and body patch

The owner selected all Young 1.4 face textures and the body aspect of Realistic 1.0 in [plan 66](../plans/66_epic65_phase1_baseline_and_catalog.md#skin-and-face-compatibility-patch). The editor and screenshot matrix are deferred.

| ID | Action and result to read | Status |
|---|---|---|
| P1 | Build from the pinned inputs. Confirm the two Realistic body packages and their four original chunk hashes. Confirm the complete Young container set by SHA-256 and reject changed source files. | Pass · [run report](reports/2026-12-10_komp_skin_patch.md) |
| P2 | Install the two container sets in one new managed mod directory on the existing stand. Confirm six exact files, unique mount names and no overlap with installed mod texture paths. | Pass · [run report](reports/2026-12-10_komp_skin_patch.md) |
| P3 | Start the existing build through OBSE and reach the main menu. Read available mount evidence and close the game. Keep appearance verification pending. | Pass · [run report](reports/2026-12-10_komp_skin_patch.md) |
