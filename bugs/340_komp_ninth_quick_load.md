# Bug 340 · Quick loads in a row end the game

**Status:** 🔴 OPEN, holds 0.6.0. Seen: things in use lose their protection, and a command then meets foreign memory. Not proven: who takes it off. A repair is drafted and NOT in any build
**Severity:** S1, a crash · **Fixing:** coordinator 68, in this session, ticket, plan, cases, code, run, review, in the order [KRINIK asked for at 22:10](../PROJECT_HISTORY.md#plan-before-code)
**Build:** Steam 1.512.105.0, Full RU SynthVoiceRu, the unreleased 0.6.0, d47 e3451eb34180, OblivionPerfFix 2.1.0 · **Environment:** Windows 11, the machine of KRINIK, a disposable hero · **Evidence:** .work/coord66/crash, .work/coord67/crash_a, crash_b and the folders *.crash of the runs in the table
**Found:** 1 January 2027 at 20:00 Minsk, run d47ruletter66b, question 2 of the strict audit · **Ticket:** [issue 53](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/53)
**Fix accepted when (observable):** see the criteria that open the plan

## Description

The player loads the last quick save again and again, as one does in a hard fight. After several loads the game closes to the desktop behind the loading screen. Nothing is lost in the save.

## Steps to reproduce

1. Stand at the Broken Barrel in Empire Heart, in front of the Imperial City, and make a quick save.
2. Load the quick save.
3. Wait five seconds after the picture is back and load it again, up to twenty times.

The same by machine: `bash .work/coord68/series5.sh d47ruNAME 30`, five minutes from the start of the game to the free lease.

## Expected result

Every load ends in play, as many times as the player likes.

## Actual result

With the whole pack about one load in ten ends the game, in the first frame behind the loading screen. The report says ACCESS_VIOLATION on the game thread.

## Forensics

| Series | What was different | Fell on load | Place |
|---|---|---|---|
| d47ruletter66b, 20:00 | 22 minutes of play before it, Bruma among them | 9 | the garbage pass, FAnimNode_RigidBody |
| d47ruloads67a, 20:22 | a fresh game | 5 | exe+47370D0, Unpair_Pre_Placed_Actor |
| d47ruloads67b, 20:32 | KrinikOblivionCellPacing off | 7 | exe+67CC183, a child of a NiNode |
| d47ruloads67e, 20:58 | begun with the save at the inn | 5 | exe+47341AF, Detach()_Disable_Actor |
| d47ruloads67j, 21:32 | the same again | 18 | exe+47341AF |
| d47ruloads68a, 21:42 | 5 s between two loads in place of 12 | 16 | exe+47341AF |
| 67c, 67d, 67f | Lua mods taken out by UninstallMod before the first load | none in 25, 25 and 25 | |
| 67g, 67h | the breath as a mod out, or a harmless mod out | none in 15 and 15 | |
| d47ruloads67i, 21:32 | KrinikOblivionBreath off on the disk | none in 25 | |
| 68f, 68g, 68i, 68k to 68o | every mod in and a counter of ours beside the plugins, KrinikPairProbe | none in 207 loads | |
| d47ruloads68j, 22:24 | every mod in, the light counter | **5**, the loss seen | exe+49588E8, called by Detach()_Disable_Actor |

Six falls in 60 loads. The counter of ours changes nothing but the time a command takes, and 75 loads held, which would come by chance once in two and a half thousand. **So a small delay hides this fault. That a series holds without one mod or another says nothing about that mod, and a series that holds with a repair says nothing about the repair.** The breath is no suspect any more.

Four of six falls are commands of the old engine for an actor whose memory belongs to somebody else already. In fall j it began with a table of another class and had no class of its own, in fall e it was a row of numbers.

## What is known, and the hypothesis

Read in the executable on 1 January 2027, [the notes](../researches/oblivion/quick_load_crash_340.md#the-protection-of-a-paired-actor). The code that falls belongs to the game, to the layer between the old engine and Unreal. Whether the game falls without mods, or 0.5.0, has not been tried. Points 2 to 4 are a hypothesis, read and **not confirmed by the measurement below**.

1. Every thing lives twice, in the old engine and as an actor of Unreal. A pair holds both, +0 the thing, +8 the actor, +10 paired, +12 cancelled, +14 users. RootSet on the actor protects it from the garbage pass while the pair lives, exe+4597470.
2. A pair nobody needs goes back to a store, a list of free pairs. exe+458F6D0 looks whether +0, +10 and +14 are empty and then gives it back. The look is made without the lock of the store, which the giving out, exe+4590720, and the putting back, exe+4590880, both take at store+40. The game thread and the thread of the old engine both call it.
3. Two threads that let go of the same pair in the same moment both see it empty. It goes into the list of free pairs twice, and nothing there notices. From then on one pair serves two things, and the one that goes takes the protection of the other away, or the list leads into memory that is none of its own.
4. Under the lock the game walks through all living pairs for each one that goes back. The more things stand in the world, the longer the second thread waits with its look already made, so a pack with more things falls more often.

**Seen in the game,** run d47ruloads68j, a fall on load 5: two pairs in use, 2A0 bytes apart, without protection in the same frame, the memory of one actor already somebody else's, no end of an actor before it. Ordinary play never showed one, 0 of 1.9 million commands.

**Measured against the hypothesis,** d47ruloads68n: the first thread waited 10 µs behind its look, the second was to be counted. 8,000 pairs went back in 8 loads from two threads, **none came twice.** With 200 µs, d47ruloads68o, 13,000 in 12 loads, none either. **So points 2 and 3 are refuted as the cause,** the look without a lock is a flaw that did not show.

## Turned down

- The tree, the letter and everything done in Bruma: four falls without them.
- KrinikOblivionCellPacing as the one cause: fell with it switched off.
- A new pair made before the old one of the same actor has gone back, my first reading of the cause: 60,000 pairs went back in 57 loads and none took the protection from another.
- KrinikOblivionBreath as the cause: the series that spoke for it held for want of a delay, see above.
- Memory: 23 to 27 GB in every series, no jump before a fall.
- The address is not cleared at the end of an actor: my first reading at 22:07. The protection makes that end impossible while the pair lives, so clearing it would treat the sign and not the cause.

## Plan: an old pair leaves the protection to the new one

**Goal vector.** Avoid: a pair that is in use names an actor the garbage pass may take. The player can load as often as he likes.

**Acceptance criteria**

1. The invariant.
   - Situation. Full 0.6.0 with every mod, the hero at the Broken Barrel, the quick save loaded ten times.
   - Action. The counter asks all pairs in use whether their actor still has its protection.
   - Result. Without the repair the count is above zero behind at least one of the ten loads, with the repair it is zero behind every load.
   - Check. `RUN.probe.log`, line `unprotected`, Scale pairs · Meter KrinikPairProbe · Target 0.
2. The crash.
   - Situation. The same place, the whole pack with the repair, no counter of ours in the game.
   - Action. The quick save is loaded fifty times in a row, in two starts of the game.
   - Result. Both starts reach the fiftieth load.
   - Check. The last line of both `RUN.loads` reads `all 50 loads passed`.
3. The feature stays whole.
   - Situation. The same hero after fifty loads.
   - Action. He opens the door of the inn, takes a thing off a table, leaves by the gate and comes back.
   - Result. Every thing stands once, opens and is solid.
   - Check. The cases in testcases/TC_komp_quick_load.md, each with its words out of the running game.
4. The cost.
   - Situation. The lap round the Imperial City at the pace of a hero.
   - Action. The lap is flown with the repair and without it.
   - Result. No more hitches and no more frames over 50 ms than without it, and the private memory behind fifty loads is within 1 GB of the run without it.
   - Check. `.work/coord56/laps.py` and the GB column of `RUN.loads`.

**Steps,** as they stand at 23:00

- [x] 1a. Two explanations tried and refuted, [the report](../testcases/reports/2027-01-01_coord68.md): a new pair before the old one, two threads at one pair.
- [ ] 1b. **The eye.** `bash .work/coord68/series5.sh d47ruNAME 45 probe=eye`, compiled and not run yet. A thread of its own walks the game's own list of living pairs, store+70, once a millisecond and writes LOST with the thing, the class and what went back in those milliseconds. The game thread keeps its pace, so the fault may show without a fall. Then read who touched that actor.
- [ ] 2. **Cases:** testcases/TC_komp_quick_load.md, written. F1 to F3 speak of the refuted repair and change with the next one.
- [ ] 3. **The check in front of a command, for 0.6.0, whatever the cause.** It rests on what was seen, and KRINIK has heard that it comes at once, 22:59. When a command of the old engine runs, all pass exe+4590FF0 or the step of a cell queue, and the actor of its pair is no object any more, its row in GUObjectArray names another one, the pair forgets the actor, pair+8 = 0. The game and the 44 guards of OblivionPerfFix step over an empty actor by themselves, and the pair then goes back in the usual way. A living actor is left alone: 0 of 1.9 million commands in ordinary play met another one.
- [ ] 4. **The ban,** once 1b has shown who takes the protection off: there, at its source.
- [ ] 5. **Its home.** KrinikOblivionCellPacing works in the same queues and has a fixture for spoiled bytes, .work/coord68/draft/repair1.py shows how a second part with an install of its own goes in beside the pacing. Fixed Vanilla starts without OBSE and gets it through LTSharpe alone.
- [ ] 6. **The test outside the game,** then criteria 1 to 4 in the game, then the strict review, house rule 63, point 0.
- [ ] 7. **LTSharpe** gets the finding when the cause is proven and the repair is seen, [his question of 22:48](../PROJECT_HISTORY.md#finding-for-ltsharpe). He has not yet said yes to sending.

**Risks**

1. The new pair is made on one thread while the old one goes back on another, between the flag and the field +120. The counter writes down the thread of both. If they differ, the look is made under the lock the game itself uses for its pairs.
2. An actor keeps its protection for ever and the world fills up. Criterion 4 measures it, and the last pair always takes the flag off, step 5 proves it.
3. Another way to the same crash stays. Criterion 1 asks for the protection of all pairs and not for the falls alone.

## Decisions made without the owner

None yet. His order of 20:29: [an audit of the code and the repair](../PROJECT_HISTORY.md#if-confirmed). His word at 22:09: [a check, and no protection taken off too early](../PROJECT_HISTORY.md#plan-before-code).

## Links

[The reading of the executable](../researches/oblivion/quick_load_crash_340.md) · [the review of our Lua modules](../researches/oblivion/lua_load_audit_340.md) · [shift 66](../testcases/reports/2027-01-01_coord66.md) · [shift 67](../testcases/reports/2027-01-01_coord67.md) · [bug 335, hidden twins](335_komp_hidden_twins.md)
