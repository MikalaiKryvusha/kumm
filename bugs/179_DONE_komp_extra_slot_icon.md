# KOMP extra wheel shows an empty cell with an assigned item

> ✅ **DONE, pack 0.4.1, More Quick Keys is out of Full.** The section at the end says how it was verified, the status lines below are history.

Open · UI defect · Full RU 5f92f86a91a4 and 3f4a09770e26 · 15 December 02:17 Minsk.

In the test inventory open equipment and the wheel, assign the gold ring to Z, save and reload. The extra slot should display the inventory image. The letter worked, but the circle looked empty before and after reload. See .work/komp112/keys175c/assigned.webp and keys175d/reload.webp. FormIds[1] was 00038015. IconPaths[1] was None. Slot1 is visible with opacity 1 but Brush.ResourceObject is absent even after SetIcon(0). The inventory reports T_ring. Verify that a real hover and different item types yield the same result. Preserve the existing style. Check empty, assignment, replacement and saved item.

02:29 Minsk, keys175e. Initially all IconPaths were None. A valid path and SetIcon(0) still left the image without a resource. After SetBrushFromTexture the image had a texture but alpha 0. SetOpacity(1) made the correct icon appear. SavedIconPaths was present in the new 2049-byte mod save. After selecting a shirt the hovered index changed from 2 to 3 while the chosen ID was 00027319. Capture the selected inventory index before ComputeItemToEquip. The corresponding GetInventory row has the texture but the form is invalid. Validate the ID through VItemDetailsViewModel.GetHoveredObjectTESForm. See on.webp and clothpatched.webp. Test save, reload, assignment, replacement and empty slot.

02:35 Minsk, keys175f. With a saved icon the new code restored the gold ring correctly on cold load. On replacement the slot showed pants for a shirt. The order.log trace has the incoming inventory hover 1 while the detail card still has 00027319 (outgoing row 2). The computed slot was 00027319 while the icon was T_shoes (row 1). Keep the departing ID and index when navigation changes under the wheel. Reject stale images when the texture is unresolved. The original owner had no MoreQuickKeys assignment file. A legacy file missing paths cannot recover icons from ID alone on this route. Explicit reassignment is being tested.

02:42 Minsk. Primary replacement case passed on 551b8935e5d0. [Functional report](../testcases/reports/2026-12-15_komp040_extra_keys.md). Legacy pathless data and performance comparison remain outside that pass.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the wheel with the empty cell left the pack together with the mod.
- Where: pack 0.4.1, More Quick Keys is out of Full.
- How verified: «Removed the More Quick Keys mod from Full» in the notes of 0.4.1, and no row of it in the lists of mods of 0.4.1 to 0.4.5.
