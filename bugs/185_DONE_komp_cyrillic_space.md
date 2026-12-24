# Russian name with an internal space treated as empty

> ✅ **DONE, public since pack 0.4.0, KrinikOblivionRussianNames.** The section at the end says how it was verified, the status lines below are history.

Open · Full RU 4293f31ac534 · 15 December 02:54. Enter text with keyboard and commit at Overview. Иван, ЁжикАлёша, A B and A Я passed. Я Я and Ёжик Алёша failed repeatedly with validity 4 despite correct text on screen. Adding a regular space to ValidCharactersStrings did not help. Three spaces also returned 4. No change with toggling whitespace validation only for the duration of a setter. With the whitespace check off across validation, Иван Ёж returned 0. See camera176a/names.log, repeatyo.webp, nospace.webp, ivan.webp and enter.mp4.

INTENT: the editor should accept Russian names including spaces between words. Limit the correction to names with an actual Cyrillic letter. Blank, spaces only, invalid characters and the length limit must still be checked. Test with the real input path and observe Continue.

See [live test scope, observations and limits](../testcases/reports/2026-12-15_komp040_camera_editor.md) on 15 December. Keep cross-locale and performance acceptance separate.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: a name with a Cyrillic letter may have spaces between its words, spaces alone stay refused.
- Where: public since pack 0.4.0, KrinikOblivionRussianNames.
- How verified: «Я Я» and «Ёжик Алёша» accepted by the keyboard, three spaces, «Я/Я» and more than 30 letters refused, [run](../testcases/reports/2026-12-15_komp040_camera_editor.md). «Ёж Леса» as a class in [the run of 0.4.4](../testcases/reports/2026-12-23_komp044_names.md).
