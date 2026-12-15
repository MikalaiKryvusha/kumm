# Russian name with an internal space treated as empty

Open · Full RU 4293f31ac534 · 15 December 02:54. Enter text with keyboard and commit at Overview. Иван, ЁжикАлёша, A B and A Я passed. Я Я and Ёжик Алёша failed repeatedly with validity 4 despite correct text on screen. Adding a regular space to ValidCharactersStrings did not help. Three spaces also returned 4. No change with toggling whitespace validation only for the duration of a setter. With the whitespace check off across validation, Иван Ёж returned 0. See camera176a/names.log, repeatyo.webp, nospace.webp, ivan.webp and enter.mp4.

INTENT: the editor should accept Russian names including spaces between words. Limit the correction to names with an actual Cyrillic letter. Blank, spaces only, invalid characters and the length limit must still be checked. Test with the real input path and observe Continue.

See [live test scope, observations and limits](../testcases/reports/2026-12-15_komp040_camera_editor.md) on 15 December. Keep cross-locale and performance acceptance separate.
