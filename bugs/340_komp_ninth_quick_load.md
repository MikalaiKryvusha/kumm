# Bug 340 · Quick loads in a row end the game

**Status:** 🔴 OPEN, holds 0.6.0. The place is read in the executable, the plan below is next, no repair is written yet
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
| d47ruloads68f, 68g | every mod in and a counter of ours beside the plugins, KrinikPairProbe | none in 30 and 45 | |

Six falls in 60 loads. The counter of ours changes nothing but the time a command takes, and 75 loads held, which would come by chance once in two and a half thousand. **So a small delay hides this fault. That a series holds without one mod or another says nothing about that mod, and a series that holds with a repair says nothing about the repair.** The breath is no suspect any more.

Four of six falls are commands of the old engine for an actor whose memory belongs to somebody else already. In fall j it began with a table of another class and had no class of its own, in fall e it was a row of numbers.

## Root cause

Read in the executable on 1 January 2027, [the notes](../researches/oblivion/quick_load_crash_340.md#the-protection-of-a-paired-actor). What is not seen in the game yet is named.

1. Every thing lives twice, in the old engine and as an actor of Unreal. A pair holds both, +0 the thing, +8 the actor, +10 paired, +12 cancelled, +14 users.
2. Making a pair, exe+4597470, writes the actor and puts the flag RootSet on it. The garbage pass never takes an actor with that flag, so a pair may use its actor at any time.
3. An old pair goes back to the store at exe+458F6D0 when its thing is gone, it is unpaired and nobody uses it. There, and once more in exe+4590880, the flag is taken off its actor. **Nobody asks whether a new pair holds the same actor by now.**
4. A quick load in the same place keeps the levels of Unreal and the actors the game has laid into them. The old pairs are let go and new pairs are made for the same actors. When the new pair comes first, the old one takes the protection away from it. *Not seen in the game yet, step 1 of the plan.*
5. An actor without protection lives on while its level lives. Once the level goes and a garbage pass comes before the command, the command finds strange memory. That is why it is rare and hangs on time.

The fault is one of the game. OblivionPerfFix 2.1.0 does not touch the flag of paired actors, read by help67 in all eight places that deal with pairs and levels, its guards catch an empty address and not a stale one. Whether 0.5.0 and the game without mods fall too has not been tried.

## Turned down

- The tree, the letter and everything done in Bruma: four falls without them.
- KrinikOblivionCellPacing as the one cause: fell with it switched off.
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

**Steps**

- [ ] 1. **See it before any repair.** KrinikPairProbe gets two counts: an old pair goes back while the component of its actor names another pair, and pairs in use whose actor has no RootSet. Ten loads. Zero in both refutes point 4 of the cause, then the plan goes back to reading and nothing is written.
- [ ] 2. **Cases first,** testcases/TC_komp_quick_load.md, out of the draft of help67.
- [ ] 3. **The repair.** One look in front of exe+458F6D0: does the component of the actor, its field +120, name another pair that holds the same actor. If so the old pair forgets the actor before it goes back, and the game's own code then leaves the flag alone. A pair holds windows of the menu too, so the look asks for the class of an actor first, as the game does at exe+458F736: the counter without that question fell in the main menu, d47ruloads68h. Every other way stays as the game made it. No tick, no list of our own, no thread.
- [ ] 4. **Its home.** A plugin of its own or KrinikOblivionCellPacing, which already works in the same queues, decided by [the list of owners](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) and by what Fixed Vanilla can carry, it starts without OBSE.
- [ ] 5. **The test outside the game** on a copy of the executable: the known bytes, a spoiled byte switches it off, a pair of its own is freed as before, a pair that was followed keeps the flag. Each test fails on the version without the look.
- [ ] 6. **In the game,** criteria 1 to 4, on the next build with the other repairs of the day.
- [ ] 7. **The strict review,** round after round until one is clean, house rule 63, point 0. Then the word to KRINIK.
- [ ] 8. **LTSharpe** gets the finding for his fix, when KRINIK allows it: Fixed Vanilla and the players without our pack would have it from him.

**Risks**

1. The new pair is made on one thread while the old one goes back on another, between the flag and the field +120. The counter writes down the thread of both. If they differ, the look is made under the lock the game itself uses for its pairs.
2. An actor keeps its protection for ever and the world fills up. Criterion 4 measures it, and the last pair always takes the flag off, step 5 proves it.
3. Another way to the same crash stays. Criterion 1 asks for the protection of all pairs and not for the falls alone.

## Decisions made without the owner

None yet. His order of 20:29: [an audit of the code and the repair](../PROJECT_HISTORY.md#if-confirmed). His word at 22:09: [a check, and no protection taken off too early](../PROJECT_HISTORY.md#plan-before-code).

## Links

[The reading of the executable](../researches/oblivion/quick_load_crash_340.md) · [the review of our Lua modules](../researches/oblivion/lua_load_audit_340.md) · [shift 66](../testcases/reports/2027-01-01_coord66.md) · [shift 67](../testcases/reports/2027-01-01_coord67.md) · [bug 335, hidden twins](335_komp_hidden_twins.md)
