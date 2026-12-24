# Launcher 1.1.0 delivery by profile

[Plan 147](../../../OblivionRemastered/plans/147_DONE_EPIC_launcher110.md) · [cases](../../testcases/TC_komp110_delivery.md) · [baseline](../../testcases/reports/2026-12-20_komp041_release_progress.md)

20 December 2026. full05 has one catalogue-only ZIP (505,427 bytes), 676 payload objects and a 168,861-byte manifest. The existing group_small splits by consumers and reuse. BuildUpdate.RunByManifest passed the entire manifest into Delta.MakePlan before reading the journal. ApplySettings went straight to KompInstall. A directory marker previously meant every profile was present. A partial set must never advertise this to an old reader.

Use the release asset [digest](https://docs.github.com/en/rest/releases/assets) to authenticate the manifest and its catalogue entry to verify the recipe. Resolve the requested or installed triple with KompPlanner before payload planning. Match source, length and SHA-256. Keep a single set for planning, space, extraction and final checks. On settings changes constrain the feed by game and installed version, then check the recipe digest. Complete local choices work offline. Limit additions to content-addressed payload files. Preserve unrelated verified objects and interrupted transfers. [NTFS hard links](https://learn.microsoft.com/en-us/windows/win32/fileio/hard-links-and-junctions) share subsequent writes. Always copy from mutable game files. Reuse the existing [Range](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Range) transport.

The feature applies to the actual launcher under github/KrinikOblivionLauncher in the two 0.4.1 worktrees. It has no game-thread component. The earlier launcher/Planning.cs is outside this path.

## Cached checksums

[FILE_BASIC_INFO](https://learn.microsoft.com/en-us/windows/win32/api/winbase/ns-winbase-file_basic_info) exposes both write and change times. A local four-byte overwrite followed by restoring the original write timestamp left LastWriteTime at 134422573066670682. ChangeTime advanced to 134422573066681362. Compare both before using the digest cache. A missing change stamp or a legacy cache row requires hashing. Verify a selected shared source independently of the installed file.

## Skipping versions

The launcher compares the receipt and available sources directly to the target release. The target must retain all still applicable one-time configuration rules with stable identifiers. Keep the pack and launcher schema compatible, including the game fingerprint. No intermediate payloads are required for changes expressible this way. The standalone fixture runs direct jumps with one, two and three missing versions. See [measurements](../../testcases/reports/2026-12-20_komp110_delivery.md#skipping-releases).

## Adding a bilingual Full mod

In the Full assembly recipe, call `put(shared_path, shared_bytes)` for a new common file and `put(text_path, {"ru": ru_bytes, "en": en_bytes})` for two translations installed to the same new path. Supply the actual extracted bytes. Two plain writes to one shared key can overwrite one another. The language map registers distinct keys before voice expansion. Both profiles with the same text receive the same source. The build rejects missing languages and duplicate destinations in the targeted recipes.

The generalization covers files expressible by the existing pack format. Plugin dependencies and order, conflicts with vanilla replacements, new voice providers and mod-specific installers still need explicit integration. The [fixture](../../testcases/tools/komp110_extension.py) adds no mod to the published profiles. [Evidence](../../testcases/reports/2026-12-20_komp110_delivery.md).
