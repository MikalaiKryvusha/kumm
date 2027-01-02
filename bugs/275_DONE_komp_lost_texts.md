# Bug 275 · Texts of the game and of the mods are lost, in the Russian and in the English Full

> ✅ **DONE, public since pack 0.4.3.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 2026-12-23 00:06 +03:00 Minsk · **Severity:** S2
> **Parent:** [epic 175, pack 0.4.3](../../OblivionRemastered/plans/175_EPIC_komp043.md)
> **Status:** 🔧 the Russian edition is seen in the game on the trial pack ca4293952ad1, 23 December 2026, 03:05 to 03:23, [report](../testcases/reports/2026-12-23_komp043_game.md). The English edition (case 5) and the control on 0.4.2 are seen too, 03:45 to 03:54. Waits for the release. Four map markers «Лагерь» do not appear on the map in any language
> **Outbound:** [bug 254](254_komp_skill_descriptions.md) · [bug 251](251_DONE_komp_delete_spells_ru.md) · [scan of 21 December](../testcases/reports/2026-12-21_komp_ru_overrides.md) · [bug 273](273_DONE_komp_ru_alt_voice.md)

Published pack 0.4.2, catalogue 7c3aec8f4fc7, game 1.512.105.0. Read from the files on 22 December 2026, no game run.

## Symptom and cause

The remaster keeps its texts in a table and puts keys into the plugins, for example LOC_FN_Bawn03. Three ways to lose them:

1. **A mod made from a plugin of 2006 carries the plain English text of that time.** It covers the key in every language. 130 places, all have a Russian text behind the key: 20 texts of four skills, 82 cells of RespawningVarlaAndWelkyndStones, 19 containers of RespawningOreAmberAndClamDeposits, 9 names of the Bashed Patch (these are repaired by 6d363a4 already). In the English edition the four skills show the rules of 2006.
2. **Texts that were never delivered.** `HorseWhistleRU.json` lies in the author's archive (Nexus 3155) and is not in the pack: the name of the whistle spell and ten messages have a key without a text. Five cloaks of RobesUnlocker and two activators of the respawning stones carry English names although the game has a key for the same object. Eleven messages of scripts in the Bashed Patch are English again (nine shrines, the statue of Vaermina, the prisoner of the vampire), brought back by No Annoying Messages. Four map markers «Camp» have no Russian text. Four lines of the stuffed bag of LittleLocations have none or a wrong one, its translation numbers the lines of another version of the script.
3. **The Bashed Patch was built with the Russian plugins and stands in both editions.** 35 places of the ENGLISH Full have a key without a text: five journal entries of TG05 Misdirection, five alchemy abilities, eight lines of dialogue and a topic, a rock to sit on, the whistle with its ten messages, four other messages.

At a key without a text the player reads «<MISSING STRING TABLE ENTRY>», seen on 0.4.2 on 23 December 2026, 03:53, in the Magic menu and as a message, [report](../testcases/reports/2026-12-23_komp043_game.md).

## The repair, step one: the plugins

Branch `0.4.3-ru-texts` of the private pack, `tools/pack043/texts.py`. It walks the whole load order of each Full variant and takes for every text of the last plugin the key of the remaster, or the last version that reads in the language of the edition. No list of names by hand. 148 texts change in the Russian edition, 172 in the English one, in seven plugins. The Bashed Patch gets a second artifact for the other language. `apply(..., repair=("ru",))` leaves the English repair of point 3 out, [OWNER] 23 December 2026 02:58 Minsk · «3 чинить»: it goes into 0.4.3.

The messages are read and written in the compiled script. The source beside it can say something else: the Oghma Infinium has a misspelled key in the source and the right one in the code.

## Step two: 18 new Russian strings

