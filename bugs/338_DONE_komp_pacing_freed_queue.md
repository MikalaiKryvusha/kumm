# Bug 338 · KrinikOblivionCellPacing writes into a deleted queue and gives a village four times its time behind a pause

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** repaired on 1 January 2027 in 0.1.1 build 2, in d40, laps in [the report](../testcases/reports/2027-01-01_coord60.md#laps). Severity S2, never published. Found by the one independent reviewer of the batch, .work/coord60/review.md.

INTENT: the module spreads the things of a new cell over frames and changes nothing else. Its comment says so, the code wrote once into memory the game had given back.

## Forensics

1. **The deleted queue.** RunSession exe+4591010 answers 4 when the last command of a queue was the end. On that way exe+45910fe calls exe+4596C30, which takes the queue out of the table and deletes it, 98h bytes. The runner notes the answer and comes to our second call. after() then wrote the limit 3 to queue+80h. Read in the executable of 1.512.105.0 by me and by the reviewer.
2. **The pause.** `since`, the begin of a wait, was cleared only by a queue that ended 250 ms after the last wait. A village whose queue ended one frame after its wait left it standing. The next cell counted the quiet time as waiting. The allowance of the first frame there: 12.6 ms of work after 5 s, 18.6 after 12, 4.2 is right.

## Repair

- after() reads the answer first and leaves a queue with answer 4 alone. The two places of the game this rests on are checked at the start like the others, an unknown one keeps the module off.
- next() ends a wait when 250 ms have passed without unfinished work. The line of the log about the former wait is written there, it got lost in the same case before.

Hygiene: test_deleted_queue and test_pause in the folder of the module, 8 of 8. Each goes red when its own repair is taken back, .work/coord60/mutants_pacing.py.

TWINS: searched main.cpp for other uses of the queue behind the run, none. The other native modules of ours do not hold an object over a call of the game, by the reviewer.

## Decisions made without the owner

None. The module was ordered by KRINIK on 1 January 2027, 03:37, this is its repair.

## Links

[The mechanism](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md#the-queue-of-a-cell) · [cases](../testcases/TC_komp_cell_pacing.md) · issue 50

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the pacing of cells writes into no queue the game has deleted and counts its waits rightly, 0.1.1 build 2.
- Where: pack 0.6.0.
- How verified: [the laps](../testcases/reports/2027-01-01_coord60.md#laps). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
