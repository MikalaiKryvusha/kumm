# Bug 280 — a Russian letter can crash the game: the old fonts read it as a negative number

> ✅ **DONE, public since pack 0.4.5 in both editions, KrinikOblivionRussianNames build 5.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in KrinikOblivionRussianNames build 5, `feature/font-crash`, public d5e0d92, private b49eea0. Proven on the game's own code and, 23 December 2026 23:15 to 23:19 +03:00, in the game in Russian and in English, run f2. Closed when 0.4.5 is out
**Severity:** S1, a crash to the desktop, in the released Full RU and Fixed RU too
**Version/build:** Steam 1.512.105.0, every pack with Russian text · **When/context:** found 2026-12-23 22:42 +03:00 by the seat mods31 while reading [mod 5884](../ideas/oblivion/nexus-5884.md)
**Goal:** Avoid. No name, spell or message in Russian brings the game down.
**Fixing:** pack 0.4.5, both editions, [plan 178](../../OblivionRemastered/plans/178_komp045.md).

[OWNER] 22 December 2026 23:33 Minsk · «Починка крешей приоритет #1» · verbatim in [bug 274](274_DONE_komp_voice_demo_crashes.md).

## Symptom

The game disappears while a menu or a save with Russian text is being built. EXCEPTION_ACCESS_VIOLATION on the thread `OblivionThread`, the address that was read looks like a random place in memory. Expected: the text is laid out as the English one is.

## Seen twice on this machine

| When | Record | What was going on |
|---|---|---|
| 14 December 23:56 | `UECC-Windows-E5EC6D56…`, reading 0x1fc2bb6f718 | not looked up, the record is from the days of the creature runs |
| 22 December 23:31 | `UECC-Windows-E6F75EE0…`, reading 0x1d0525cf718 | the import of the hero in the character editor, live before Nikolai. [Bug 274](274_DONE_komp_voice_demo_crashes.md) named our remote as the probable cause |

Both stop at the same instruction, exe+68E3BD1, and both came there from exe+68DF291. 2 of the 43 records in `Saved/Crashes` were matched by that address on 23 December.

## Cause

The game still measures the text of its menus with the fonts of 2006, one record of 0x38 bytes for each of 256 characters. The place, read in our game file:

```
68E3BC5 movsx rax, sil          ; the character, with its sign
68E3BC9 imul  r12, rax, 0x38
68E3BCD mov   rax, [r9 + 0x68]  ; the table of the font
68E3BD1 movss xmm0, [r12 + rax + 0x158]
```

`movsx` takes a character from 0x80 up as a negative number. All Russian letters lie there, so each of them reads up to 7 KB before the table instead of its own record. Mostly that memory exists and only a width is wrong. When it does not, the game is gone. The same pair of commands stands at 21 places between 68DD7CD and 68E4704, counted by a script. The author of 5884 names the class and 20 places, his examples are `°` and `’` in English mods.

**INTENT:** code does a signed read; a player expects any text to be laid out; the table of the game holds all 256 characters, so an unsigned read is what it was made for.

## What this does not explain

Whether every wrong width of a Russian line in the menus comes from here was not looked at. A text that is laid out by Unreal does not pass this code. How often a player meets the crash is unknown: two records on one machine in ten days.

## Fix plan

The library of 5884 changes one byte at 20 places, `movsx` to `movzx`. It is not the way for us: Fixed Vanilla has no OBSE64, so it would not start there,
and it passes by the 21st place, 68E1D6D in the function that draws the glyphs. It looks for the multiplication right after `movsx`, there an addition
stands in between. Our own KrinikOblivionRussianNames.dll stands in all eight variants already and needs UE4SS alone.

- [x] The library changes all 21 places, one byte each, all or none. Places that 5884 has repaired are accepted, both can live together.
- [x] A row «names» of the composer 0.5.0 and two tests, 17 pass. Build 5 of the module.
- [x] On the game's own code, `testcases/tools/komp_font280.py`: 504 altered bytes refused, 21 × 256 characters. The loop that breaks lines, with nothing
  mapped in front of the font table: a Russian line dies at exe+68E3BD1 before, exactly as in both records, and is broken right after. English is the same.
- [x] The run in the game, five minutes, [report](../testcases/reports/2026-12-23_komp_font280.md): both repairs say «ready», the 21 bytes stand in the
  memory of the game, the hero «Криник» loads by Continue and by the load menu and stays 32 s in the world, the same in English. f1 before it was
  stopped by the stand, it had asked for the inventory on a hidden desktop.
- [ ] The import of the hero «Криник» in the character editor, where Nikolai saw it, is not in that run: it needs the editor open.

**Hygiene:** `komp_font280.py`, `komp_names205.py` 16 names, composer 17 of 17, `test_mod_versions.py` 9 of 9. **Functional run:** the installed Full with build 5, two starts, Russian and English, read: the log of the module, the memory of the game, the hero in the world.

**TWINS:** searched «signed character times 0x38» in the whole code — found 21 places in the fonts, listed above, and 4 at 1B09D1C to 1B0E5CE, another part of the engine that was not read.

## Links

[5884](../ideas/oblivion/nexus-5884.md) · [bug 274](274_DONE_komp_voice_demo_crashes.md) · [game map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: 21 places of the old font code read a letter without its sign.
- Where: public since pack 0.4.5 in both editions, KrinikOblivionRussianNames build 5.
- How verified: on the game's own code with 504 altered bytes refused, and in the running game in both languages, [run](../testcases/reports/2026-12-23_komp_font280.md). Released with [0.4.5](../testcases/reports/2026-12-24_komp045_release.md).
- Not covered: the import of the hero «Криник» in the editor, the place where he saw it, was not played again.
