# KOMP 0.4.0 · Full RU extra quick slots, 15 December 2026

[Bug 175](../../bugs/175_DONE_komp_empty_quickkey.md) · [icons](../../bugs/179_DONE_komp_extra_slot_icon.md) · [probe incident](../../bugs/180_DONE_komp_inventory_probe_hang.md) · [date display](../../bugs/181_DONE_komp_clock_widget.md). Evidence under .work/komp112/keys175 and suffixed b through g. All desktop runs used the current player path, disposable KOMP Test and fresh copies of player data. Hardware keyboard events were sent to the focused game only. Assignment changes used the wheel. The remote selected the shirt by InventoryIndex in the last comparison. No claim about manual hover over that row.

## Cases and observations

- The starting VM replay showed nil, ring, ring. First cook 384758b3cc6c removed command replay but had no extra widget. Validated the three archive hashes and moved both misplaced ModActor trios to the UE4SS loader route. No new mods. Fixed profiles unchanged.
- 2700cbfcb51e reached all eight empty letters with zero commands. Assignment failed on the outdated command signature. 5f92f86a91a4 assigned without activating, then issued one equip in the world. The UI showed the gold ring worn. Keys175c/press.log and assign.mp4. The trace counted calls to ComputeItemToEquip and ExecuteConsoleCommand separately.
- 3f4a09770e26 restored the binding. The native slot 1 equipped the Light ring after one ring was removed. Developer probe hang after those tests. Exit −1. No diagnosis of a gameplay crash. Recovery verified on 27bec6e3dda6, exit 0.
- 59b8a42afac1 restored an icon from the separate mod save but selected a neighbouring texture on replacement. The diagnostic event order in keys175f/order.log records outgoing form 00027319 and incoming index 1. Exit 0.
- 551b8935e5d0, UE4SS 4.0.0 30afe5ff. Loaded Z as 00038015. Actual X Z X V G H Y B N input produced nine BP calls and one equip. The ring icon loaded. Menu reassignment to 00027319 produced the tenth BP call and no additional equip. Read back T_shirt and alpha 1 before and after reopening the wheel. Visual inspection of oldicon.webp, nowshirt.webp, again.webp and four frames of replace.mp4 in clip.webp. Saved the new assignment. Other seven slots empty. No Lua error found. Exit 0. The final save of the shirt has not been cold-loaded yet. The initial snapshots did not contain MoreQuickKeys_P.sav. All extra test saves archived, all 58 original hashes and all 771 installation hashes verified after exit.

## Performance and limits

One 15-second PresentMon 2.6.0 foreground capture of the open equipment wheel on 551b8935e5d0, PID 25820, one swap chain, 1,313 samples. No remote calls in the measured interval. Mean 87.78 FPS, median frame 11.38 ms, p99 13.20 ms, maximum 13.84 ms. Median MsCPUBusy 11.071 ms. No interval above max(40 ms, twice the median). This is a baseline only. No causal FPS result, A/B/A or full performance acceptance. The old per-frame command check was removed.

The old file format supports assignments without paths. Those need reassignment to display an icon. Do not recover textures by guessing from names or row order. The clock actor started, but date text was absent. The inventory can show None next to Settings. Reopening also produced E with an active E binding. Both observations are separate from empty-key replay.
