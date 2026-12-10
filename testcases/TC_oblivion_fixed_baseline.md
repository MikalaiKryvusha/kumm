# Test cases — first KOMP fixed baseline and Russian text

**Created:** 2026-12-10 · **Under test:** fixed baseline on an isolated clean Oblivion Remastered copy · **Build:** capture exact executable SHA-256, runtime and edition before the run.
**Test basis:** [phase 1](../plans/66_epic65_phase1_baseline_and_catalog.md), [baseline inputs](../games/OblivionRemastered/PACK_BASELINE.md) and [interview #043, Q1](../interviews/interview_043_komp_npc_voices.md).

## Goal and required observations

Prove that the first Russian text profile starts from verified game files, reaches control and retains its saved game and language after a restart. Record the exact source archives, file inventory, loader order and unchanged stock voice archives. Obtain an isolated clean source and run under a separate save and config state before modifying the stand.

| Requirement | Observation |
|---|---|
| The exact edition and game build shall be identified before installation. | Record the shipping executable hash, official plugins and clean load order. Compare them with the planned component versions. |
| The first Russian profile shall provide Russian menus and subtitles while preserving the original voice files. | Read a new game's menu and a spoken subtitled scene. Hash the original voice files before installation, after installation and after removal. |
| The game shall save and load after a restart. | Move the player, make a manual save, exit the process, restart and load the save. Read the loader logs from both runs. |
| A repeated installation shall produce a reproducible file set. | Compare the managed path inventory, hashes and active plugin order across two clean applications. Explain any expected generated change. |

## Coverage

| Dimension | Cases in this run |
|---|---|
| Edition and build | Exercise each verified clean-build and edition combination individually. No result extends to an untested build. |
| Language | English control and Russian text with stock voices. The later voice update has its own cases for selected voice archives. |
| State transitions | Clean → installed → restart and load → clean again. Separate positive and negative controls. |
| Other systems | Later full-pack checks cover roads, weather, map markers, mission scripts, locomotion and HUD. The first fixed run checks the neighboring title/menu path and original dialogue playback. |

## Cases

| ID | Action and result to read | Technique | Status |
|---|---|---|---|
| B1 | On a fresh stand, record shipping executable SHA-256, runtime and edition, official plugin order and hashes of existing voice files. Retain the ownership inventory outside the game directory. | Known clean control | [NOT-TESTED] |
| B2 | After applying the approved fixed base, start a new game and move a controllable character. Read start and activation logs for the included loaders. | Positive smoke | [NOT-TESTED] |
| B3 | Install the same approved set with Russian text. Read menu and dialogue subtitles. Confirm the voices are heard and three stock BSA hashes match B1 wherever present on the measured edition. No voice patch or voice component shall appear in the applied manifest. | Language and file contract | [NOT-TESTED] |
| B4 | Save, confirm the game process ends, start again, load the same save and move. Read the startup logs and verify the chosen text language remains active. | Restart transition | [NOT-TESTED] |
| B5 | Start from the isolated clean state again and apply the same selection. Compare managed file hashes and plugin order with B2/B3 and record exact archive IDs and hashes. | Reproducibility | [NOT-TESTED] |
| B6 | Remove the baseline from the stand. Compare managed installation and stock voice hashes to B1. Read the remaining save inventory and confirm the launcher can recognize the recovered stand. | Recovery and neighbour check | [NOT-TESTED] |

## Controls

| ID | Control | Status |
|---|---|---|
| K1 | On the control copy, use the same fixed profile with English text. The Russian menu text and subtitle overlay must disappear. The voice file hashes must still equal B1. | [NOT-TESTED] |
| K2 | Feed a deliberately different voice-file digest into the hash check used by B3. The case must report the affected file and fail. Keep the actual game file intact. | [NOT-TESTED] |

## Verdict

Pending a verified clean source and the baseline components' exact admission and acquisition decisions. This case set is ready for that stand.
