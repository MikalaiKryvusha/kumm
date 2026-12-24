# Bow Undraw MSPR

> **Created:** 2026-12-24 04:04 +03:00 Minsk · seat lua046
> **Parent:** [KOMP mod intake](README.md) · queue 3 of [epic 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md)
> **Status:** in Full since 0.1.0, incomplete. **Verdict of the audit, 24 December 2026: repair, three files are missing**
> **Outbound:** none

**Source:** [Nexus Mods 5801](https://www.nexusmods.com/oblivionremastered/mods/5801), Galreonis team, 1.0.1 of 27 November 2026, the archive lies in `_library/_downloads/batch5_mspr` of the private repository. Taken by Nikolai on 8 December 2026 at 02:10, `PROJECT_HISTORY.md`.

## What the player should get

The key that puts the weapon away lets a drawn bow down without a shot. If the attack button is still held, the bow stays down until it is let go.

## What we ship

- `MSPRBowUndraw.dll`, 190 464 bytes, sha256 6677d588b9fc, the file of the author. It starts, six of six functions of the controller are hooked, one setting stands on the Mods page.
- 🔴 **Not in the pack:** `MSPR_BowUndraw_997_P.pak`, `.ucas` and `.utoc`, 17 924 bytes together. They hold one asset, `AST_CharacterActionBowDrawShoot`, the rules by which the bow moves. The author calls it «the cancel itself». They were missing in the list of 0.1.0 already, `FULL_010_INVENTORY.md`, nobody wrote down a reason.
- The loader says it at every start: «advice (high): Bow Undraw needs pak:MSPR_BowUndraw_997_P, which is not installed». The guide says it too, honestly: «нужной анимации в сборке нет».

## Conflicts

No other archive of Full holds this asset, `komp_who_replaces.py .work/lua281/t1 AST_CharacterActionBowDrawShoot`, 0 hits in 81 archives. Attack-Cancelling 1228 stops a blow and works by Lua, it was not compared yet.

## Cost

By the table of imports no timer and no thread of its own, one use of a clock. What it does in a frame has not been read.

## To do, 0.4.6

- [x] A row in the composer with the three files, for Full in both languages: `5801` in `tools/pack050/nexus_mods.py`, `feature/lua-one-thread`, 24 December 2026 04:09, 10 tests pass. Trial pack with it: `.work/lua281/t2`.
- [x] Seen on 24 December 2026 at 09:34, [report](../../testcases/reports/2026-12-24_komp046_bow.md), the last arrow and the number on the screen are left. One command since 24 December 2026, `testcases/tools/komp_bow_undraw.py guest <lock name>`, [cases](../../testcases/TC_komp_bow_undraw5801.md). In the game: draw, the key, the bow is down and the arrow is still in the quiver. Hold attack after it, the bow stays down. Neighbours: a shot, a draw broken off by a menu, the camera of the bow, Attack-Cancelling, the headshots of KrinikOblivionCombat.
- [ ] README and guide lose the sentence about the missing animation.
