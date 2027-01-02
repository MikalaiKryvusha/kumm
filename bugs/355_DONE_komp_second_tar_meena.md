# Bug 355 · A man in Chorrol bears the name of Tar-Meena, whom the main quest sends the hero to

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d66 and seen in Full RU · **Severity:** S3, the quest works with the real Tar-Meena
**Build:** every trial of 0.6.0 with Outer Suburbs (4497). Not in 0.5.0 and not in Fixed Vanilla · **Found:** 2 January 2027, 13:17 Minsk, by audit81 in the files, round twelve, .work/audit81/audit.md
**Fixing:** this session, coordinator 76
**Fix accepted when (observable):** in d66 the man by the chair in the house of Chorrol Grove is called «Аргонианин» and Argonian, and Tar-Meena of the Mystic Archives keeps her name

## Symptom

The journal of the main quest says «Возможно, стоит искать совета у Тар-Мины.» In the house of Chorrol Grove, door 0052D5, a man by the chair 0057E2, reference 005FDF, is called Тар-Мина and has none of her answers: 35 questions of the dialogue ask for the woman 034EB2, none for him.

## Root cause

suburbs.py builds the people of the new villages out of test persons of the game and gives new names to those the author lists. This one, 00775B, K4497_TESTArgonian, was not in that list, and the game itself keeps the name of Tar-Meena in the text table under the key of its test person, LOC_FN_TESTArgonian.

## The fix

home_update.py, `namesakes`: exactly this person gets LOC_FN_Argonian, «Аргонианин» and Argonian in the table of the game, refused when he is another one. Everything else of him stays.

- [x] test_home_update.py, 13 cases, exactly one person changes and exactly in the name
- [x] the prompt in the game, Full RU d66: «Аргонианин · Поговорить», [run](../testcases/reports/2027-01-02_coord76.md#argonian)

TWINS: audit81 has compared the names of all people of the plugin with the people quests need, no second one. Job titles repeat, as in the game.

## Decisions made without the owner

The name. An Argonian without a part in a story is called by his people, as the game does it with others.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the man in Chorrol has no name of somebody else.
- Where: pack 0.6.0.
- How verified: «Аргонианин», [Full RU d66](../testcases/reports/2027-01-02_coord76.md#argonian). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
