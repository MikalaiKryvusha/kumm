# Bug 211 · Undo needs a second copy

[AI] 21 December 2026 · Independent launcher review. Corrected and retested locally. [Research](../../OblivionRemastered/researches/154_launcher_compatibility.md).

## Reproduction and expected result

Keep the old bytes in transaction/0.previous. Occupy 0.undo with a directory to detect an attempted copy without filling a disk. Restore replacement and removal, retry after one path was restored.

[Local evidence and limits](../testcases/reports/2026-12-21_launcher050_review.md#findings-and-disposition).
