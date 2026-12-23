# Bug 282 — the archive of Greener Grass has a head nobody can unpack

**Status:** 🔬 the fault of the file is proven, what the game does with it is not
**Severity:** S3 until the game says more: at worst the mod of the pack does nothing
**Version/build:** GreenerGrass V4, Nexus 2279, in every Full since 0.3.0 · **When/context:** 23 December 2026, seat mods045, the question of the seat mods31 about its old table
**Goal:** Achieve. The grass a player of Full sees is the one the guide promises, row 48.
**Fixing:** after 0.4.5, the repair changes what players see, so Nikolai looks at both first.

## Symptom

`retoc info GreenerGrass_P.utoc` stops: chunk of the kind ContainerHeader, «Oodle decompression failed: expected 236 output bytes, got 0». The table of version 3 is no reason, `SFRusTranslationTextures_P` has it too and is read.

## Forensics

- The first block of `GreenerGrass_P.ucas` begins with `00 06`, then 236 bytes as they are, `6e 43 6f 49` first. 547 other stored blocks of the same file begin with `cc 06`, packed ones with `8c`.
- The file in the pack is byte for byte the one of the Nexus archive, so nobody of us broke it.
- In a copy with this one byte set to `cc` the archive is read: 6 packages, two grass textures, three of the ground, one of ivy.

## Hypothesis

The head names the packages of the archive. When the game cannot unpack it either, the six textures of the mod are never taken and players see the grass of the game. [AI] Likely, the game uses the same library. Not seen. [/AI]

## Fix plan

- [ ] One start each on a meadow by day, the file as it is and the file with the byte, the same place, two stills. Equal pictures and a changed third one without the archive answer the hypothesis.
- [ ] When it holds: a step of the composer that sets the byte, digest before and after, the pictures to Nikolai.

**TWINS:** searched the first block of every archive in `~mods` of Full with `komp` reader of the seat mods31, `utoc.py` and `retoc list` of 41 archives: only this one is refused.

**Hygiene:** the copy with the byte is read by retoc 5.8. **Functional run:** NONE.

## Links

[search of Nexus](../researches/oblivion/nexus_search_2026_12_23.md) · [plan 178](../../OblivionRemastered/plans/178_komp045.md)
