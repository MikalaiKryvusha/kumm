# Developer remote sent an altar action outside the altar

14 December 2026, 18:18:33 Minsk. Private Full RU trial magic115b after quickload. [Run record](../testcases/reports/2026-12-14_komp040_magic115.md).

The stand read open=0 immediately before calling RegisterSendClickOnItemButton on a persistent view model. The game acknowledged the call, logged effective Intelligence 205 and exited with an access violation reading zero at that same second. Local crash folder UECC-Windows-BBD99B0441CB287A3F7AB3A604068BFE_0000. The sequence identifies an invalid test operation. Attribution to a specific engine function or to a gameplay mod is unproven.

Use the visible UMG screen as a precondition for queries and item or gem selection. Require both live models. Verify refusal in the world with no command dispatched, then read the current quote and make a valid selection with the altar open. Never repeat the raw out-of-menu action. The benchmark result covers startup only. The wrapper must also check probes, cleanup and restoration.

## Guard verified on 14 December at 18:25 Minsk

The magic116a developer stand refused both actions outside their screen, read the six skills when the player menu opened and read gold 50000 with price 0 at the altar. Item selection opened the expected stack with a gold ring in the list. This covers the precondition only. The test excluded the normal Full Lua stack and later hung on an unrelated material inspection. See the run report.
