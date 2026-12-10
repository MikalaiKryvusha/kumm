# Test run report — KOMP charge x2 compatibility patch

## Work

Apply the owner-approved charge change in [plan 66](../../plans/66_epic65_phase1_baseline_and_catalog.md#skin-and-face-compatibility-patch). Use the two selected source plugins to identify weapons, and preserve the winning fields in the current game stack.

## Contour

REAL WORLD: accumulated — main Windows profile, the current game and both prepared texture batches. The active records include AltarESPMain, official add-ons, UORP and the existing Bashed Patch. Launch through the normal OBSE shortcut path.

## Runs

| # | Moment | Command or action | Observed result |
|---|---|---|---|
| 1 | 2026-12-10 19:45 +03:00 | `python tools/build-oblivion-charge-patch.py <Data> <new work directory>/KOMP_ChargeX2.esp <EnchantedX2.esp> <Staffedx2.esp>` | 999 selected weapons were resolved. The patch changes 998. The charge of `DLC06WeapTest` was already 65,535 and its record is omitted. |
| 2 | 2026-12-10 19:46 +03:00 | Independently parse the output and exercise source exclusion, group boundaries, reference mapping, clamping and output protection | Correct record and group counts, five masters and matching non-charge fields. Malformed groups and writes inside the game root were refused. |
| 3 | 2026-12-10 19:47 +03:00 | Install the generated plugin and start the existing game through OBSE | The installed SHA-256 matched the builder output. The previous plugin order was preserved. MSPR reported `2A Bashed Patch, 0.esp, 2B KOMP_ChargeX2.esp`. The Russian title screen appeared in the four-second clip. |

## Checks

Functional run: the real game reached the title screen with the generated plugin in the engine's load order. Read the captured title screen and the MSPR load order. The effect on an equipped item is a gameplay check for the owner review slice.

Hygiene: 139 original x2 overrides overlap UORP. Seventeen raw x2 charge values differ from doubling the current winning records. The generator uses the effective records and updates only `ANAM`, remapping FormIDs for existing references into its master table. The two original x2 plugins remain inactive. Earlier effective fields, flags and revisions survive normalization and readback.

## Found

- The pre-fix builder accepted an output sibling under the game installation. The tested game-root guard now rejects it.
- The input parser previously accepted an orphan weapon or a group with an invalid extent. Both fixtures are now rejected.
- The real output has the required empty `CNAM` author field and retains the same verified weapon group.

## Traces

- Generator: `tools/build-oblivion-charge-patch.py`.
- Installed patch SHA-256: `a6a9ad458470906b7948df3495f4ea76ac22da735482d4064e36725c10eee3e0`.
- `Plugins.txt` backup: `.work/komp_catalog/charge_x2_plugins_before.txt`.
- Clip: `.work/komp_catalog/face_frames/charge_x2_menu.mp4`. Readback: `charge_x2_menu_frame.webp`.

## Verdict

Pass for generated data, placement and startup. In-game charge usage remains to verify.
