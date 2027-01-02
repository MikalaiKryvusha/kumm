# Bug 343 · A reward spell the player has deleted comes back at a later level

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d56 and d57 and seen in the game, closed with the release · **Severity:** S2 by audit75, my own reading is S3: nothing is lost, the spell can be deleted again
**Build:** d55, both languages, not seen in the game, read in the files · **Found:** 2 January 2027, 06:34 Minsk, by audit75, .work/audit75/returns.log
**Fixing:** coordinator 73, before d56 is composed, one build and one run with [bug 342](342_DONE_komp_duskfang_grows_as_dawnfang.md)
**Fix accepted when (observable):** the hero knows «Палец горы» 000C48A2 and MG05A stands at 100, the player deletes the spell in the menu of magic, the hero reaches level 5 and then 10, and behind fifteen seconds in the world each time the spell is not in the list. The control: without the deletion he knows 000C48A3 and then 000C48A4. The same with «Ярость волшебника» 000C4818, rank 7 in the Mages Guild

## Symptom

KrinikOblivionDeleteSpells lets the player delete a spell. Auto Upgrade Leveled Items by TheOneTrueRy trades two rewards of the Mages Guild, Finger of the Mountain and Wizard's Fury, for the stronger form at levels 5, 10, 15, 20, 25 and 30. It removes the old ones and adds the new one without asking whether the hero still knows the old one. So a deleted spell comes back, in its stronger form, up to six times.

## Root cause

AutoUpgradeRewardsPartThree, SCPT 002351, quest AutoUpgradeQuestThree 2352, variables `fotm` and `wizfury`: a step asks for the level, the counter and the stage of the quest or the rank. The game has no command that tells whether somebody knows a spell, no name with HasSpell or KnowsSpell stands in the executable, looked for on 2 January 06:35.

## Fix plan

The one who knows that the player has deleted a spell is our own module. Behind a removal that has worked it tells the script that this row is over.

- [x] delete.hpp, `Request::apply`, behind `removed`: the form 000C48A2 to 000C48A7 gives the line `set AutoUpgradeQuestThree.fotm to 9`, 000C4818 to 000C481E `set AutoUpgradeQuestThree.wizfury to 9`. No step of the script asks for 9, so it gives nothing more. The counter is a variable of a quest and lies in the save
- [x] tellConsole in magic.cpp, the line goes to the console of the game from Unreal's thread: `sdk->ue->runOnGameThread`, then `callFunction` on KismetSystemLibrary, ExecuteConsoleCommand, as trial/line.lua does it from Lua. krinik_mspr.hpp:87 has the helper. apply runs on the thread of the old game, never call it there
- [x] the spells come from Oblivion.esm, so the form is the whole number. Every Full pack has the mod 567, Fixed has neither of the two
- [x] tests/test_delete.cpp: each of the 13 forms gives its line once, four neighbours none, one more mutant is refused, `test_ui.py SDK WORK --mutate`. A refused removal is not in the test
- [x] `mod_versions.py stamp KrinikOblivionDeleteSpells`, compose.sh stamps the tree and the editor alone. In the log of the module the line «Magic reward over: … told=1» is the proof that the size of the parameters was right. Build number, version.json, the row of the module in README and guide stay as they are, the sentence of the texts needs no change
- [x] the run, [both counters 9, no return at level 10 and 30 and behind a load](../testcases/reports/2027-01-02_coord73.md#rewards). The player is kept from the question on, so the line goes out behind a closed Magic page too, public 0d47595

Turned down: a text that warns of it, [house rule 59](../HOUSE_RULES.md#preserve-the-design-when-fixing-a-defect). A change of the script alone, it cannot ask the question.

## Decisions made without the owner

None yet.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: a deleted reward spell stays deleted.
- Where: pack 0.6.0.
- How verified: no return at level 10 and 30 and behind a load, [run](../testcases/reports/2027-01-02_coord73.md#rewards). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
