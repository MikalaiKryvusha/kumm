# Bug 353 · Behind a door that leads onto something a mod has built, the hero falls through it

**Status:** 🔧 repaired in d63 and d64 and seen in the game by ten real doors, one branch not seen, see below · **Severity:** S2, he lands in the water behind an inn of the Imperial City and sixteen metres under the top of a tower
**Build:** every trial of 0.6.0 with Empire Heart (4405), Outer Suburbs (4497) and Wither's Lodge (1797), d62 walked. Not in 0.5.0 and not in Fixed Vanilla, they do not have these mods · **Found:** 2 January 2027, 09:43 Minsk, by coordinator 75 at the balcony of Hillridge Manor, [bug 351](351_komp_copied_things_with_old_duties.md), the class at 10:45
**Fixing:** this session, coordinator 75
**Fix accepted when (observable):** the real doors of the balcony, the three doors of the inn of Anvil, the Slaughterfish, the watchtower of the Arcane University and the port of Leyawiin put the hero on the thing before the door, a hero dry and at its height, and he can go back in

## Symptom, seen in the game

Full RU d62. The balcony door, run d62rudoors75a: «Дверь открыта. Использован: Ключ от поместья «Хиллридж».» Then the hero stands on the ground, 7430 units high, the marker of the door is 7641.2. Run d62rusurvey75b puts him on the marker of every door that stands high over the ground, by `player.positionworld`, which goes through the same placement as a door, bug 327. [The table](../testcases/reports/2027-01-02_coord75.md#arrivals).

## Root cause

Behind a door the game sets everybody down on its navigation mesh, 497E050, read in [bug 327](327_komp_anvil_exit.md#the-second-position-write). The mesh was made for the world of the game. A quay, a deck, a tower or a balcony a plugin has placed is not on it, so the hero goes to whatever lies below. At the balcony nine rays, by the eye and by the collision profile of the hero's own capsule, met a solid floor at 7603, trial/floor_at.lua.

Since 29 December KrinikAnvilDock kept two such places, both quays of the inn of Anvil, as a list with measured points. The list was the fault: it repaired the example. Its second weakness, found by audit79: the third door of the same inn, 004DFA, has its marker 2.25 cm lower, the list did not know it.

## The fix

github/mods/KrinikAnvilDock, landing.hpp holds one rule in place of the list. When the game wants to put the hero more than 150 cm below the door, and a thing a plugin of the pack has placed carries him right there, he stays. The floor is looked for from 10 cm above the marker to 100 cm below it, with the collision profile and the height of his own capsule. From a marker that hangs high he is set 2 cm over the floor. What the game itself has placed is on the mesh already, there the game decides. Nothing runs per frame, the rule is asked once for an arrival.

testcases/tools/anvil_dock/production.cpp compiles the header of the pack itself: four measured arrivals with a small, a usual and a tall hero, walls, steep roofs, other things, no floor. tools/pack050/home_update.py has the row dock_update. [komp_arrivals.py](../testcases/tools/komp_arrivals.py) names every door of a pack whose arrival stands high, 40 of 70.

- [x] seen in the game on d63, [Full RU](../testcases/reports/2027-01-02_coord75.md#doors): the third door of the inn of Anvil, which d62 did not know, and 004E85, the Slaughterfish, the southwest watchtower, the house and the ship in the port of Leyawiin, and the balcony, each by its real door, dry and at its height
- [ ] **Not seen, S3:** d64 remembers the door for 15 seconds and sets the hero on the thing that comes, KrinikAnvilDock build 4. In four arrivals the house was there at once, so the branch has waited and ended only, [runs](../testcases/reports/2027-01-02_coord75.md#late). What it is for: when the world outside has not been loaded yet, the log says «nothing under him», the house comes a moment later and the hero stands before the front door. Seen once, the room entered by `coc` from far away. KRINIK named the cause at 11:22. By the way of a player, in through the front door and out onto the balcony, he stands on it, gap 54.70, kept 1. A player meets it behind a load of a save made inside the manor. Idea: remember the door point when nothing is under him and set him up as soon as the thing is there, as long as the loading screen lasts and he has not moved

TWINS: komp_arrivals.py over all seven plugins with new places. Followers and other people go through the same placement and are left to the game.

## Decisions made without the owner

The module keeps its name, KrinikAnvilDock, though it serves every door now: it was never published, and a new name would touch the lists of both languages for nothing a player sees.
