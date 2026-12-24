# Test cases · the hum of a Nirnroot carries four times as far

> **Created:** 2026-12-24 23:03 +03:00 · seat alchemy047b
> **Parent:** [card 5797](../ideas/oblivion/nexus-5797.md)
> **Status:** written before the code, nothing has run

**Goal:** Achieve. The player hears a Nirnroot from about 80 m and can walk to it by ear.
**Basis:** the owner's choice, the variant ×4. The page of the mod: about 20 m today, about 80 m with ×4.
**Dimensions:** the big and the small plant · near, 60 m, beyond 80 m · open ground and a wall between · before and after picking · after a load. Left out on purpose: the volume, that is another mod, and the ear of a player with other speakers.

| # | Kind | Steps | Expected | Status |
|---|---|---|---|---|
| R1 | control | the pack without the change, the hero 60 m from a big plant, `AttenuationScalingFactor` of its AkComponent, a recording of the game's sound for 5 s | 1, the hum is not in the recording | |
| R2 | smoke | the same with the change | 4, the hum is in it | |
| R3 | boundary | the hero at 10, 40, 80 and 100 m | the hum gets quieter with every step, at 100 m it is gone | |
| R4 | | a small plant inside a cave at 10 m and at 40 m | the factor is 4, the hum is there | |
| R5 | | pick the plant | the hum stops at once, `emt_nirnroot_stop` | |
| R6 | | save beside it, load | the factor is 4 again, one hum and not two | |
| R7 | neighbour | the glow of 5229 at night, another sound of the same place, a torch | as before | |
| R8 | cost | nothing runs | no script line, no module, the change is data | |

The recording of the sound: `testcases/tools/komp-audio`, its README. A plant for the runs: `run.py nirnroot` of `komp-mods045` stands at one, -51529 25566 6530 in units of the game.
