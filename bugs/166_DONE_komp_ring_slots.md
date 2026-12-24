# Four-ring limit drifts on stacks and player-created rings

> ✅ **DONE, public since pack 0.4.0, KrinikFourRings.** The section at the end says how it was verified, the status lines below are history.

## Owner suggestion for the active agent, 15 December 2026

Before tuning removal further, investigate rejecting the equip request before the fifth ring or its effect is applied. Count actual worn rings and allow unequipping. Check inventory clicks, hotkeys and rapid inputs with crafted and duplicate rings. Verify that the original four remain and the fifth effect never starts. If pre-equip cancellation is unavailable, document the hooks tested and the specific limitation.

## 15 December, 00:43 Minsk. Pre-equip proof

[OWNER] «166 в начале», «прочти начало». Followed the suggestion above. [Analysis](../../OblivionRemastered/researches/130_ring_equip.md). The UE4SS click callback allowed inspection but not cancellation. A one-frame reconciliation still allowed the Light start event. KrinikFourRings now checks the player's actual Redux items at Actor.EquipObject via OBSE64. Normal removal uses the separate unequip operation. No input polling.

Full RU 9ebba143d694. The initial Light ring loaded as FF000824. Removed it, equipped an ordinary fourth and attempted the crafted ring fifth. Measured 126 frames with the exact same four ordinary IDs and zero Light starts. Five calls in a single frame coalesced into one engine request. Five more spaced five frames apart yielded five rejections. Native quick-slot 1 was Кольцо света, 2 was Золотое кольцо. Both were rejected at four. At three, slot 1 turned the light on and then off, with the expected event pair. The duplicate stack retained its first equipped copy and the independent counter read 4. Immediate exit, the MoreQuickKeys-equivalent console command and a rapid transition from three to four then five passed. The two-frame case did not deliver the second request. The six-frame case did. Across the complete run, 5 allowed and 14 rejected. The actual extra MoreQuickKeys letter shortcuts were not exercised.

Recheck with `python -B -I -X utf8 testcases/tools/komp040_rings130.py`. The 950 sampled frames and the native decision counters are in .work/komp112/prequip130/run-a.log. The independent effect log is wheel-a.log. A fabricated fifth, a changed counter, an extra light event and a swapped original ID were all refused. Scope is rings carrying the Redux script in this game version.

**Verified on Full RU, 15 December, 00:47 Minsk.** In afef588ba252, the guard also skips the provisional decrement and the delayed rejection on a denied request. After restarting through Play, both hotkeys survived. Four more windows spanning 485 samples, 10 rejections and one permitted equip. No Light start, no extra item, no loss from the stack. Final installed eb2ddcc79df0 includes the same guard. Its cold load retained the original four. The aggregate across both measured sessions is 1,435 samples. The test does not cover unrelated third-party ring scripts.

## Original defect, Full RU ac418067, 14 December 2026

[In-game record](../testcases/reports/2026-12-14_komp040_magic115.md).

1. Give the test hero three copies of 00038015. Click one in the inventory, then click the remaining stack. One equipped row, two global slots consumed. Equipping the same copy again produces another OnEquip without a matching OnUnequip.
2. Enchant a copy at the altar. No gold ring is left equipped. The global can still read two. Equip the new form and save. Reload, then take it off. A phantom slot remains.
3. Wear 00038011–14 and try the crafted ring fifth. The warning appears, but all five remain worn. If an ordinary copy of its base is worn, the rejection quest may remove that one instead. The quest knows the base form, not the new item.

Expected after every action, including a save round trip, the global matches the worn rows. At four, preserve the original four when the player tries a fifth. Test duplicate, ordinary, crafted, mixed, hotkey and fast clicks. Stand probes count native worn flags, compare menu rows and check effect logs. A delayed second click corrected the tested fifth but exposed transient equip effects. Do not mark complete without addressing that window.

## 14 December at 19:17 Minsk

The immediate-close failure was real in inv116c. The updated helper in inv117a and inv117b reads actual worn forms with Redux scripts including player-crafted copies. Delayed reconciliation uses the retained IDs and their multiplicities independently of menu order. The most recent two fresh characters retained the four original forms on both kinds of fifth attempts, with immediate exit and with the menu left open. A replacement including a custom item and a quicksave and load with that item passed in inv117a. Temporary equip effects and fast repeated inputs remain open. No assurance for rings without a Redux script. See the [report](../testcases/reports/2026-12-14_komp040_inventory116.md).

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: a fifth ring is refused at Actor.EquipObject before its effect starts, worn rings are counted by their real forms, crafted copies and stacks too.
- Where: public since pack 0.4.0, KrinikFourRings.
- How verified: the run of 15 December 00:43 above: 126 frames with the same four rings and no start of the fifth effect, five calls in one frame and five spaced ones refused.
- Not covered: rings without the script of Redux. Its successor is [the native four rings](../plans/82_EPIC_native_four_rings.md).
