# KrinikOblivionCombat — headshots, hidden spells and stealth

> **Created:** 2026-12-22 18:35 +03:00 · **Parent:** [bug 255](../../../bugs/255_komp_full_actions.md), plan `NEW_combat_mods.md` on the pack branch `feature/combat-mods`
> **Status:** 1.0.0 build 2, **not ready.** It doubles a head shot exactly, but misses about one in five, because the damage comes a frame before the bone, [run c2](../../../testcases/reports/2026-12-22_komp_combat_c2.md). Build 1 did not recognise head shots at all, [run c1](../../../testcases/reports/2026-12-22_komp_combat_c1.md). Full 0.5.0, both languages. Fixed Vanilla without it.
> **Outbound:** cases [TC_komp_combat](../../../testcases/TC_komp_combat.md) · engine facts in the [game map](../GAME_ARCHITECTURE_INTERNAL_MAP.md), «Stealth, sneak attacks and headshots»

## What it replaces

BowHeadshotDamage 2.1.0 ([2745](../../../ideas/oblivion/nexus-2745.md)), SpellSneak 1.0.3 ([4498](../../../ideas/oblivion/nexus-4498.md)) and Better Sneak 3.5 ([1921](../../../ideas/oblivion/nexus-1921.md)). The numbers of detection and of the hidden spells are theirs, the authors stay in the credits. The headshots are our own since build 2, by the owner's word of 22 December 22:47, [bug 255](../../../bugs/255_komp_full_actions.md). None of the three may be installed beside it: two of them would count the same hit twice. `tools/pack050/combat.py` refuses such a catalogue.

## How it works

One Mainspring DLL, `MSPR/mods/KrinikOblivionCombat.dll`, source `github/mods/KrinikOblivionCombat`. Four rule points, every one changes a single number before the game goes on with it:

| Point | Change |
|---|---|
| `DAMAGE`, player's arrow in a head | × 2, red crosshair for 250 ms. A hook on the game's own 0x48652E0 finds the bone, on 5 of 23 arrows too late. The loader's `MSPR_HIT_HEAD` never came |
| the time of an arrow in a person's head, one jump at 0x48345CB | the time of the body instead of 0 seconds, so the arrow stays in the head |
| `SNEAK_ATTACK`, player's bow, multiplier ≤ 1 | the game's own `fPerkSneakAttackMarksman<Rank>Mult` |
| `EFFECT`, player's fire, frost, shock, damage or absorb health | × 1 to 3 when the target does not see the sneaking hero |
| `DETECTION`, every pair | the game's formula, for the hero with the numbers of his posture, for all others with the game's own |

The game asks its formula only about targets within its reach (1500, outside × 2). The module writes the longest reach of the table (2000, outside × 2.5) into `SneakMaxDistance` and `SneakExteriorDistanceMult` once, after the first load, and holds every pair to its own reach in the handler. Nothing else global is written.

`rules.hpp` holds the arithmetic without the game, `combat.cpp` the points, the settings and the two things on the screen. The screen work runs on the Unreal thread, everything else on the TES thread without UObjects.

## How to test

- Without the game: `tools/pack050/test_combat.py <exe>` compares the detection formula with the game's own code in an emulator (unicorn on `PYTHONPATH`, `.work/poison255/python`). `tools/pack050/test_combat_handlers.py <SDK include>` walks the handlers. Both prove that broken versions are caught. `tools/pack050/test_combat_places.py <exe>` compares the two places taken by address with the executable, run it first after an update of the game.
- In the game: `testcases/tools/komp-combat/stand.py build | install | remove | on | off` and `cases.py`. The observer `CombatProbe` hooks before and after the module, so the file under test is the one the player gets.

## Differences from the originals, on purpose

- A headshot is one hit, not two. Wear, poison and sound count once, both paralysis perks of Marksman stay.
- The spell bonus stops at three times, as the page of SpellSneak says. Its script stops each skill at 2, which gives up to 5 with skills above 100.
- Better Sneak changes detection for everybody, this module only for those who look for the player.
- `SneakNoticedMin` −15 of Better Sneak is not carried over: it is a threshold of the record, not of the level.
- Neck and jaw do not count as the head: the module asks the game's own question, «head» in the name of the bone.
