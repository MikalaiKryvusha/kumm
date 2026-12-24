# Selective delivery in Launcher 1.1.0

[Cases](../TC_komp110_delivery.md) · [design and evidence](../../researches/oblivion/KOMP_SELECTIVE_DELIVERY.md) · [plan 147](../../../OblivionRemastered/plans/147_DONE_EPIC_launcher110.md). Local only. No game installation, save, tag or remote changed outside the test folders.

## Functional run

On 20 December the stand loaded the real .NET Framework assemblies through their update, install and settings methods. It served the unchanged full05 assets over loopback. The 0.4.0 EXE first installed 0.4.0. Its journal lacked voice. The 1.1.0 EXE parsed the generated bilingual feed body, installed 0.4.1 and re-read the installed state. Every run used one 168,861-byte manifest and one 505,427-byte catalogue ZIP. The body counts below exclude both. The initial local cache contained all prior objects. An installation missing some of those files has a different cost.

| Upgrade | Expected and observed body bytes | Payload units | After interruption | Selected hashes including catalogue |
|---|---:|---:|---:|---:|
| Fixed EN | 0 | 0 | n/a | 46 |
| Fixed RU | 0 | 0 | n/a | 61 |
| Full EN | 5,207,952 | 3 | 2,953,360 | 617 |
| Full RU | 5,208,300 | 3 | 2,953,708 | 645 |

Full retained the old receipt on interruption, resumed at 2,254,592 bytes, removed ten obsolete paths, applied the Quickbar edit and retained the text and voice pair. Each run checked three unrelated files, the installed map, settings and selected bundle. Fixed had no content to download. An early implementation skipped the zero-byte question. The corrected run checks explicit confirmation at zero.

The separate Fixed EN cycle started with no accessible pack. It transferred 202,876,888 bytes including metadata. After making 0.4.0 available locally, a voice-only switch needed one 616-byte ZIP. The first run fetched the manifest again after decline. Keeping the verified manifest fixed that regression. The retry kept all previously verified payload. After server shutdown the test returned to original speech, uninstalled and compared seven original file hashes, including the three BSA files. The staged copies for the change totalled 8,039,754,213 bytes including backups.

## Bilingual extension

On an isolated miniature game the production release builder made six transfer units from a new Full-only fixture mod, shared content and separate RU/EN translations at one destination. The same 1.1.0 EXE requested only the base for Fixed. Switching to Full RU with original speech requested the shared mod file and RU. Switching to Full EN downloaded only EN. Changing voice fetched only its unit and left the common and English files' timestamps unchanged. After moving the RU object to a different previous bundle, switching back to RU with SynthVoiceRu succeeded offline. The old 0.4.0 EXE could install its Full RU profile from the fixture but fetched every unit. A substituted recipe, a damaged complete ZIP and an oversized ZIP were refused before installation or download. No test mod was added to the release.

In a separate in-memory copy of full05, adding the localized file to the two primary Full recipes and running language_probe.add_variants gave the intended translation in all four Full combinations, zero references in all four Fixed combinations and unchanged plugin order. The launcher selects sources by catalogue. For new translated files the pack recipe can call `put(path, {"ru": ru_bytes, "en": en_bytes})` before voice expansion. Missing translations and duplicate destinations are rejected. Integration of an arbitrary mod can still require extraction, compatibility, plugin order, cooking and game checks.

Separate cold runs on the miniature fixture selected Full RU with original voice (746 content bytes) and Full EN with SynthVoiceRu (986). The space check compared the Full RU proposal to the two missing ZIPs, expanded files, staged copies, a four-byte repair copied from the installed game and 2 GiB reserve. The shared source had been overwritten with equal-length bytes and its original mtime restored. An NTFS change stamp invalidated that cache row. A damaged translation with identical timestamp and length was replaced by the one 252-byte transfer. Moving the translation into another bundle and deleting the local manifest required zero requests with a feed and also offline. The .NET resource check returned 0 B, 616 B and 5.0 MB with 9.5 GB required in English and the corresponding Russian strings.

Both EN upgrades and the full-size voice cycle ran again after the changes to local-first reuse and source revalidation. The subsequent path fix passed with the miniature fixture. The same test reused the translation from an interrupted 0.4.2 staging folder with and without a feed. Neither case made a request. Its only available RU translation was beside the launcher in a previous bundle outside the game directory. The offline selection restored it without an HTTP request.

The follow-up offline check used a verified manifest matched to the local catalogue. The installer records its digest under .komp/downloads before accepting payload bytes. Removing the pack marker and prior source pin before the download still allowed a later offline extraction. The settings driver resolves this folder through Launcher.InstalledMap. In the canonical game subdirectory without a marker, the catalogue must match the receipt digest. A complete ZIP was extracted without a feed. Two extra mutations, a 20-byte fragment and a corrupt 252-byte ZIP, produced no requests and left the receipt unchanged. A staged catalogue with its old length and timestamp but different bytes caused a request only for the catalogue ZIP. The latest full05 RU reruns used the external-folder fix. After the offline archive change the miniature suite and Full EN interruption case were repeated.

