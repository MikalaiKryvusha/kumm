# Bug 349 · The Russian journal asks for three blue elixirs where the Mages Guild of Bravil wants one

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d59 and seen in the game, closed with the release · **Severity:** S2 by audit77, the notes of 0.6.0 promise that the box takes exactly the number of the journal, and the player brews two for nothing
**Build:** Full RU with Mages Guild Infinitum, our translation since 4ed4f5f, up to d58 · **Found:** 2 January 2027, 08:04 Minsk, by audit77, round eight, .work/audit77/orders.log
**Fixing:** this session, coordinator 74
**Fix accepted when (observable):** order 13 reads «Гильдия магов Бравила заказала один синий эликсир» in the Russian journal, and the box of Bravil takes one

## Root cause

Our own slip: LOC_LE_InfiniteMageElixirDeliveryQuest_St13 was translated with the number of order 8. The English journal and the script say one.

## The fix

1. The source, tools/pack040/KrinikOblivionRussianLocalisation/MagesGuildInfinitum.json of the private repository.
2. tools/pack050/russian_update.py puts the line into the Russian table of Full. It refuses when the pack holds other words than the ones that were read or when the source says something else. test_russian_update.py, 4 tests on d58: one line of one language changes.

- [x] seen in the game, [Full RU d59](../testcases/reports/2027-01-02_coord74.md#order)

TWINS: testcases/tools/komp_text_numbers.py compares the numbers of all 16554 texts we translated, 2 January 08:07 — one was wrong, this one. The check is the guard of the class. The tables of the whole game, 74943 rows of d58, hold one more, in the translation of the game itself and in both editions: LOC_LE_DASanguine_STAGE10_LOG0 asks for level 2 where the quest of Sanguine wants level 8. Not ours, kept for 0.7.0.

## Decisions made without the owner

The line of Sanguine waits for 0.7.0: it is a mistake of the game's own translation and its repair changes Fixed Vanilla too.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the Russian journal asks for one elixir.
- Where: pack 0.6.0.
- How verified: [Full RU d59](../testcases/reports/2027-01-02_coord74.md#order). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: the line of Sanguine, a slip of the game's own translation, [idea 56](../ideas/oblivion/56_sanguine_level_in_russian.md).
