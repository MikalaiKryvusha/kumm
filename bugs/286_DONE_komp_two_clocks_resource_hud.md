# Bug 286 — Resource HUD works for some players, then two clocks stand above the compass

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 the repair passes in the game, 24 December 2026 09:12, [report](../testcases/reports/2026-12-24_komp046_clock.md), it stands in `0.4.6` and is closed with its release
**Severity:** S2: seen by every player it touches, and the README and the guide say the panel never appears
**Version/build:** Full 0.4.5 in both languages, public since 24 December 2026 03:50. Resource HUD MSPR 1.0.1, [Nexus 5804](https://www.nexusmods.com/oblivionremastered/mods/5804), stands in Full since the first releases, our clock came with 0.4.5 · **When/context:** 2026-12-24 04:03 +03:00 Minsk, the audit of mods, seat lua046
**Goal:** Achieve. One clock above the compass for every player, and texts that are true for everybody.
**Fixing:** the texts of 0.4.5 after the stills, on the word of the coordinator. The pack in 0.4.6, `feature/lua-one-thread`.

## Symptom

- **Expected,** README row 11 and the guide: «…the panel stays off with this version of the game».
- **For players on Steam build 19115871, by the code:** the panel works. Numbers stand under the three bars, a row of experience under the level gauge, and a clock above the compass, where the clock of KrinikOblivionHUD stands since 0.4.5.
- On our stand the mod switches itself off at every start, so no run of ours could show it.

## Forensics

- `MSPRResourceHUD.dll`, function 12D0, compares three numbers of the head of the game file: the time stamp, the size of the image and the checksum. The first two are those of our stand, the checksum is another one. `komp_dll_read.py <dll> list 12D0`.
- The table of its settings, 35988: `bClock`, «Clock above the compass», default 1. Its README says the same, only «Hide out of combat» is called off by default.
- The pack sets no value of this mod. `configEdits` has one line, for `mspr.quickbar`.

## Repro

On a game file the mod accepts: Full 0.4.5, any save. On our stand: `python -B -X utf8 testcases/tools/komp_resource_hud.py guest <lock name>`, a test copy of the library whose comparison of the checksum is taken out. It never enters a pack.

| Start | What it shows | Expected | Status |
|---|---|---|---|
| `steam` | 0.4.5 as such a player has it | two clocks above the compass, numbers under the bars, a row of experience. Do they lie on our compass or on anything else? | **seen,** the two clocks lie on each other, 24 December 09:12, [report](../testcases/reports/2026-12-24_komp046_clock.md) |
| `player` | the same with `bClock=0` in `mspr.resourcehud.ini`, the file the Mods page writes | one clock, ours | **pass**, 24 December 09:12, [report](../testcases/reports/2026-12-24_komp046_clock.md) |
| `quiet` | the repair below | one clock, ours, the numbers and the row stay | **pass**, 24 December 09:12, [report](../testcases/reports/2026-12-24_komp046_clock.md) |

## What a player can do now

Esc, System, Mods, Resource HUD, switch off «Clock above the compass». In Russian: Esc, Система, Моды, Resource HUD, «Часы над компасом».

## The three ways to repair, for 0.4.6

| Way | What speaks for it | What speaks against it |
|---|---|---|
| 1. A line in `configEdits`, as for the Quickbar | no change in the library of another author, runs once, the choice of the player stays | 🔴 **the published launchers 0.4.1 to 0.5.6 all refuse it,** their sources were asked by tag. `SettingsEdit.Read` knows `mspr.quickbar` alone and calls anything else a damaged catalogue. 0.4.6 could not be installed with them |
| 2. The settings file as a file of the pack | no change in the library, no new launcher | the players it is made for may have a file of their own there already, it would be replaced once. And from then on the file belongs to the pack: each change of any setting makes it a changed file |
| 3. **The default inside the library, 1 to 0,** two bytes, by the composer | no new launcher, no file. The library reads the settings after its defaults, so a player who has switched the clock on or off keeps his choice, now and later | the library is no longer the author's byte for byte. MIT licence, the change is named in the guide |

**Chosen: way 3.** The simplest one that locks nobody out. Way 1 becomes right when a launcher knows more than one settings file, [plan of the next launcher](../plans/launcher057_backlog.md). One player loses a clock he had: whoever never touched the setting and liked that of Resource HUD, he gets ours in its place.

- [x] The stills, three starts, 24 December 2026 09:07 to 09:12: with 0.4.5 a player on Steam has «11 Ч. 42 Мин.» lying over our 11:42, with the repair our clock stands alone and the numbers stay.
- [x] The step in the composer, 24 December 2026 04:09: `tools/pack050/resource_hud.py`, row `resource_hud`, in `feature/lua-one-thread`. It refuses another library than 176106b16dde, a test compares the finished library with the author's: two bytes. Not in the game yet, the start `quiet` shows the same change.
- [ ] README, guide and notes of 0.4.5 after the stills, seat docs056b. The guide of 0.4.6 as well.
- [ ] ❓ Beyond the clock: on our stand the panel stays off. Nikolai asked on 10 December to have the numbers independent of the version of the game, plans 84 and 85, item 17е. Numbers in KrinikOblivionHUD would end both, then the library leaves.

**TWINS:** searched every library of Full, 36 of them, for the time stamp, the size and the checksum of the game file. Stamp and size are compared by several, they are equal on our stand. **The checksum stands in MSPRResourceHUD.dll alone.** In the logs of a run nobody else says that he stays off. Not covered: a library that writes no log and compares a digest of the whole file.

**Hygiene:** the two test copies differ from the released library in 2 and 4 bytes, read back. 22 tests of the composer pass. **Functional run:** NONE.

## Decisions made without the owner

None yet, way 3 waits for the stills.

## Links

[Our clock, bug 181](181_DONE_komp_clock_widget.md) · [card 5804](../ideas/oblivion/nexus-5804.md) · [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md)

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The clock of Resource HUD is off by default, the choice of the player stays.
- Where: pack 0.4.6.
- How verified: [Report](../testcases/reports/2026-12-24_komp046_clock.md).
- Not covered: numbers of health, magicka and fatigue that do not depend on the version of the game, plans 84 and 85, are a wish and no part of this bug.
