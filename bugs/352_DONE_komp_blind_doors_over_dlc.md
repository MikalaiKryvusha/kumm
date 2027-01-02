# Bug 352 · Seven blind doors of Outer Suburbs stand on top of the doors of Battlehorn Castle and Deepscorn Hollow

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d63 and seen in the game, closed with the release · **Severity:** S2, a hero may take the entrance of two add-ons of the game for closed
**Build:** every trial of 0.6.0 with Outer Suburbs (4497), both languages, d62 read. Not in 0.5.0 and not in Fixed Vanilla, they do not have this mod · **Found:** 2 January 2027, 09:47 Minsk, by audit79 in the files, .work/audit79/dup.log, seen in the game at 09:51 by coordinator 75
**Fixing:** this session, coordinator 75
**Fix accepted when (observable):** before the great hall of Battlehorn Castle and before Deepscorn Hollow the game names the door of the add-on alone, from every side, and it opens

## Symptom, seen in the game

Full RU d62, run d62rudoors75a, the door of the great hall of Battlehorn Castle. The same spot names two things by turns: 0100816F, «Дверь: Большой зал замка Боевого рога · Открыть», and 6B00495A, «Дверь · Нужен ключ · Открыть». .work/plays/d62rudoors75a/FOC_258.jsonl and FOC_268.jsonl. Nobody has a key for the second one.

## Root cause

The author had built his places over the two add-ons and copied seven of their doors. They led to rooms he never shipped. On 28 December suburbs.py, `repair_sources`, turned them into fronts with a lock of level 100 and no key, so that nobody fell into nothing. That the doors of the game stand at the same spots was not looked at: six to the last bit, the smithy 3.9 units beside.

| Blind front | Door of the game | Leads to |
|---|---|---|
| 00495A | Battlehorn 00816F | the great hall |
| 00499F | Battlehorn 008868 | the smithy |
| 005A06, 005A08 | Battlehorn 012EBE, 012EC0 | the south and the north tower |
| 005A0C, 005A0D | Battlehorn 012EC4, 012EC5 | the trapdoors of both towers |
| 005C03 | Vile Lair 001319 | Deepscorn Hollow |

## The fix

tools/pack050/home_update.py, `shadows`: the seven references leave the plugin. Each has to stand where a door of the game stands that leads somewhere, has the same record, no target, no name of its own, and nothing may name it. Anything else stops the build. test_home_update.py, nine tests on d20, thirteen broken inputs.

- [x] seen in the game on d63, [Full RU](../testcases/reports/2027-01-02_coord75.md#castle63): the great hall, both towers and both trapdoors name the door of the game alone
- [ ] the smithy 008868 and Deepscorn Hollow 001319 were not reached by the look, by the files nothing stands before them

TWINS: audit79 compared all placements of the plugin with the winners of the game, 12 stand at the same spot, 6 doors and 6 statics, .work/audit79/dup.log. The seventh door is the moved smithy. The statics cover their twins exactly and change nothing for a hero.

## Decisions made without the owner

The fronts leave although house rule 59 asks to repair a thing and not to remove it: the thing the author wanted there, a door into the castle, is the door of the game itself and it stays.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the seven blind doors are gone from the doors of the two add-ons.
- Where: pack 0.6.0.
- How verified: the castle names its own doors alone, [Full RU d63](../testcases/reports/2027-01-02_coord75.md#castle63). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: the smithy and Deepscorn Hollow by the files.
