# Bug 340 · Quick loads in a row at the Broken Barrel end the game

**Status:** 🔴 OPEN, holds 0.6.0. KrinikOblivionBreath is the first suspect, the place in it is not found. Without it on the disk 25 loads hold, series i. With it they fall by load 9, but not when any Lua mod was taken out by UninstallMod before, series h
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
| d47ruloads67f, 21:08 | KrinikOblivionBreath alone out | none, 25 of 25 passed |
| d47ruloads67g, 21:15 | the breath out as a mod and the same code run inside the remote | none, 15 passed, then ended by me |
| d47ruloads67h, 21:22 | the breath in, MToCloseMap taken out by UninstallMod | none, 15 passed, then ended by me |
| d47ruloads67i, 21:32 | the breath off on the disk before the start, no UninstallMod | none, 25 of 25 passed |
| d47ruloads67j, 21:32 | the control again, every mod in | **18**, exe+47341AF |
| d47ruloads68a, 21:42 | every mod in, 5 s between two loads in place of 12 | **16**, exe+47341AF |

## Forensics

[The reading of the executable](../researches/oblivion/quick_load_crash_340.md) by release66. The reports lie in .work/coord66/crash, .work/coord67/crash_a and crash_b.

| Fall | Thread, place | What was broken |
|---|---|---|
| 66 | game thread, the garbage pass, FAnimNode_RigidBody, the contacts of a particle | the pointer 00000000**3F800000** |
| a | game thread, first frame behind the load, command Unpair_Pre_Placed_Actor, exe+47370D0 | the actor of the entry is no actor any more, a call to 0 |
| b | thread of the old core, 83 ms before the screen opens, a child of a NiNode, exe+67CC183 | the pointer 0000022E**3F800000** |

Two of three broken pointers carry 3F800000 in their lower half, the number 1.0 as a float. That speaks for somebody who writes 1.0 into memory that is no longer his. It is a hypothesis until the writer is caught.

**How much a clean series says.** With every mod in six falls in 60 loads, on 9, 5, 7, 5, 18 and 16, so about one in ten. 25 clean loads come by chance in one series of eighteen, 15 in one of six. Count loads, two series of 25 at the least for a verdict.

## Turned down

- The tree, the letter and everything done in Bruma: a and b fell without them.
- KrinikOblivionCellPacing as the one cause: b fell with the four calls of the game put back from the entry on, module56.py off.
- Memory: 23 to 25 GB in every series, no growth.

## Hypotheses, none proven

1. KrinikOblivionBreath together with something one UninstallMod changes for good: series i held 25 loads without it and without UninstallMod, series h 15 with both. At the inn it makes no breath and no drops, it only listens, so the fault sits in its hooks or in what they ask behind a load: three functions of VWeatherAudioPlayer, OnFadeToBlackBeginEventReceived, ready() half a second behind each event.
2. UninstallMod itself keeps the game alive, and the series compared two ways of starting. Read by help67 in LuaMod.cpp 30afe5ff: for all mods it clears the waiting calls of NotifyOnNewObject once, line 6160, tells every C++ mod that a Lua mod has stopped, 5939 to 5971, and takes a whole group of blueprint hooks away with its first owner, 6092 to 6113. Series h took a harmless mod out, left the breath in and held. What UninstallMod changes for good is the best trace there is. Series i switches the breath off on the disk and takes nothing out.
3. Turned down in run g: a hook called beside the game thread. The three functions of the weather, both fades, the end of a load and ClientRestart all came on the game thread, 21:12:04.
4. The module only shifts the time, and the fault is one of the game or of OblivionPerfFix. Then the same series falls again with another module of the same weight.

## Fix plan

1. Done: the Lua mods leave the running game by UninstallMod, all of them, three of them, one of them.
2. The module comes back inside the remote in forms with one part left out each, .work/coord67/variants.py, `series3.sh RUN 25 out=KrinikOblivionBreath do=FORM`. Name the place.
3. Repair it, the breath and the drops stay as KRINIK likes them. Twenty five loads hold, twice, and the breath is looked at again in Bruma.

## Decisions made without the owner

None. His order of 20:29: [when it is confirmed, an audit of the code and the repair](../PROJECT_HISTORY.md#if-confirmed).

## Links

[Shift 66](../testcases/reports/2027-01-01_coord66.md) · [bug 335](335_komp_hidden_twins.md) · [the audit](../.work/audit65/audit.md)
