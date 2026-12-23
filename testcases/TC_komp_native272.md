# Test cases 272 · Two wolves with records of their own

> **Created:** 2026-12-23 03:12 +03:00 Minsk · by the seat `creatures`
> **Parent:** `plans/NEW_native_birth.md` of `feature/creature-generator`, «The run that decides»
> **Status:** [NOT-TESTED] in the game. Offline check green, the command is ready
> **Outbound:** [runner](tools/komp-scene/actor272/run.py) · [probe](tools/komp-scene/actor272/native272.cpp)

**Command:** `python -B -X utf8 testcases/tools/komp-scene/actor272/run.py go n1`, lock `kumm-creatures`, 20 minutes, two starts of the game. The probe goes into `OBSE/Plugins` and out again, saves and settings come back and are compared by `komp_run.ps1`.

**Basis.** The owner's control pair: a wolf of level 9 with 84 health and one of level 37 with 308, a wound of the first does not touch the second, both are the same after a restart.

| # | Case | Expected | Status |
|---|---|---|---|
| N1 smoke | CreateFullActorCopy of a wolf twice, the probe writes levels 9 and 37 into the copies | Two bodies BP_Wolf with a mesh, not hidden, frame `born.webp` | not run |
| N2 smoke | First reading in the call of the factory | Level 9, 84 health, 220 fatigue, skills 43 23 43. Level 37, 308, 640, 99 79 99 | not run |
| N3 | Two copies | Two different records | not run |
| N4 | Six health off the first | 78 and 308 | not run |
| N5 | Quicksave, quit, start, Continue | The records are read with levels 9 and 37 before any command | not run |
| N6 | The same creatures after the cold start | 78 and 308, wolf bodies with a mesh, frame `cold.webp` | not run |
| N7 | Number of wolves near the hero | Three: the copied one and the two, no fourth | not run |

**What would refute the path:** no body or no mesh in N1 or N6 although the log says `links 5` · another number in N2 · numbers that grew in N6 · a wolf lost or doubled in N7.

**Not covered here:** items, a real hit, behavior in a fight, F9 in the same game, death and a new population, persons, levels with values above 255 or 65535, cost. They follow when this pair stands.

Hygiene, 23 December 2026 03:12: `run.py check` connects four calls on a private copy of the game file, refuses a foreign call without a change, refuses a second connection, writes the numbers of both levels and leaves the species as it was.
