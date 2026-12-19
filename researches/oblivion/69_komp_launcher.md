# KOMP launcher delivery research

**Created:** 2026-12-10 · **Parent:** [KOMP product epic](../../plans/65_EPIC_krinik_oblivion_mod_pack.md) · **Status:** Planning evidence · **Outbound:** [Launcher epic](../../plans/69_EPIC_komp_launcher.md)

The owner asked for «лаунчер, полноценно, как в конане», followed by Fixed Vanilla, both language installations and the Full 0.1.0 MVP. The launcher must prove its player workflow before those content milestones. [Master plan](../../MASTER_PLAN.md#what-matters-now)

## What exists

| Player action | Local evidence on 2026-12-10 | Implication |
|---|---|---|
| Detect a supported installation | KOMP checkout at `9237cdc`. `launcher/Discovery.cs` searches Steam and game folders. `Planning.cs` checks the executable SHA-256 and Deluxe data against a supplied catalog. The Windows stand covered missing, multiple and unsupported copies. | Keep these paths. On a fresh machine, supply identifying metadata before resolving the compatible release. |
| Install from local files, change profile or language, recover, remove | `Program.cs` loads a catalog bundled beside the exe or specified explicitly. `InstallTransaction.cs` uses a journal. The 0.1.0 run restored the original plugins and voice archives on the isolated copy. | Keep the local installation and recovery path usable offline. Reuse its ownership checks when introducing remote artifacts. [Run report](../../testcases/reports/2026-12-10_komp_010_release_candidate.md) |
| Obtain a release on first launch | Without a local catalog, `Program.cs` constructs the planner without one. `design/native-preview.js` lists the archives and links. The public GitHub releases API returned an empty list during this planning pass. | First demonstrate selection with a local release feed and the same resolver used in the ordinary Windows window. An empty public channel is a real player state. [Public feed](https://api.github.com/repos/MikalaiKryvusha/krinik-oblivion-mod-pack/releases) |
| Update, monitor progress, change launcher language | Conan's `_config/launcher/KrinikConanUpdates.cs` separates launcher and pack releases and filters builds by game version. Its `KrinikConanDelta.cs` compares manifests. KOMP's native message handlers cover local plan, apply, recover, play and window controls. | Port the observed behavior to the approved Ivory window. Keep separate versions for game, launcher and pack. UI language belongs to launcher preferences, game language to installation state. [Conan cases](../../plans/57_EPIC_conan_launcher_self_sufficient.md) · [Delta research](../conan-launcher-delta-update/README.md) |
| Deliver third-party archives | Some components have exact upstream downloads. SynthVoiceRu requests links to the author's post. EXP-0640 records a wrong archive variant selected under a valid project ID. | Identify the exact artifact and digest. Distinguish files the launcher may fetch automatically from files the player obtains from an author and imports. [Distribution evidence](../../games/OblivionRemastered/PACK_DISTRIBUTION.md) |

## External evidence and design consequences

- GitHub release enumeration is paginated, with published release metadata available anonymously. Evaluate eligible entries across pages, including when a newer launcher or incompatible pack precedes the compatible release. [GitHub releases API](https://docs.github.com/en/rest/releases/releases#list-releases)
- Release assets expose download URLs and metadata. The binary endpoint can return content or redirect. Validate the received asset against the pinned size and digest before passing it to the installer. [GitHub release assets](https://docs.github.com/en/rest/releases/assets#get-a-release-asset)
- HTTP range requests can receive a partial response, a complete response or an unsatisfiable range. Verify the offset and representation when resuming. Restart a changed transfer and verify the completed file. [RFC 9110, range requests](https://www.rfc-editor.org/rfc/rfc9110.html#section-14)

**Decision for planning.** Build release discovery first, delivery second and installation/update integration third. Test with small substitute releases before downloading large game assets. The route for a specific author-hosted dependency can remain open until its content milestone. Product decisions about new mirrors, expenditure or publication remain with Nikolai.
