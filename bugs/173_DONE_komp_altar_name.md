# Game exited during Continue with a malformed test enchantment name

> **Closed on 28 December 2026.** [The installed Full RU restart](../testcases/reports/2026-12-28_coord34.md#cyrillic-names) preserved the spell, staff and potion names. Keep the malformed test save quarantined.

14 December 2026 23:56:11 Minsk, test main fc9e549f6e1b. The fresh KOMP Test hero reached the shore, saved and loaded on builds 10e9198a and 9f9ab17d. At the altar a test helper passed Cyrillic text directly into the creation handler's string parameter. The resulting inventory name was already visibly corrupted. A second item named through the editable field and the Create action read back correctly as «Кольцо света». Both items were in the later test save.

The next desktop Play and Continue exited during loading. The crash report contains the malformed first name in the immediate context of the failing game thread. The ring reader changed between sessions. No attribution to a specific mod from timing alone. Do not retry the malformed save. It was quarantined outside the game, and the original data was restored. Evidence in .work/komp112/ring128crash and shield127. No player save was loaded.

Check a clean copy of the shore test hero on the current runtime. Go through the real altar field, confirm the visible name, save, exit and reload. The same text must survive an inventory read. If compatibility is unclear, stop before committing a malformed name.

## 15 December, 00:06 Minsk

The remote now uses altarname and altarcreate, which pass an FText through the input widget, compare the exact readback, verify validity, price and gold and invoke the native Create input. A wrong name and an inactive screen were both refused. The clean test used the same fc9e549f6e1b catalogue that failed on the malformed save. «Кольцо света» was present and equipped before and after the full process restart. The index changed from 11 to 4, while form FF000824 stayed equipped with the same three ordinary rings. See .work/komp112/rings128/save128.log, reload128.log, equip128.log and loaded128.log. The earlier failed test file stays outside SaveGames. The test strongly implicates the direct text injection, but does not establish safety for all names.

## 24 December 2026, 03:05 Minsk · Russian names for spells and potions

[OWNER] 24 December 2026 03:05 Minsk, to the seat launcher056 · «При зачаровании и создании заклинаний русские имена можно давать? Не сломается игра?» · «И при варке зелий? (Не помню, можно ли зельям имена кастомные задавать?»

Told to him: an enchanted item with a Russian name is proven, above. Letters that crash the menu are repaired in 0.4.5, [bug 280](280_DONE_komp_cyrillic_font_crash.md). Nobody has tried a spell or a potion with a Russian name and a restart. The game has functions of its own for the name of a potion, `SetPotionName`, `GetPotionName`, `Update_Potion_Name_Handler`, strings of the game file 1.512.105.0, so a potion can be named.

- [x] A spell with a Russian name: made, seen in the list, saved, seen after a restart. Asked of the seat game045 at 03:06.
  - **24 December 2026, 03:54 to 03:57, run r7a, Full RU 0.4.5, candidate c7.** «Щит ёжика», given through the field of the window and made by the game's own Create input, stands in the list of magic as written. The staff «Огненная ветвь», made the same way at the altar of enchanting, too.
  - The same altar with `RegisterSendClickedCreate(text)`, the name read from the field but the call sent past the button: every Russian letter became two signs in the list, U+FFD0 U+FF81 for «Ё», the bytes of UTF-8 widened with their sign. That is the damage of 14 December, made by the stand. A player cannot do it, the button of the window converts the name before it. That game was not saved.
  - Verified on 28 December with the potion and staff.
- [x] A potion with a Russian name, the same.

## 28 December 2026 · Full RU 0.6.0

The active test uses one disposable character. Create one staff, spell and potion using the in-game edit fields. Check complete names in the actual lists before saving. Require an independent Play launch of the verified export with the same character and exact names, including ё. Preserve installed files, settings and saves. Never send text directly to the lower-level create handler.

- d1334names1a. Staff and spell appeared correctly. Two stamina potions stacked under the default name. A valid visible name alone failed to distinguish custom input from a default. No save. Exit 0, verified 64 and extra preferences restored.
- [Alchemy name handling](../../OblivionRemastered/researches/132_instances.md#alchemy-name-input). In the next case use only the two actual ingredient list selections, then observe the name-change event, nonempty key, custom-name flag and result. Keep the repair overlap distinct from ordinary player actions.
- d1334names2a. A fresh copy of the same seed used the mortar from inventory. Direct apple and corn list selection left repair closed. The name-change event updated the custom-name flag from false to true and the field held one valid input key. Create consumed one of each ingredient. The new row read exactly «Слёзы Сиродила». Staff «Огненная ветвь» also appeared once in the same inventory. Operations 7–28 and 42.

## Decisions made without the owner

Used a fresh copy of the Waterfront test hero, one fire enchantment, one fire spell and a stamina potion. Used in-game edit events on a private desktop. No product change, keyboard layout assertion or attempt to rehabilitate a corrupt save.

## ✅ STATUS: DONE (2026-12-28 19:39 +03:00)

Hygiene: compared the same character, newest metadata and exact names. Rejected duplicate and altered strings.

Functional run: [d1334names2a and d1334names2b](../testcases/reports/2026-12-28_coord34.md#cyrillic-names) passed on the actual installed Full RU version. Both lists retained the requested names after a complete process restart.
