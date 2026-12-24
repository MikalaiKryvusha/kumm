# Inventory inspection in the development remote

> ✅ **DONE, the developer remote, never in a pack.** The section at the end says how it was verified, the status lines below are history.

15 December 2026 00:01:07 Minsk. The game closed while KompScene was inspecting the selected inventory tab. Full RU fc9e549f6e1b. Dump and the exact outstanding diagnostic request in .work/komp112/ring128inventory. UE4SS 30afe5ff recorded an access violation on the game thread. The fifth-ring measurement finished roughly 40 seconds earlier.

The temporary diagnostic walked from a globally selected inventory widget into its tab and called GetCurrentPageInventory on a nested view model. Neither child was checked. The trace cannot identify which operation failed. Do not retry that probe. Check the visible player and inventory screens, then read the live inventory view model directly. Require a refusal outside that screen and an actual read after it opens. Do not rely on pcall to catch a native exception.

## 15 December, 00:07 Minsk

On fc9e549f6e1b, KompScene commands inventory and wearring refused a closed menu and read the correctly named ring after the two UI layers were opened. The test removed and re-equipped rings through the inventory and verified actual worn IDs. An ambiguous duplicate name was refused. No unchecked widget traversal in either command. No exception on two following launches.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the commands inventory and wearring refuse a closed menu and read the live view model with a check at every step.
- Where: the developer remote, never in a pack.
- How verified: the run of 15 December 00:07 above, no exception in two following starts. The runs of 0.4.2 to 0.4.6 read the inventory through the remote, for example [here](../testcases/reports/2026-12-22_komp042_options_game.md).