With both marker and payload absent, the launcher found the canonical catalogue by receipt and reconstructed the Fixed EN base from installed files without HTTP. An invalid 206 response claiming the whole 252-byte translation for a one-byte remainder used to grow the prefix from 251 to 503 bytes. The new check rejected the response before opening the destination, preserved all 251 bytes, and then completed on retry.

The legacy four-profile test submits the same null voice as SetupDialog. It now resolves Fixed EN → RU → EN from the chosen profiles. The HTTP fixture returned 404 for a payload unit and verified that the manifest survived. With an ignored Range (200) the confirmation changed from 1 to 245 bytes. With 416 it changed from 2 to 247 bytes. These figures describe the confirmation callback and downloaded file bodies. They do not measure transport overhead or bytes already sent by a server before a response body is accepted.

The first change-stamp implementation re-read 1.6 GiB from the old bundle on Full EN retry because hard links changed the source stamps. Checking staged content-addressed paths first lowered the payload hash scan to 5.9 KiB on that stand. The catalogue separately took 0.5 MiB. The measurement covers the download planner, not the installer or total disk I/O.

## Skipping releases

The local test server offered exactly one synthetic target at a time. From the same miniature Full RU installation with original voice at 0.4.1, the unmodified EXE upgraded directly to 0.4.3, 0.4.4 and 0.4.5. These are fixture numbers only. Each release was grouped against its immediate predecessor. Each run made five requests for the target manifest, catalogue and three payload units (1,058 content bytes). A 480-byte ZIP included the existing base and a file introduced in the skipped 0.4.2. The earlier 578-byte measurement grouped against the player's version and omitted this shared ZIP. It retained the user's file, edition, text and speech, removed a retired file, installed the new files, applied two declared edits and passed full inspection. Keep applicable migration IDs and rules in later catalogues. The test assumes a compatible game fingerprint and an understood catalogue schema.

Removing the entire payload folder also passed. The installer recovered the required object from the game as an independent copy. A direct check of the executable's space method with two drive roots assigned 1,000 bytes to the game and 617 bytes to the other volume for a direct copy. Simulated 1 TiB requirements correctly refused each volume independently without filling either disk. Physical cross-volume installation remains unmeasured.

[Replanning after review](../../../OblivionRemastered/plans/152_DONE_epic147_3_delivery.md) separated locks on unrelated payloads from a lock on the selected game destination. The first pair did not prevent the switch. The second stopped the operation with the old receipt and English text intact. Retrying after unlock installed the Russian text without network access.

## Final check

Source revisions 65900f6 (launcher) and f9cb664 (builder). The final independent finding concerned a file named link_probe.krinik_tmp in the existing bundle. I reproduced its deletion on decline, changed the probe to use a unique name, and verified the original file survived both refusal and success. The extension suite and full05 Full EN interruption test passed on the rebuilt EXE. The older candidate runs above remain historical observations. The owner changed the review procedure to one independent subagent per large batch. The primary agent verified the last correction directly. No further reviewer was started.

## Reproduce from KUMM

```powershell
$k = ".work/komp041"
$b = "$k/_work/full05"
$env:TEMP = $env:TMP = "$PWD/.work/tmp"
python -B -I -X utf8 "$k/github/KrinikOblivionLauncher/build.py"
python -B -I -X utf8 "$k/tools/pack041/release_body.py" "$b/Krinik_Oblivion_Mod_Pack_0_4_1" "$b/body.md"
foreach ($edition in "fixed","full") {
  foreach ($lang in "en","ru") {
    python -B -I -X utf8 testcases/tools/komp040_transfer.py --candidate "$b/delivery" --edition $edition --language $lang
  }
}
python -B -I -X utf8 testcases/tools/komp040_transfer.py --candidate "$b/delivery" --cycle
python -B -I -X utf8 testcases/tools/komp110_extension.py
python -B -I -X utf8 testcases/tools/komp110_settings.py
python -B -I -X utf8 testcases/tools/komp110_settings.py "$b/Krinik_Oblivion_Mod_Pack_0_4_1"
powershell -NoProfile -File testcases/tools/komp110_catalog.ps1 -Candidate "$b/Krinik_Oblivion_Mod_Pack_0_4_1"
```

Hygiene and adjacent checks passed for 25 transactional settings cases, 64 fixture transitions, removal, duplicate refusal, the two forms in both languages, four legacy profiles and eight current ones, and three archive grouping tests. The test driver invokes the assembly directly. It does not automate the native confirmation window. Live speech, the Mods menu, real release tag order, old-client handling of the one-time settings rule on the full release, and actual disk exhaustion are separate release checks. No FPS result is inferred from this out-of-process launcher work.
