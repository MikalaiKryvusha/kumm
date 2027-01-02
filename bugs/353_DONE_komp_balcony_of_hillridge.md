# Bug 353 · Behind a door that leads onto something a mod has built, the hero falls through it

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d63 and d64, seen in the game by eleven real doors. The rear door of the lighthouse of Leyawiin fell through the rule in d64, repaired in d65 and d66 and seen twice by the real door and twice by the console · **Severity:** S2, he lands in the water behind an inn of the Imperial City and sixteen metres under the top of a tower
**Build:** every trial of 0.6.0 with Empire Heart (4405), Outer Suburbs (4497) and Wither's Lodge (1797), d62 walked. Not in 0.5.0 and not in Fixed Vanilla, they do not have these mods · **Found:** 2 January 2027, 09:43 Minsk, by coordinator 75 at the balcony of Hillridge Manor, [bug 351](351_DONE_komp_copied_things_with_old_duties.md), the class at 10:45
**Fixing:** this session, coordinator 75
**Fix accepted when (observable):** the real doors of the balcony, the three doors of the inn of Anvil, the Slaughterfish, the watchtower of the Arcane University and the port of Leyawiin put the hero on the thing before the door, a hero dry and at its height, and he can go back in

## Symptom, seen in the game

Full RU d62. The balcony door, run d62rudoors75a: «Дверь открыта. Использован: Ключ от поместья «Хиллридж».» Then the hero stands on the ground, 7430 units high, the marker of the door is 7641.2. Run d62rusurvey75b puts him on the marker of every door that stands high over the ground, by `player.positionworld`, which goes through the same placement as a door, bug 327. [The table](../testcases/reports/2027-01-02_coord75.md#arrivals).

## Root cause

Behind a door the game sets everybody down on its navigation mesh, 497E050, read in [bug 327](327_DONE_komp_anvil_exit.md#the-second-position-write). The mesh was made for the world of the game. A quay, a deck, a tower or a balcony a plugin has placed is not on it, so the hero goes to whatever lies below. At the balcony nine rays, by the eye and by the collision profile of the hero's own capsule, met a solid floor at 7603, trial/floor_at.lua.

Since 29 December KrinikAnvilDock kept two such places, both quays of the inn of Anvil, as a list with measured points. The list was the fault: it repaired the example. Its second weakness, found by audit79: the third door of the same inn, 004DFA, has its marker 2.25 cm lower, the list did not know it.

## The fix

github/mods/KrinikAnvilDock, landing.hpp holds one rule in place of the list. When the game wants to put the hero more than 150 cm below the door, and a thing a plugin of the pack has placed carries him right there, he stays. The floor is looked for from 10 cm above the marker to 100 cm below it, with the collision profile and the height of his own capsule. From a marker that hangs high he is set 2 cm over the floor. What the game itself has placed is on the mesh already, there the game decides. Nothing runs per frame, the rule is asked once for an arrival.

testcases/tools/anvil_dock/production.cpp compiles the header of the pack itself: four measured arrivals with a small, a usual and a tall hero, walls, steep roofs, other things, no floor. tools/pack050/home_update.py has the row dock_update. [komp_arrivals.py](../testcases/tools/komp_arrivals.py) names every door of a pack whose arrival stands high, 40 of 70.

- [x] seen in the game on d63, [Full RU](../testcases/reports/2027-01-02_coord75.md#doors): the third door of the inn of Anvil, which d62 did not know, and 004E85, the Slaughterfish, the southwest watchtower, the house and the ship in the port of Leyawiin, and the balcony, each by its real door, dry and at its height
- [ ] **Not seen, S3:** d64 remembers the door for 15 seconds and sets the hero on the thing that comes, KrinikAnvilDock build 4. In four arrivals the house was there at once, so the branch has waited and ended only, [runs](../testcases/reports/2027-01-02_coord75.md#late). What it is for: when the world outside has not been loaded yet, the log says «nothing under him», the house comes a moment later and the hero stands before the front door. Seen once, the room entered by `coc` from far away. KRINIK named the cause at 11:22. By the way of a player, in through the front door and out onto the balcony, he stands on it, gap 54.70, kept 1. A player meets it behind a load of a save made inside the manor. Idea: remember the door point when nothing is under him and set him up as soon as the thing is there, as long as the loading screen lasts and he has not moved

TWINS: komp_arrivals.py over all seven plugins with new places. Followers and other people go through the same placement and are left to the game.

<a id="the-lighthouse"></a>
## The lighthouse of Leyawiin, 2 January 2027, 12:34 to 12:47

**Symptom.** Full RU d64, d64ruowners76a. The hero leaves the bought lighthouse, 25,000 gold, by the rear door 004B17 and lies in the sea, three times of three: once behind a `coc` into the room, twice after an entry from the street by the front door 0074BF. Inside he was set beside the rear door by a console line, the two doors are 69 m apart. Found by door_walk.py, which had not reached this door on d63, the key was missing in its prompt.

**What it was not.** KRINIK asked at 12:43 whether the travels of the stand are to blame, the world may not have warmed up. So I thought too. trial/floor_watch.lua looks every 50 ms: at 12.12 s the hero stands on his marker, 299 units, and the landing 287 is there. At 14.33 s he is 250 units aside, 3.6 m, 54 lower, the landing is still there, then he falls into the sea. `.work/audit80/floor76.log`.

**Root cause.** The game moves everybody onto its navigation mesh behind a door, [as above](#root-cause). Here the next piece of the mesh lies beside the landing over the sea. The rule looked at the depth alone, more than 150 cm, and let a place aside pass without a word, so MSPR.log has no line of this arrival. The offline case even said so: «a step aside or down is the business of the game». audit80 came to the same early return by himself, 12:47.

INTENT: code keeps the door only when the game goes down by more than 150 cm; the player stands on the landing before the door; bug 353 says «puts the hero on the thing before the door, dry and at its height».

**The fix, build 5.** The place of the game is refused when it lies on another floor or when no floor is under it, asked with the capsule of the hero. Only then the door is looked at, and it holds when a thing of a plugin carries him there. With a floor under the place of the game nothing is touched, so benches, beds and the doors of the game keep their ways. And a door with nothing under it waits for its floor also when the game has left the place as it is, its mesh has not come yet either.

- [x] production.cpp against the header of the pack, the measured lighthouse is a case
- [x] the real door 004B17, d65 and d66, [runs](../testcases/reports/2027-01-02_coord76.md#lighthouse), and four more doors with a control, [d66](../testcases/reports/2027-01-02_coord76.md#doors66). About twenty high arrivals are proven by the rule and not by a walk of their own
- [x] the wait catches the hero, «late arrival: set on it», seven times on d65. Build 6 no longer gives up at the first thing that is unfit, the bridge of the capital
- [ ] hardening, 0.7.0, by audit80 and the log of d66: a contact whose record MSPR does not know yet, «no placed thing», ends the question at once. Where the place of the game has no floor the wait could begin there too
- [x] a save made inside the manor, loaded as the first thing of a new game, then the balcony, and a save made on the landing of the lighthouse, Full EN d66, [both stand](../testcases/reports/2027-01-02_coord76.md#cold)

## Decisions made without the owner

The module keeps its name, KrinikAnvilDock, though it serves every door now: it was never published, and a new name would touch the lists of both languages for nothing a player sees.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: a door that leads onto something a mod has built sets the hero on it.
- Where: pack 0.6.0.
- How verified: eleven real doors, [d63](../testcases/reports/2027-01-02_coord75.md#doors), [d66](../testcases/reports/2027-01-02_coord76.md#doors66), and a cold load, [Full EN d66](../testcases/reports/2027-01-02_coord76.md#cold). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: a house that comes after the hero, and a contact without a record, [idea 57](../ideas/oblivion/57_late_house_behind_a_door.md).
