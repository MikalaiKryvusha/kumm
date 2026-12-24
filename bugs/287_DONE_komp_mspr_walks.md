# Bug 287 — two modules of the loader MSPR stop the game for 2 to 13 ms, three times a second

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 both repairs pass in the game with all neighbours, they stand in `0.4.6` since 24 December 2026 08:04, closed with its release
**Severity:** S2: every player of Full, from the first release with these modules on, all the time he plays
**Version/build:** Full 0.4.5, MSPRModMenu 1.1.2 of Mainspring Loader 0.6.0, [Nexus 5799](https://www.nexusmods.com/oblivionremastered/mods/5799), and MSPREnemyThreat 1.1.4, [Nexus 5805](https://www.nexusmods.com/oblivionremastered/mods/5805) · **When/context:** 2026-12-24 04:42 +03:00 Minsk, queue 3 of the audit of mods, seat lua046b
**Goal:** Maintain. All mods together stay under 1 ms in the worst frame of play, house rule 7.
**Fixing:** this session, pack 0.4.6, `feature/lua-one-thread`.

## Symptom

- **Expected:** a mod that has nothing to do costs nothing. All mods have 1 ms in the worst frame.
- **Actual:** the hero stands still in a wood by day, no menu, no enemy. In 40 seconds 115 frames carry more than a millisecond of these two modules, the worst 11.2 ms. In a fight with three wolves 108 frames, the worst 13.6 ms.

## Measured in the game

Run r8a of the seat game045b, Full RU 0.4.5 c7, hidden desktop, the clocks the libraries keep themselves, read from outside by `komp_mspr_cost.py`. A call is one frame for the page and one update for the labels, eleven in a second.

| Part | Calm, 40 s, 55 frames a second | Fight, 40 s, 54 frames a second |
|---|---|---|
| the Mods page, closed | median 9 us, 76 calls of a millisecond and more, worst 5.2 ms | median 10 us, 72 calls, worst 7.3 ms |
| Enemy Threat, names and levels | median 172 us, 39 calls, worst 11.2 ms | median 173 us, 36 calls, worst 13.3 ms |
| Enemy Threat, the bars themselves | 47 us a frame, 1 call | 68 us a frame, 1 call |
| Quickbar | 25 us a frame, none | 25 us a frame, 1 call |
| all of it in one frame | 361 us on average, 115 frames, worst 11.2 ms | 408 us, 108 frames, worst 13.6 ms |

## Root cause

Both ask the loader for objects of a class, `forEachObject`. That function walks through every object of the game.

- **The Mods page,** 10320: while no menu of the player is up it writes a line «diag: no player menu up» for its author. For the word `live=` in it, it looks for the menu once in 30 frames, 11FE0. Nobody else reads the answer. After 30 different lines it stops for good, by the branch at 10511.
- **Enemy Threat,** 15950, at 1614B: once in 1000 ms it looks through all creatures, `VPairedPawn`, for those whose property `IsSummon` is set. Creatures the hero has called get a green bar. The human class has no such property, the log says so in every run.

The author has not repaired either: the notes of Enemy Threat 1.1.5 and of the loader 0.6.1, both of 13 December 2026, name nothing of the kind.

## Fix

- [x] **The Mods page:** the branch at 10511 is always taken, `0f 8d` becomes `90 e9`, two bytes. The author's own way out from the first frame on. Step `mods_page` in `tools/pack050/mspr_bytes.py`, f6c58cd.
- [x] **Enemy Threat keeps its green bars.** KrinikOblivionHUD build 3, `actors.hpp`, takes the place of `forEachObject` in the table of the loader. A question for a class of actors is answered from the list the game keeps itself, `GetAllActorsOfClass`. Every other question goes the author's way. No library of the author is changed for it, and every other module of the loader gains too.
- [x] The run in the game, 24 December 2026 07:48 to 08:03, [report](../testcases/reports/2026-12-24_komp046_walks.md): 133 of 2938 frames with a stop of a millisecond and more became 0 of 2975, the worst 7.9 ms became 0.6 ms, the page of the mods opens. [Cases](../testcases/TC_komp_mspr_walks287.md).
- [x] The green bar of a summoned creature, seen on 24 December 2026 at 08:29 with the repaired library, [still](../testcases/reports/2026-12-24_komp046_summon_bar.webp). The walk is there for this alone.
- [ ] A word to the author, on the page of the mod, is Nikolai's to give.

**Not taken:** a longer pause between the walks, the stop stays as long as it was, only rarer · no walk at all, the green bars go · Enemy Threat out of the pack, Nikolai's word and not needed when the repair holds.

**TWINS:** searched the 10 modules of the loader in Full for calls of `forEachObject`, place 58 of its table. Enemy Threat has three more, 11420, 125F0 and 35F80. The Mods page has it in four other functions, 11800, 12090, 2DCC0 and 2F650. In play with the page closed none of them showed: of its sixteen timed parts the search of the menu alone was heavy, 429 frames looked at one by one. Quickbar has one, 1A9D0, and none of its 501 passes in the two measurements took longer than 1.1 ms. Bow Undraw and Resource HUD have none. Ours: `HudObject` in the common header, once, and again every 5 seconds while the HUD is lost. The libraries of OBSE64 do not know this table. The scripts of UE4SS have a search of their own, `FindAllOf`, and stand in queues 4 to 6 of the epic.

**Hygiene:** 23 tests of the composer pass, the new branch is read as an instruction and ends at 10C7F as the old one did. `test_hud_actors.py` runs the short list against a stand-in of the loader, five broken versions fail it. **Functional run:** two starts on Full RU 0.4.5 c7, the clocks of the libraries read from outside, the stills looked at, two more starts for the green bar, W9.

## Decisions made without the owner

The repair of Enemy Threat sits in KrinikOblivionHUD and not in a module of its own: it is the one that knows the world and the interface already.

## Links

[Card 5799](../ideas/oblivion/nexus-5799.md) · [card 5805](../ideas/oblivion/nexus-5805.md) · [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · [plan 181](../../OblivionRemastered/plans/181_DONE_komp046.md)

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The closed Mods page and the lists of actors no longer walk through every object of the game.
- Where: pack 0.4.6.
- How verified: [Report](../testcases/reports/2026-12-24_komp046_walks.md), before and after on one stand.
- Not covered: a word to the author on the page of the mod is Nikolai's to give.
