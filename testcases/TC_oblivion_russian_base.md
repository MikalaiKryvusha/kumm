# Test cases — Oblivion Remastered Russian base

**Created:** 2026-12-07 · **Under test:** manual loader, patch, text, and voice installation
**Version/build:** [NOT-TESTED] exact runtime not readable from the executable resource
**Test basis:** owner task; researches/oblivion/63_oblivion_russian_base.md; MagicLoader, UE4SS, OBSE64, UORP, and localization installation docs

## 1. Goal vector

Achieve a playable Russian-language vanilla baseline that launches with the selected loader and community patch stack. Maintain a reversible install. Avoid unrelated gameplay, visual, UI, and performance mods.

## 2. Requirements under test

| ID | Requirement | Fit criterion |
|---|---|---|
| R1 | The game shall reach the main menu through the documented MagicLoader launch path. | The game main menu is visible and the startup cycle ends without a fatal error. |
| R2 | UE4SS, OBSE64, and MagicLoader shall report initialization. | Each installed component has an observed version/start line in its log; no fatal startup error is present. |
| R3 | UORP and its Deluxe/Russian support shall be active in the manual plugin order. | Plugins.txt contains the required names after the official Altar plugins and the game reaches the menu. |
| R4 | The game shall display the Segnetofaza Russian text. | The language menu offers Russian and the main menu is visibly Russian after selection. |
| R5 | The selected voice package shall play Russian audio. | A voiced line from the opening sequence is heard in Russian; the watched capture records the line. |
| R6 | The baseline shall exclude gameplay mods and OblivionPerfFix. | The target tree inventory contains only the phase 1 package allowlist; no performance-fix payload is present. |
| R7 | A new game shall reach the first controllable scene with the phase 1 stack enabled. | The first gameplay scene appears and accepts player input. |
| R8 | The player shall respond to movement in the first controllable scene. | A movement input changes the player's observed position; no crash or input lock occurs. |

## 3. Stand and dimensions

Initial stand: the owner-provided Deluxe installation, official plugin list, no ~mods folder, and no UE4SS, OBSE64, or MagicLoader directories. Record the observed game runtime from the first supported loader log; do not infer it from filesystem timestamps.

Test dimensions: MagicLoader launch versus direct-launch control; plugin order with and without the selected patch entries; Russian language selection; one Russian voiced line; entry into controllable gameplay; presence of only approved phase 1 files; before/after hashes for replaced voice files and Plugins.txt.

Preserve all existing user saves and settings. If the opening sequence creates a save, record it as test data and remove only that test-created file after confirming it did not replace an existing save.

## 4. Cases

Run the positive smoke before the control and boundary rows.

| ID | Case | Expected observation | Status |
|---|---|---|---|
| S1 | Launch with MagicLoader.exe after the first cook. | Main menu appears; MagicLoader log has the run; no fatal dialog. | — |
| L1 | Read MagicLoader, UE4SS, and OBSE64 logs from the same run. | Each installed loader shows initialization and its version; no fatal startup error. | — |
| P1 | Read Plugins.txt and the MagicLoader/UORP log entries. | UORP, UORP Deluxe, UORP-RU, and All Original Voices Deluxe follow the official Altar plugins in the documented order; UORP does not report a runtime mismatch. | — |
| T1 | Select Russian in the game settings and return to the main menu. | The language setting is Russian and the main-menu text is displayed in Russian. | — |
| A1 | Start a new game and listen to the first voiced conversation. | The selected voice package plays a Russian line; note any silent, English, or skipped line. | — |
| G1 | Start a new game and continue to the first controllable scene. | The game reaches active gameplay and accepts player input; the watched capture shows the scene. | — |
| G2 | Move the player once through an open path in the first controllable scene. | The player's position changes in response; no crash or input lock occurs. | — |
| C1 | Back up Plugins.txt, temporarily remove the MagicLoader wrapper from the launch path, and start the direct game executable. | The game can start, but the MagicLoader log does not record a new run; restore the wrapper and the original plugin list afterward. | — |
| B1 | Inspect the installed file inventory and the performance-fix sentinels. | Only the phase 1 allowlist is present; no OblivionPerfFix payload or benchmark kit is in the game root. | — |
| N1 | Exit without saving over a pre-existing user save. | Existing save names and hashes are unchanged. | — |

## 5. Traces and run report

The watched game-window clip and logs stay in the local ignored Oblivion work folder. The date-first report will be written to testcases/reports/<run-date>_oblivion_russian_base.md after execution.