Whole new tables of MagicLoader would cost the player about 37 MB (34.5 for ML_LocRes_P.pak, 2.7 for MagicLoader_P.ucas, both packed). **Only the small container is needed.** The engine takes a translation of the text file only when its checksum fits the source text in the string table, else it shows the source. All 17,905 strings that MagicLoader added to the Russian edition have another checksum there, so the player reads them from the string table already. Concluded from the files first, **seen in the game on 23 December 2026, 03:08.**

**Written on 23 December 2026, 02:24, without a new cook:** `tools/pack043/strings.py` of `0.4.3-ru-texts`. A string table is its name, the number of rows, key and text of every row, and one field with the size in the header. The step puts the rows into the tables MagicLoader made. A cook would copy 4.8 GB and give other bytes every time, the composer could not compare them. The player loads 2.6 MB. Both JSON files go into the pack as well, for a player who runs MagicLoader himself.

- [x] 7 of 7 tests of `test_strings.py`: exactly 18 strings differ, the other tables keep their bytes, the translation file covers none of them, only the Russian Full changes, the same input gives the same bytes, broken tables are refused.
- [ ] The order in the composer: `strings.py` before `texts.py`, so that the keys of the whistle count as readable. Both steps together have not run yet.
- [x] Seen in the game: case 2 and the shrine of case 4. The marker «Лагерь» of case 4 is not on the map at all.
- [x] Our six strings, `KrinikOblivionRussianLocalisation_Pack.json`:

| Key | Text | Source |
|---|---|---|
| LOC_HC_DeleteSpell_Confirm | Удалить это заклинание? | bug 251, shown to Nikolai on 22 December, no word yet |
| LOC_FN_Camp | Лагерь | [AI] |
| LOC_SC_LLStuffedBagScript_LINE48 | Наконец вы что-то находите: крохотный камень душ, листок бумаги и немало золота. | [AI], the game calls the gem so |
| LOC_SC_LLStuffedBagScript_LINE53 | Вы решаете прекратить поиск и оставить сумку нетронутой. | the author's line, stood at 58 |
| LOC_SC_LLStuffedBagScript_LINE58 | ГРУГ лижет бумагу. Бумага на вкус как шутка! | the author's line, stood at 67 |
| LOC_SC_LLStuffedBagScript_LINE63 | ГРУГ фыркает. Шутка слишком сложная. ГРУГ уходит. | the author's line, stood at 72 |

«Camp» needs the lookup by words: the remaster left the names of map markers and effects in plain English, and the table has a key made of their words, «Door to Cyrodiil» and LOC_FN_DoortoCyrodiil. Concluded from the data, to be seen on the map.

## Not a defect, left alone

Quests without a journal, factions, dialogue topics, descriptions of three classes of trainers, spells of guards, four test people. Three talking chests of LittleLocations (MagicChestActivator, LLDebateChestScript, LLJudgmentalChestScript) have 602 English or empty lines, but no object with them is placed by the mod. The altar of the Nine says «You have received your share of blessings.» only after 32,767 days.

## Cases for the game run

1. Class editor, Russian and English: the four descriptions with their ranks and highlights, next to an untouched skill.
2. Magic: the whistle spell by its name, its message when the hero has no horse. Delete Spells asks in Russian.
3. Enter Bawn Latta (0009DE73), look at a gold vein (0011939F), a varla stone of the mod, a cloak 00005FD8 of RobesUnlocker.
4. A shrine with too little fame. The map marker «Лагерь».
5. English edition: the journal of TG05 at stage 15, the whistle.

## Links

Lesson EXP-0751. Report of the runs without the game: [2026-12-23](../testcases/reports/2026-12-23_komp_texts275_offline.md).

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: 148 texts of the Russian edition and 172 of the English one are the game's own again, 18 new Russian strings came in.
- Where: public since pack 0.4.3.
- How verified: cases T2 to T11 with the old pack as the control, [run](../testcases/reports/2026-12-23_komp043_game.md).
- Not covered: the four markers «Лагерь» never came to the map in any language.
