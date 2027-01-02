# Full RU 0.4.1 · text override audit, 21 December 2026

Read-only scan of 78 active Plugins.txt files and the installed MagicLoader ru/Game.locres (74,430 distinct keys). Local replay at .work/class253/check_translation.py with .work/class253/ML.ru.locres extracted from ML_LocRes_P.pak. Two runs produced the same JSON digest 44792006e771. Resolve master-relative IDs, keep the last non-deleted record by type and owner, compare selected fields against the first 13 game plugins, and check translated values. Includes FULL, DESC, skill rank text, selected dialogue, quest and GMST strings. See [skill reproduction](../../bugs/254_komp_skill_descriptions.md).

| English replacements of Russian keys | Fields |
|---|---:|
| RespawningVarlaAndWelkyndStones.esp · cells | 82 |
| RespawningOreAmberAndClamDeposits.esp · containers | 19 |
| Bashed Patch, 0.esp · mixed including shrines | 9 |
| ArmorSkillsx2.esp, block_experience_2x.esp, sneak_experience_2x.esp | 20 |

These are candidates, including internal records. Review visibility and intent before any translation. Separately 182 literal candidates include internal quest names. LOC_FN_pwbHorseUtilWhistleSpell was absent in this table. The English [Delete Spells confirmation](../../bugs/251_DONE_komp_delete_spells_ru.md) was present in both Delete Spells.json and LOC_HC_DeleteSpell_Confirm in the generated RU resource.

Unresolved owner slots excluded 675 records from AltarDeluxe.esp and 10 from Oblivion.esm. Check these independently. Extend coverage to script literals, cooked widgets and native dialogs. Compare both locales on actual screens. Do not equate an English-looking string with a player-visible bug or change unrelated data.
