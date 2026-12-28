# Spell selection on the private d8 stand

28 December 2026 · [cases](../../testcases/TC_komp_magic_delete.md) · [bug 251](../../bugs/251_komp_delete_spells_ru.md). Status partial. Game 1.512.105.0. No production change.

INTENT: the old stand sends hover if inner list navigation has not settled. D1 requires the selected spell. D3 requires a real selection change before the stale reply. D4 must never answer an unexpected dialog.

The helper's Focus.md and my replay of .work/coord30/magic30/blueprint.py separate the detail update in MagicMenu from BP_OnItemSelectionChanged and Magic_entry_focusBox in MagicEntry. In test_align.py the deferred inner move plus synthetic hover yields navigation/hover/selected 3/7/3 in RU and 4/7/4 in EN. This is a sufficient stand explanation. Physical input and actual timing remain unverified.

[Selection events](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/UMG/IUserListEntry), [selected item](https://dev.epicgames.com/documentation/en-us/unreal-engine/BlueprintAPI/ListView/GetSelectedItem) and [UE4SS objects](https://docs.ue4ss.com/lua-api/classes/uobject.html). Reviewed on 28 December. Compare live objects in the same game-thread read. A raw address does not establish a persistent TES identity. The native module remains responsible for authorization and replacement detection. Confirm shipped getters and single selection in a read-only run first.

- [x] Navigate the outer list once. Compare the current row, inventory index, hover and selected object. Refuse duplicates, stale selection and an unrelated modal.
- [x] Check again before the button, key and positive reply. Keep D3's changed target and the independent D2 cancellation controls. On D4 never send an answer.
- [x] [Stand replay](../../testcases/reports/2026-12-28_coord31.md) covered the prompt, footer, cancellation, archive, disagreement and recovery. No live pass until the protected run and first positive visual control.
