# Bug 340 · The ninth quick load in a row at the Broken Barrel ends the game

**Status:** 🔴 OPEN, holds 0.6.0 until the cause is known, house rule 63
**Severity:** S1, a crash · **Fixing:** first work of coordinator 67
**Version/build:** Steam 1.512.105.0, Full RU SynthVoiceRu d47 e3451eb34180, OblivionPerfFix 2.1.0 · **When/context:** 1 January 2027 20:00 Minsk, run d47ruletter66b, question 2 of the strict audit

## Symptom

`FMallocBinned2 Attempt to free an unrecognized block 000000003F800000` on the game thread, 3 s behind the ninth quick load. 3F800000 is the number 1.0: a float stood where the pointer of an array should be.

## Repro

One crash in one try, not repeated yet. `SEAT=coord66 python .work/coord66/loads10.py RUN 10` at `player.positionworld 15400 43805 303 0 Tamriel`: a quick save, then a quick load every 20 s.

| Load | private GB | actors with a record | references with more than one | frame, mean ms |
|---|---|---|---|---|
| before | 24.64 | 1758 | 2 | 25.7 |
| 1 | 24.40 | 2669 | 1107 | 21.1 |
| 4 | 24.62 | 5984 | 1107 | 22.9 |
| 8 | 24.23 | 10404 | 1107 | 24.0 |
| 9 | the game ends | | | |

Before it the same process had lived 22 minutes: the tree of Bruma with three trial trees, three made letters, a quick load in Bruma, four interiors, a clock of six days, killall twice.

## Forensics

.work/coord66/crash, the crash report of PerfFix and both logs. The stack: the garbage pass exe+102EEE9, 108CFE9, FA3851, FFAC7C, the destructor 28E04A0 (table 7344F88, the class has no name in komp_exe_class.py), 28DA510, 28E9B60, 351453C, 18F9FD0, then 18DF7D0 over an array of objects, 1A304A0, 18D2FC3, 18DF7D0, 1848ED0, E26500 FMemory::Free. Memory and frames did not grow.

## Hypotheses, none proven

1. The hidden actors of [bug 335](335_komp_hidden_twins.md), 1100 more with every load. 0.5.0 has them too, Empire Heart gives them their number.
2. A fault of the engine or of OblivionPerfFix in the order of destruction, which shows after many loads only.
3. Something of ours from earlier in the same process: the tree out of Lua, its trial copies, the library of the letter. The library writes nothing into objects of Unreal, and the tree had left with its world.

## Fix plan

1. Ten to fifteen loads at the same place in a fresh game of d47, without Bruma. It falls: 3 is out.
2. The same on 0.5.0, or on a build without Empire Heart. It falls there too: the fault is older than 0.6.0, tell KRINIK and LTSharpe, name how many loads it takes.
3. Ten loads in Bruma with the tree, and ten in a place without twins.
4. Name the class: the object of the pass stands in the crash report or comes from its table.

## Decisions made without the owner

None. He was told at 20:02 that nothing goes out before this is answered.

## Links

[Report](../testcases/reports/2027-01-01_coord66.md) · [bug 335](335_komp_hidden_twins.md) · [the audit](../.work/audit65/audit.md)
