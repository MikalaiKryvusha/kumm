# MoreQuickKeys can replay the previous command on an empty slot

> ✅ **DONE, pack 0.4.1, More Quick Keys is out of Full.** The section at the end says how it was verified, the status lines below are history.

19 December 2026, 19:59 Minsk · [OWNER] «он словно не работает, я не понял, как в него ставить предметы, и как их вызывать. По цифрам штатным 1...8 работает, а по буквам от MoreQuickKeys - словно не работает. Может быть связано с раскладкой?» The installed script binds Z, X, V, G, H, Y, B, N with UE4SS RegisterKeyBind; assignment happens in the stock quick-key wheel by pressing a letter over the highlighted item, use is the same letter in the world (`player.equipitem`). Extra-slot icons can stay empty ([179](179_DONE_komp_extra_slot_icon.md)). Not yet checked in the owner's session: whether the letters reach the mod with the Russian layout active, and whether he assigned anything (MoreQuickKeys_P.sav, 2062 bytes, 19:21:50).

Priority high. [Reproduction and acceptance](../testcases/reports/komp040_kiss78.md). Confirmed by replaying the shipped Lua in a VM. An empty first slot queues nil, an empty slot following a valid selection can replay it. Check the real additional keys before accepting the fix. This is separate from the native wheel.

## 15 December, 01:55 Minsk · Full RU 0.4.0

INTENT: the shipped handler arms a global command before checking the selected slot. Plan 78 and the KISS report require one action for a filled slot and none for an empty one.

Control on eb2ddcc79df0 in komp040_kiss78.py with prequip130/lua-test produced 1, 2, 3 calls including nil and a duplicate. Repeat after cooking Full in both languages. Verify Fixed and all other artifacts remain unchanged.

Live cases on a freshly guarded KOMP Test. Check all eight extra keys, empty before and after a valid press, fast input, cold reload, ordinary wheel and existing assignments. Observe the actual widget, command and item state. No player progression or persistent binding changes. Profile the normal path separately from diagnostic work. No acceptance on VM evidence alone.

## Live prerequisite failed on 384758b3cc6c

The VM now issued 0, 1, 1 cumulative calls. Desktop Play loaded Lua but WBP_MQK_C was absent after loading, in inventory and after closing it. The runtime log in .work/komp112/keys175 reported only FixCharacterGlow to BPModLoaderMod. The installed loader enumerates LogicMods and its immediate children. The 3880 Vortex archive puts the three assets in LogicMods/MoreQuickKeys_P. Their hashes match the manual archive installed in ~mods. The other ModActor under ~mods was DisplayDateTimeLocation (4370). Check both modules at startup and on the HUD. Only Full RU/EN should change. No new inclusions.

## 02:08 Minsk · 2700cbfcb51e

The corrected path loaded both mod actors. MoreQuickKeys had eight empty cells and drew them around the wheel. Traces in .work/komp112/keys175b. Eight real letter inputs reached ComputeItemToEquip with zero dispatches. Positive case failed. Assigning the test ring in the menu and the subsequent world key both hit the old three-argument ExecuteConsoleCommand call. UE4SS reported that four are required. The extra argument is bKeepCurrentPriority, also used in the remote. The assignment must only update the widget. Confirmed at the wheel that WBP_MQK_C was visible, hidden in inventory outside the wheel and in the world. The independent review found a missed late widget. Recheck acquisition when the reference is unavailable, test deferred callbacks across a level change and exercise both real paths. Screen review found a separate None in the inventory header before actual keyboard input. The date widget was absent during world inspection despite its actor starting.

## 02:29 Minsk · functional pass in Full RU

The first verified assignment on 5f92f86a91a4 (keys175c) left the ring unequipped in the menu. In the world, Z followed by empty X produced one equip command and the inventory marked one gold ring worn. The remaining seven empty keys produced no further command. Saved on the test character. Fresh Play on 3f4a09770e26 (keys175d) restored Z. X Z X V G H Y B N issued only one command. The first stock slot equipped the Light ring after freeing a ring slot. A subsequent unrelated probe hung the game, see [180](180_DONE_komp_inventory_probe_hang.md).

After the late-widget and early-autosave fixes, 27bec6e3dda6 (keys175e) loaded the same binding. Nine real key presses, one equip command. Reassignment to the sack cloth shirt in the inventory changed the FormId without dispatch. See [179](179_DONE_komp_extra_slot_icon.md) for missing images. The process exited with 0. No user assignments existed in the initial snapshot. Test bindings archived, 58/58 original files and 771/771 installed files verified.

Hygiene: testcases/tools/komp040_kiss78.py with --fixed gives (0,1,1) and lifetime counts (1,5,2,11,3). The original control gives (1,2,3). No ReceiveTick in the adapted handler. Independent review exercised widget arrival before and after the load hooks. The VM also rejects stale pending operations at level change. Performance comparison and the English player path remain open.

TWINS: of the three ModActor packages exactly two were in ~mods. Both now live in LogicMods for the installed BPModLoaderMod. The date actor spawns, but the time text was not seen, see [181](181_DONE_komp_clock_widget.md). The installed active Lua calls to ExecuteConsoleCommand were searched for the missing fourth argument. Only MoreQuickKeys had the obsolete call.
TWINS-MECH: consuming shared action state before checking the binding can replay the previous operation. The cooked handler has no pending command and dispatches a validated local string on the input event.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the mod with the fault left the pack, [OWNER] 21 December 2026 18:26 Minsk, verbatim in [bug 255](255_komp_full_actions.md).
- Where: pack 0.4.1, More Quick Keys is out of Full.
- How verified: «Removed the More Quick Keys mod from Full» in the notes of 0.4.1, and no row of it in the lists of mods of 0.4.1 to 0.4.5.
