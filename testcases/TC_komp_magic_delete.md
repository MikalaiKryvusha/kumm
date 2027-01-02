# Native spell deletion, Full 0.6.0 candidate

Created 27 December 2026. Parent [visible action in Magic](../bugs/251_DONE_komp_delete_spells_ru.md). Partial [RU and EN game checks](reports/2026-12-28_komp060_live29.md). Physical navigation and the complete case matrix remain open.

Goal: Shift + left click on the row, the footer and View + A request deletion of exactly the indicated ordinary spell. Delete must have no effect on the spell list. No other preset or equipment changes. Source: [owner decision of 28 December](../bugs/251_DONE_komp_delete_spells_ru.md), 1.512.105.0 Full and plan 189 row 4. The legacy plugin stays excluded. No changes to Fixed.

Stand controls for D1–D4, [selection evidence](../researches/oblivion/magic_selection.md). Navigate once. Before a request and again at Yes, require the expected row, inventory index, highlighted list item, hover and selected object to agree. Reject a duplicate name, a wrong row with the same hover, a missing selection, an unrelated modal or a quick wheel. A delayed match may settle without another movement. In D3 check the second target against the original question. In D4 stop on the first unexpected modal without answering. Check fresh valid input after refusals. Physical appearance and actual deletion still require the protected run.

| Case | Expected observation |
|---|---|
| D1 smoke | Full RU and EN, disposable heroes. Use Shift + left click over an ordinary spell. Require one named confirmation. Yes removes only that ID. Repeat through the footer on a new spell. Check the visible list and detail panel. |
| D1a | Press and repeat Delete in Magic. Expect no question, deletion or input subscription. Keep the gameplay HideUI binding. On keyboard the footer reads Shift + ЛКМ or Shift + LMB. Check active controller hints separately. |
| D2 | No, Escape and closing Magic while waiting preserve the entire set. Verify dismissal before any cleanup. A prompt still visible before a fallback No leaves that method unproven and the run non-green. Never answer a changed prompt. Try a new valid request after each. A delayed or duplicate reply cannot remove a second spell. |
| D3 | Change sort, page, chosen item or the inventory while confirmation is pending. A mismatched identity cancels. Sort by cost and repeat with two same-name spells of different IDs. |
| D4 | Heal Minor Wounds, Flare, innate powers, lesser powers, scroll, disease, active effects, empty list, hidden menu and an open quick wheel cannot be deleted. Try an ordinary spell after each. |
| D5 | The previous left Shift-click and Back+A reach the same confirmation. Plain clicks still equip. Check controller, reassignment, quick wheel, sort, filter, R, G, Back, text entry and gameplay HideUI. |
| D6 | Restart from the test save after a confirmed deletion. Only that ID is absent. Check a custom spell, a long Cyrillic name, an already equipped spell and a quick-slot spell separately. Check a cold restart without the new module. |
| D7 | Record the first and next openings, full footer with no overlap at 720p, 1080p, 2K, 4K. Capture button and dialog with the approved settings. Observe input routing, actual live widget tree, post-callback selection and timings. No frame polling. Check count, total and worst time per event, combined gameplay budget 1 ms and menu event below 16 ms. |
| D8 | Offline check the exact executable guards and real request/confirm paths with substitute engine calls. Break index, ID, instance, actor, thread handoff, modal creation, request order, duplicate response and removal. A refused operation must allow a fresh request. |
| D9 | Hold the UI request at index 2, replace 333 by 222 before delivery. No prompt or deletion for the replacement. Also replace the item before Yes and between Yes and delivery. |
| D10 | Answer A after B has opened, replace the message with a foreign dialog, exit without callback and press Escape. All must leave B intact. No is first, a missing response is No, the current window's second button alone can proceed. A fresh request succeeds. |
| D11 | Replace the only spell by another of the same name at the same index. Refuse even a repeated request. Close Magic, open it and select the remaining row. Only an explicit Yes may now remove the new spell. Test a changed name before the request, an unresolved key and moving away then back during the question as well. |

Separate the offline stand from player-path acceptance. Coordinator runs D1–D7 under the machine lock with the developer remote and a named save. No live run is claimed.
