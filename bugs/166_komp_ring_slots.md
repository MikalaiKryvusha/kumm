# Four-ring limit drifts on stacks and player-created rings

Open, Full RU ac418067. 14 December 2026. [In-game record](../testcases/reports/2026-12-14_komp040_magic115.md).

1. Give the test hero three copies of 00038015. Click one in the inventory, then click the remaining stack. One equipped row, two global slots consumed. Equipping the same copy again produces another OnEquip without a matching OnUnequip.
2. Enchant a copy at the altar. No gold ring is left equipped. The global can still read two. Equip the new form and save. Reload, then take it off. A phantom slot remains.
3. Wear 00038011–14 and try the crafted ring fifth. The warning appears, but all five remain worn. If an ordinary copy of its base is worn, the rejection quest may remove that one instead. The quest knows the base form, not the new item.

Expected after every action, including a save round trip, the global matches the worn rows. At four, preserve the original four when the player tries a fifth. Test duplicate, ordinary, crafted, mixed, hotkey and fast clicks. Stand probes count native worn flags, compare menu rows and check effect logs. A delayed second click corrected the tested fifth but exposed transient equip effects. Do not mark complete without addressing that window.

## 14 December at 19:17 Minsk

The immediate-close failure was real in inv116c. The updated helper in inv117a and inv117b reads actual worn forms with Redux scripts including player-crafted copies. Delayed reconciliation uses the retained IDs and their multiplicities independently of menu order. The most recent two fresh characters retained the four original forms on both kinds of fifth attempts, with immediate exit and with the menu left open. A replacement including a custom item and a quicksave and load with that item passed in inv117a. Temporary equip effects and fast repeated inputs remain open. No assurance for rings without a Redux script. See the [report](../testcases/reports/2026-12-14_komp040_inventory116.md).
