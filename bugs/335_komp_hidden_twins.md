# Bug 335 — things of plugins stay behind hidden when the hero leaves, and are made anew when he comes back

1 January 2027 · d39 Full RU. [Manor recovery](../testcases/reports/2027-01-01_coord59.md#paid-homes). A quick load outside the house followed by a visit to TestMegan03 gave 779 duplicate references and a refusal of near on 645E. Via exterior Tamriel and back to the same house the census returned zero duplicates and both transfers succeeded. Keep the guard. This establishes a test route only.

**Status:** 🔴 OPEN, research only
**Severity:** S2 · **Fixing:** after 0.6.0, unless the walk below shows that it costs a player frames or memory he feels
**Version/build:** Steam 1.512.105.0, Full RU d33 with OblivionPerfFix 2.1.0 · **When/context:** 1 January 2027, run d33rupacing56b, found by coordinator 56 while KrinikOblivionCellPacing was tested

## Symptom

A reference a plugin has placed owns two or three actors in Unreal. All but one are hidden and not being destroyed. The player sees nothing of it.

## Repro

1. Disposable hero, `go cow Tamriel 4 2`, then `jump player.positionworld 16200 43500 320 0 Tamriel`.
2. `lua_once.py RUN N .work/coord56/twins.lua`.
3. The same two steps once more.

| Visit to the inn | Actors | References with more than one |
|---|---|---|
| after a load there, nothing before | 1823 | not asked, 1114 things of Empire Heart |
| after the first return, our module on | 2469 | 812, of them 799 of Empire Heart |
| after the second return, the module switched off | 2904 | 824, the door 6C00494D now has three |

Again on d34 without our module, run d34ruherd56a, `go cow Tamriel 4 -2` and back to `4 10`: 1299 actors, then 2518, then 3401, 813 references with two and then three.

A quick load in the same place does it too, d35rupace57a at 03:57: 615 statics of Empire Heart before, 1230 after, 1090 references with one shown and one hidden actor each, none with two shown, none missing.

Others of the pack are among them, 23, 17, 10 and 4A, so 0.5.0 has it too.

## Forensics

- bHidden is true for the old ones, IsActorBeingDestroyed false, the distance between old and new is 0.
- A load of an interior and back clears all of them.
- The frame on the game thread did not grow, 22.9 and 23.0 ms with 1917 and 2438 things. So it is memory and not time, as far as seen.

## Root cause / Hypotheses

A thing of the game returns with its level, its actor is a part of it. A thing of a plugin is spawned into the persistent level. When its cell leaves, the pairing lets it go and hides it, nobody destroys it before the world ends. Not read in the executable yet.

## Fix plan

1. Walk, do not jump, past the inn and back five times, private memory and twins after each round. Jumps may be the special case.
2. Read what the unpairing does with an actor that no level owns, the record map in exe+472EFB0 and AltarActor_EndPlay exe+4829C10.
3. Tell LTSharpe when a walk shows it.

## Decisions made without the owner

It does not hold 0.6.0. Sent as [issue 137](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/137) by the word of KRINIK at 03:36. KRINIK was told on 1 January 2027 at 03:28.

## Links

[Report](../testcases/reports/2027-01-01_coord56.md) · [the queue of a cell](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md#the-queue-of-a-cell)
