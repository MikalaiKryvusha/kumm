# Passive Weapon Enchantment Recharging

> **Created:** 2026-12-24 03:51 +03:00 Minsk · seat lua046
> **Parent:** [KOMP mod intake](README.md) · queue 1 of [epic 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md)
> **Status:** in Full since the old hand-made pack, in the guide. **Verdict of the audit, 24 December 2026: keep**
> **Outbound:** [reader of libraries](../../testcases/tools/komp_dll_read.py)

**Source:** [Nexus Mods 4452](https://www.nexusmods.com/oblivionremastered/mods/4452), Zebrina · `PassiveWeaponEnchantmentRecharging.dll`, 813 568 bytes, sha256 48adae14b192, built 29 June 2025. No source code found. The page and its comments were not read this time.

**Read by disassembly:** the load, the hook, the handler and the recharge itself, four functions, E8F0, 11ED0, EB40 and E700 of the library, and the hooked place of our game 1.512.105.0. The rest is its common library and the reader of its settings, not read.

## What it does

- One hook, the call at 68D29C6 of the game, found by a pattern named «update». It stands in the function 68D2870, which carries the text `Time_Update_Handler` and is called from the main loop and from two more places.
- **In every frame:** the game's own call, then one look at the clock of Windows. Less than `iRechargeInterval`, 1000 ms, since the last time: nothing else.
- **Once a second:** the hour of the game and the days passed give the time that went by. The share of a day times 400 points goes to every enchanted weapon the hero carries, not only to the one in the hand. A full weapon loses its mark of a missing charge, as the game does it. For a weapon in the hand a function of the game gets the share of the charge, by its place the bar on the screen.
- The most a weapon can hold is read from the weapon, so KOMP_ChargeX2 is respected.
- `fRechargeValuePerDay`: 400 in our file, 3200 in the code when the file says nothing.

## The suspicion of the queue, and what is left of it

| Mark | What it is |
|---|---|
| `CreateThread`, `Sleep` | thin covers of the common library, **no function of the mod calls them**. There is no thread |
| Direct3D 11, the shader compiler | the same covers, never called |
| the work of a frame | one call and one comparison |
| the work of a second | one walk over the things the hero carries. Read, not measured |

## Neighbours

- Nobody else is seen inside the function 68D2870 to 68D2CBD: no source of ours names an address there, nor do OblivionPerfFix.log and the MSPR.log of run r5b. The nearest of OblivionPerfFix is 68D4090. Libraries that write no addresses are not covered, `komp_exe_live.py` on the open game would show them.
- KrinikOblivionSmartSoulGems charges a weapon when a gem is used, this one adds to the same number once a second. Both add, nobody overwrites.

## Small faults, nobody has to act

1. More than 25 hours at once, a long wait or a very long journey, give nothing at all, the step is thrown away.
2. After loading a save that lies less than 25 hours ahead of the clock seen last, the weapons get the charge of that time once more, at most 400 points.

[AI] Both follow from the code, neither has been tried in the game. [/AI]

**Check:** `python -B -X utf8 testcases/tools/komp_dll_read.py <dll> callers 18B10` prints nothing, `… list EB40` shows the handler.
