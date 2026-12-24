# Bug 254 · Four skill descriptions revert to English in Full RU

> 🔴 **Open, state of 24 December 2026, 22:20.** The four texts are public since pack 0.4.3 and right in the menu of the hero. Left is one look at the class editor, where he had seen them. On the list of runs for the game.

✅ Public since pack 0.4.3 of 23 December 2026, the class editor itself was not opened · found on 21 December 2026 18:15–18:16 Minsk · Full RU 0.4.1 · class editor, main skills · **23 December 03:21:** all four are Russian again with their ranks in the character menu of the trial pack 0.4.3, [report](../testcases/reports/2026-12-23_komp043_game.md). The class editor itself was not opened

[OWNER] «откуда это?» · «ты же делал переводы, как это упустили?» Four screenshots show English Sneak, Light Armor, Block and Heavy Armor descriptions within the Russian editor.

## Evidence

Walked SKIL records in installed Plugins.txt order. All 21 base skills have AltarESPMain.esp overrides. Only these four winning DESC fields differ from that localized base. In each case DESC, ANAM, JNAM, ENAM and MNAM match the English Oblivion.esm literals byte for byte. The DATA field carries the gameplay change. The installed SFRusTranslation_P.pak includes all 20 corresponding Russian strings in Localization/Game/ru/Game.locres. The rank texts were verified in data only.

| Plugins.txt line | Winning plugin | Skill FormID | Altar description key |
|---|---|---|---|
| 69 | ArmorSkillsx2.esp | 0000004C | LOC_DE_SkillLightArmor |
| 69 | ArmorSkillsx2.esp | 00000043 | LOC_DE_SkillHeavyArmor |
| 70 | block_experience_2x.esp | 00000040 | LOC_DE_SkillBlock |
| 71 | sneak_experience_2x.esp | 00000050 | LOC_DE_SkillSneak |

## Finding of 22 December 2026 · the English edition is affected too

The winning texts are the literals of the 2006 game and describe its rules. Block, Apprentice: "Blocking with your shield or weapon no longer drains fatigue", while the string behind the remaster's key says that the weapon and shield no longer wear. The Russian strings were read from ML.ru.locres. The English strings behind the same keys were not read yet. Restoring the keys therefore belongs in both Full languages. [All 20 texts side by side](../../OblivionRemastered/researches/KrinikOblivionRussianLocalisation/SkillDescriptions.md), shown to the owner in the chat at his request «переводы покажи».

**Highlights.** [OWNER] 22 December 2026 15:31 Minsk · «там с жирными выделениями получится сделать, как в описаниях других скилов?» The game strings behind the keys already carry the markup `<RT_BlueMed>…</>`. Restore the key itself, never a plain copy of the text, so that the markup survives. LOC_DE_SkillSneak_LEVEL0 has no highlight in the game. Acceptance: on screen the four descriptions and the rank texts show the same highlight as an untouched skill, in both languages.

## Repair of 22 December 2026, not seen in the game

`tools/pack043/texts.py` of the branch `0.4.3-ru-texts` gives the keys back in the three plugins for both languages, [bug 275](275_DONE_komp_lost_texts.md).

## Plan and prevention

21 December 18:21 Minsk · [OWNER] «По переводам: может ещё что-то упустить могли? как это проверить?» [Wider scan](../testcases/reports/2026-12-21_komp_ru_overrides.md). The 20 skill fields are included in 130 candidate regressions.

The [localization pipeline](../../OblivionRemastered/github/mods/KrinikOblivionRussianLocalisation/README.md) checks selected modules. A gameplay plugin can undo localized text without introducing a new skill. Check winning fields across the active load order regardless of plugin category.

- [ ] Restore the original localization keys for the winning four records and their _LEVEL0 through _LEVEL3 entries during assembly. Preserve all non-text data and mod credits. Verify that only intended paths change. Leave the distributed files and historical receipts intact.
- [ ] Test absent plugins, changed data, missing translations and an extra later override. Compare every skill, both languages, progression and the actual editor. Fixed profiles stay unchanged.
