# KOMP — Fixed Vanila baseline candidates

> **Parent:** [Phase 1](../../plans/66_epic65_phase1_baseline_and_catalog.md).
> **Status:** December installation observed. Candidate list for owner decisions and a clean-copy run.

The [installation history](INSTALL_HISTORY.md) documents a locally run Deluxe instance that reported runtime `1.512.105.0`, build `237883`. The executable version resources were empty when re-read. Nikolai confirmed that the launcher must identify the game build and select a compatible pack. The probe checks the launcher, shipping executable and game data directory, then resolves the shipping executable's SHA-256 through its supplied catalog. The current local fingerprint and Deluxe presence are in the private `.work/komp-native/observed-game.json`. The product support matrix follows the clean-copy verification.

| Candidate | Observed version and purpose |
|---|---|
| UORP | 1.0.9. The base community correction plugin. |
| UORP Deluxe | 1.0.2. Additional fixes for the Deluxe official plugin. Select by edition. |
| OblivionPerfFix | 2.0.0. Performance correction measured separately on the local copy. |
| MagicLoader | 2.9b. Supplies the loader and cooks the generated content. Test the files it generates for the chosen profile. |
| OBSE64 | 0.2.2. Script extender for the observed runtime. |
| OBSE Address Library | v2, including runtime 1.512.105.0. Select with the supported OBSE plugins; check exact runtime match. |
| UE4SS | 3.0.1.a stable. Runtime for the approved mods that require it. |
| Russian text and textures | Segnetofaza 1.0.1, with MagicLoader Russian Language Support 1.0 and UORP-RU 1.0.3 for the matching edition. |
| Russian voice default | Nikolai chose SynthVoiceRu on 2026-12-10 because he prefers it. It is the default choice when a Russian voice is selected by the installation flow. The observed local combination uses All Original Voices 1.0 (file 2995 for Deluxe; file 2993 is the standard candidate). Alternative voice and redistribution permissions remain separate decisions. |

Inspect the required archives, obtain per-component inclusion decisions, and capture file hashes, plugin order, and test evidence before describing this as a reproducible baseline. Keep raw copies and original voice backups on the local stand. Full-only gameplay, interface, and rebalancing candidates belong to the full-profile catalog.
