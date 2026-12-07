# Plan 64 — Epic 63, phase 1: Minimal Russian Base

> **Created:** 2026-12-07 · **Parent:** plans/63_EPIC_oblivion_russian_base_and_bench.md
> **Status:** 🔧 planned before the first game change; archive staging is in progress
> **Outbound:** —

## Plan: Install the Russian baseline without gameplay or performance mods

**Goal vector:** Achieve a playable Russian-language vanilla foundation for later modding and a stock benchmark. Maintain a reversible manual installation. Avoid unrelated gameplay, UI, visual, and performance changes.

**Acceptance criteria (done when):**

- **Situation.** The game has its official plugin list, no loader folders, no Paks/~mods folder, and the Deluxe data files are present.
- **Action.** The agent manually installs the approved loader stack, UORP base and Deluxe patch, the Russian text pack, and the SynthVoiceRu package.
- **Result.** The game reaches the main menu in Russian; MagicLoader, UE4SS, and OBSE64 show startup in their logs; UORP and the audio fallback plugin are in Plugins.txt in the documented order; a dialogue line plays Russian audio.
- **Check.** The case table in testcases/TC_oblivion_russian_base.md and the run report in testcases/reports/<run-date>_oblivion_russian_base.md show every case status, the logs read, and a watched game-window capture.

- **Situation.** The game is at the Russian main menu with the phase 1 loader and patch stack enabled.
- **Action.** The agent starts a new game and moves the player at the first controllable scene.
- **Result.** Gameplay loads, movement responds, and the game shows no crash or input lock.
- **Check.** Case G1 in testcases/TC_oblivion_russian_base.md passes in a watched capture; existing user saves remain unchanged.

### Intent gate for the plugin list

INTENT: Plugins.txt currently loads only the game's official plugins; this task expects UORP, its Deluxe/Russian support, and All Original Voices Deluxe to load; the UORP manual instructions place the patch after AltarESPLocal.esp and the voice guide adds its .esp to Plugins.txt.

### Steps

- [ ] Quote the phase 1 anchor from the meta-plan: “Phase 1 — Russian base | Install the minimal loader stack, UORP and its Deluxe/Russian support, Segnetofaza text v1.0.1, and the originally requested SynthVoiceRu voice package by hand.”
- [ ] Finish staging the SynthVoiceRu and Shimon Mood archives under the owner's Oblivion download directory; validate both ZIPs and inventory all paths before extracting.
- [ ] Download the current compatible MagicLoader 2, UE4SS stable build, OBSE64, Address Library, UORP 1.0.9, UORP Deluxe, and UORP-RU archives; keep their original archives under the same staging directory.
- [ ] Create a pre-install inventory for Plugins.txt, the three voice BSA files, the official paks, and the executable hashes; copy only files the voice archive will overwrite into a rollback folder.
- [ ] Manually place MagicLoader, UE4SS, OBSE64, and Address Library in their documented folders.
- [ ] Manually place UORP, its Deluxe patch, and UORP-RU in the data/MagicLoader folders; append their plugin entries after the official Altar plugins in the documented order.
- [ ] Copy the four Segnetofaza v1.0.1 files into Paks/~mods and select Russian from the game language menu.
- [ ] Install the Deluxe All Original Voices plugin and the originally requested SynthVoiceRu 1C voice files after backing up all original voice BSA files. Keep the staged Shimon package separate.
- [ ] Run the positive smoke first through MagicLoader. Read the main menu, MagicLoader log, UE4SS log, OBSE64 log, and Plugins.txt; capture and watch the game-window clip.
- [ ] Complete the playable smoke: start a fresh game, reach the first controllable scene, verify player movement, then exit without overwriting an existing save.
- [ ] Run a control launch with the loader wrapper temporarily disabled, observe that its loader-specific log entry is absent, then restore the wrapper and repeat the positive smoke.
- [ ] Record all observations and any load conflicts in the date-first run report. Confirm the performance fix and gameplay/UI/visual mods are absent.

### Verification

The test artifacts are testcases/TC_oblivion_russian_base.md, testcases/reports/<run-date>_oblivion_russian_base.md, the watched clip under the local ignored work folder, loader logs, and the before/after hashes for replaced files.

### Risks

- **Runtime mismatch:** OBSE64 or UORP may reject the installed game build. Read the build from the live startup log before enabling them; if the version is unsupported, leave those components out and record the block.
- **Translation load priority:** MagicLoader may collide with the full-replacement RU pak. Start from the author's documented path; if Russian is missing, apply the documented alternate placement and re-check.
- **Voice replacement:** the audio archive overwrites original BSA files. Preserve and hash the exact originals before copying, then compare the final game-tree file list with the archive inventory.
