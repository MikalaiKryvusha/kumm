# Bug 345 · Mages Guild Infinitum: every box takes every order, order 19 takes one elixir of three, the staff of Shield is a staff of Open

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d57 and seen in the game, closed with the release · **Severity:** S2 by audit76. The staff costs the player his material, the boxes only make the errand pointless
**Build:** every Full pack with Mages Guild Infinitum by ColdTyrant (3734), both languages · **Found:** 2 January 2027, 07:03 and 07:16 Minsk, by audit76, the seventh round of the review, .work/audit76/delivery.txt, orders.tsv, staff.txt, staves-ru.tsv
**Fixing:** this session
**Fix accepted when (observable):** with order 19 the box of Cheydinhal says «Вам нечего доставлять.» and takes nothing, the box of Bravil takes three green elixirs and pays. An apprentice who chooses Alteration and Shield gets «Посох щита (ученик)»

## Root cause

1. aaElixirDropBoxScript, SCPT 0015E3: six boxes share it and it never asks which one it is. The quest names the city in the journal and in its targets. Order n belongs to box (n - 1) % 6 + 1.
2. The same script: «delivery == 9 || delivery == 19» asks for one green elixir, the journal of order 19 names three.
3. aaStaffCraftingAttenuatorScript, SCPT 001677: under «; Shield» the apprentice gets CraftAlteration02Type2, the line of «; Open» above it. 1 wrong of 90.

## The fix

tools/pack050/author_scripts.py of the private repository, the way of [bug 342](342_DONE_komp_duskfang_grows_as_dawnfang.md): his text has to give his own bytes, 841 and 9,517 of them, then it is repaired and compiled again. The compiler of KUMM learned for it: MessageBox, things in an expression, «1 ~» for a negative number, twelve functions and six skills. 325 scripts of the game compile to their own bytes, 182 before, none differently.

test_author_scripts.py runs the compiled bytes: 1,440 presses, 1,210 wrong before and none now, 90 staves, one wrong before and none now, five broken inputs refused.

- [x] the run of d57, [Full EN](../testcases/reports/2027-01-02_coord73.md#orders): Cheydinhal refuses, Bravil takes three of five, the staff of Shield is given

TWINS: audit76 walks all other scripts of the five guilds and of the pack, its report closes this line.

## Decisions made without the owner

A box of another city answers with the author's line «You have nothing to deliver.», no new text. The report to ColdTyrant is not written.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: each box takes its own order, the staff of Shield is given.
- Where: pack 0.6.0.
- How verified: [Full EN](../testcases/reports/2027-01-02_coord73.md#orders). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
