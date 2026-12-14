# Game exited during Continue with a malformed test enchantment name

14 December 2026 23:56:11 Minsk, test main fc9e549f6e1b. The fresh KOMP Test hero reached the shore, saved and loaded on builds 10e9198a and 9f9ab17d. At the altar a test helper passed Cyrillic text directly into the creation handler's string parameter. The resulting inventory name was already visibly corrupted. A second item named through the editable field and the Create action read back correctly as «Кольцо света». Both items were in the later test save.

The next desktop Play and Continue exited during loading. The crash report contains the malformed first name in the immediate context of the failing game thread. The ring reader changed between sessions. No attribution to a specific mod from timing alone. Do not retry the malformed save. It was quarantined outside the game, and the original data was restored. Evidence in .work/komp112/ring128crash and shield127. No player save was loaded.

Check a clean copy of the shore test hero on the current runtime. Go through the real altar field, confirm the visible name, save, exit and reload. The same text must survive an inventory read. If compatibility is unclear, stop before committing a malformed name.

## 15 December, 00:06 Minsk

The remote now uses altarname and altarcreate, which pass an FText through the input widget, compare the exact readback, verify validity, price and gold and invoke the native Create input. A wrong name and an inactive screen were both refused. The clean test used the same fc9e549f6e1b catalogue that failed on the malformed save. «Кольцо света» was present and equipped before and after the full process restart. The index changed from 11 to 4, while form FF000824 stayed equipped with the same three ordinary rings. See .work/komp112/rings128/save128.log, reload128.log, equip128.log and loaded128.log. The earlier failed test file stays outside SaveGames. The test strongly implicates the direct text injection, but does not establish safety for all names.
