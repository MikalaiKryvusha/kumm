# Bug 340 · Quick loads in a row at the Broken Barrel end the game

**Status:** 🔴 OPEN, holds 0.6.0 until the cause is known, house rule 63
**Severity:** S1, a crash · **Fixing:** first work of coordinator 67
**Version/build:** Steam 1.512.105.0, Full RU SynthVoiceRu d47 e3451eb34180, OblivionPerfFix 2.1.0 · **When/context:** found on 1 January 2027 at 20:00 Minsk, run d47ruletter66b, question 2 of the strict audit

## Symptom

The hero stands at the inn of Empire Heart, a quick save, then one quick load after another. Within ten loads the game ends. The place in the code is another one every time, the moment is the same: the load itself or the first frame behind it.

## Repro

`trial.sh start RUN`, .work/coord67/inn.sav over quicksave.sav, `quick.lua load`, then `python .work/coord67/loads.py RUN 25 5 12`. The place is `player.positionworld 15400 43805 303 0 Tamriel`.

| Series | What was different | Fell on load |
|---|---|---|
| d47ruletter66b, 20:00 | 22 minutes of play before it, Bruma among them | 9 |
| d47ruloads67a, 20:22 | a fresh game | 5 |
| d47ruloads67b, 20:32 | fresh, KrinikOblivionCellPacing off | 7 |
| d47ruloads67c, 20:44 | fresh, 24 Lua mods taken out of the running game, all but the remote | **none, 25 of 25 passed** |
| d47ruloads67d, 20:54 | fresh, begun with the save at the inn, KrinikOblivionBreath, KrinikOblivionChristmasTree and KrinikWildlifeStages out | none, 25 of 25 passed |
| d47ruloads67e, 20:58 | the control: begun with the save at the inn, every mod in | **5** |

## Forensics

[The reading of the executable](../researches/oblivion/quick_load_crash_340.md) by release66. The reports lie in .work/coord66/crash, .work/coord67/crash_a and crash_b.

| Fall | Thread, place | What was broken |
|---|---|---|
| 66 | game thread, the garbage pass, FAnimNode_RigidBody, the contacts of a particle | the pointer 00000000**3F800000** |
| a | game thread, first frame behind the load, command Unpair_Pre_Placed_Actor, exe+47370D0 | the actor of the entry is no actor any more, a call to 0 |
| b | thread of the old core, 83 ms before the screen opens, a child of a NiNode, exe+67CC183 | the pointer 0000022E**3F800000** |

Two of three broken pointers carry 3F800000 in their lower half, the number 1.0 as a float. That speaks for somebody who writes 1.0 into memory that is no longer his. It is a hypothesis until the writer is caught.

## Turned down

- The tree, the letter and everything done in Bruma: a and b fell without them.
- KrinikOblivionCellPacing as the one cause: b fell with the four calls of the game put back from the entry on, module56.py off.
- Memory: 23 to 25 GB in every series, no growth.

## Hypotheses, none proven

1. OblivionPerfFix, it works in all three places: the pairing of references, the teardown of animation, the destruction of physics.
2. One of our modules or of the other authors, a write through a pointer kept over a load.
3. The game itself, by the hidden actors of [bug 335](335_komp_hidden_twins.md), 1100 more with every load.

## Fix plan

1. Take the parts out one after another by the same series: the Lua mods in the running game by UninstallMod, OblivionPerfFix by its own settings, the native plugins, last 0.5.0.
2. Halve the part that carries it. Name the writer in the code.
3. Repair it at its place, or tell the author with the proof. Twenty five loads hold, twice.

## Decisions made without the owner

None. His order of 20:29: [when it is confirmed, an audit of the code and the repair](../PROJECT_HISTORY.md#if-confirmed).

## Links

[Shift 66](../testcases/reports/2027-01-01_coord66.md) · [bug 335](335_komp_hidden_twins.md) · [the audit](../.work/audit65/audit.md)
