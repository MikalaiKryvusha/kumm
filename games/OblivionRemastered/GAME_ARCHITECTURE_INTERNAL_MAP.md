# Oblivion Remastered — Internal Architecture Map

> **Created:** 2026-12-07
> **Parent:** KUMM game dossier; paired with GAME_STRUCTURE_EXTERNAL_MAP.md
> **Status:** Loader and data contracts are documented from vendor guides; the game's internal classes are not decompiled.
> **Outbound:** —

## 1. Two runtime layers

Oblivion Remastered combines an Unreal Engine 5 renderer and modern Unreal assets with the original Oblivion/Altar game-data and scripting layer. The base setup uses a separate loader for each modding surface.

| Surface | Role | Loader / data path | Evidence to read |
|---|---|---|---|
| Unreal Engine 5 | rendered world, pak assets, Lua and Unreal-facing mods | UE4SS under Binaries/Win64/ue4ss/ | UE4SS.log |
| Original Oblivion/Altar layer | .esm/.esp records, quests, NPCs, dialogue and native script plugins | OBSE64 under Binaries/Win64/OBSE/; active plugins in Data/Plugins.txt | OBSE64's installed log and Plugins.txt |
| MagicLoader data patching | applies mod-supplied json for cells, strings, and localizations; cooks the generated Unreal pak output | MagicLoader/ beside the game launcher; json under Data/MagicLoader/ | MagicLoader/Log.txt and generated files under Content/Paks/Mods/ |

Observed 2026-12-08 00:56: OblivionPerfFix 2.0.0 as `version.dll`, UE4SS 3.0.1 as `dwmapi.dll` and OBSE64 0.2.2 through `obse64_loader.exe` load together in one game; the fix's `[mods]` log lists the other two and none of its fixes reports `not found`. Only another `version.dll` proxy (Ultimate ASI Loader) would collide with the fix.

MagicLoader 2 can launch through OBSE64 when it is installed. It is the chosen manual launch entry after the stack is complete.

## 2. Community patch layer

- UORP is an .esp plugin and must be listed after the official Altar plugin entries in Plugins.txt. Use only a UORP version compatible with the observed game build.
- UORP Deluxe is a separate plugin for a Deluxe installation.
- UORP-RU supplies Russian patch text through a plugin and MagicLoader json. Its plugin order follows UORP and UORP Deluxe.
- UORP changes records in the original game-data layer. No gameplay or visual mod is part of phase 1.

## 3. Russian localization layers

- The Segnetofaza v1.0.1 archive supplies Russian text and translated textures as Unreal pak files. The game language is selected separately in game settings.
- MagicLoader can also generate string-table paks for mods that depend on its json format. The full translation pak and generated string-table paks may overlap; runtime language selection and visible text are the deciding checks.
- SynthVoiceRu's currently published archive is a 1C voice port. The installation guide says to preserve the original voice BSAs and places All Original Voices before that archive.
- Shimon Mood is staged as a comparison package. Its assets are not installed with SynthVoiceRu because both are alternate replacements.

## 4. Version and verification boundary

The installed shipping executable does not expose a readable Windows version resource. UORP and OBSE64 are runtime-sensitive, so the exact game build must be read from a startup log or another authoritative build marker before treating those packages as compatible.

No game classes or methods are listed here because this phase has not reverse-engineered the executable. A later code-mod task must use REA and extend this map with observed class names, file locations, line numbers, and runtime call sites.

**Evidence status:** [NOT-TESTED] until phase 1 logs and the manual plugin order are observed in a game run.
