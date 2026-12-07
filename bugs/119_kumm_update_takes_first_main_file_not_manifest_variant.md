# Bug 119 — `kumm update` downloads a mod's first main file, not the variant the manifest names

> **Created:** 2026-12-08 · **Parent:** plans/63_EPIC_oblivion_russian_base_and_bench.md (phase 5, re-download of the June 2025 Oblivion list)
> **Status:** 🔴 open
> **Outbound:** —

## What happened

`node kumm.mjs update <126 ids> --root <Oblivion pack> --out …/krinik_pack_2025` on 2026-12-08 (library folder missing) downloaded one file
per Nexus mod id, the first main file of the files tab. For 6 of the first 14 mods it was not the variant the manifest names in
`source.archive`:

| Mod | Manifest wants | Got |
|---|---|---|
| 13 Better HUD | `Better HUD Default Size (16x9)-13-*` | Better HUD Slim (32x9) No Safezone |
| 164 Better Reticle | the v1.0 dot reticle | No Snek Eye Add-On |
| 479 Additional Map Markers | the main file and `…JSON - RU` | `…JSON - UA` (twice) |
| 1119 Auto Local Map | `…Mod Only (Requires UE4SS)` | `…Includes UE4SS` (would overwrite our UE4SS) |
| 1843 Russian Map Textures | `…Gold 4K` | Gray 4K - Sharp |
| 4077 Oblivicon | Weapons and Armor (two manifest entries) | Armor twice |

## Expected

For every manifest entry, `update` picks the file whose name matches the entry's `source.archive` pattern (the part before
`-<modId>-*`), and two entries with the same `nexusId` give two different files. If no file matches, it says so instead of
taking the first main file.

## Workaround used

`kumm files <id>` and `kumm get <id> <fileId>` by hand for the first batch (`_downloads/batch1_qol`).

## Also fixed the same night

`library()` crashed with ENOENT when the library folder was missing; since 2026-12-08 a missing folder counts as an empty
library (`kumm.mjs`, PROJECT_STRUCTURE_EXTERNAL_MAP).
