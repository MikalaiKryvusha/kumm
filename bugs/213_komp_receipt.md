# Bug 213 · Invalid numeric fields interrupt detection

[AI] 21 December 2026 · Independent launcher review. Corrected and retested locally. [Research](../../OblivionRemastered/researches/154_launcher_compatibility.md).

## Reproduction and expected result

Use a receipt with bytes above Int64, a JSON object or a fraction. The invalid receipt must not hide an intact second game.

[Local evidence and limits](../testcases/reports/2026-12-21_launcher050_review.md#findings-and-disposition).
