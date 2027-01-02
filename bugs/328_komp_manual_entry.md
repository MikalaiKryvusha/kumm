# 328 · Manual slot selector stops at duplicate hero names

**Status:** Open, S2, development stand. Fixing: this session before the next [Anvil survey](327_DONE_komp_anvil_exit.md).
**Build:** KOMP d15 Full RU 0.6.0.
**Environment:** Windows, 1.512.105.0. Private desktop, guarded Play.
**Evidence:** [Shift report](../testcases/reports/2026-12-29_coord38.md), d153738pierb/rows_open.webp, list_open.txt and manual_1_peek.txt.

## Description

The test driver cannot distinguish identically named save groups. Preserve the [owner's full slot selection](../PROJECT_HISTORY.md#29-december-2026--test-save-selection). No indication of a product failure.

## Steps to reproduce

1. Open the main menu with two characters sharing a display name.
2. Select «Загрузить».
3. Locate the manual test slot under its character heading.

## Expected result

Inspect the matching groups. Select only the exact full slot bound to the verified test file. If no such slot exists, do not click a save.

## Actual result

The first two attempts stopped before opening Load because both the pawn and its player class existed at the main menu. On d153738pierb the main-menu buttons and initial world check succeeded. Five collapsed headers included two identical labels. The adapter refused with OK HOLD F38 duplicate hero. No header or slot selection. No TES load.

## Knowledge base — raw search data

29 December 2026. Epic [UListView](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/UMG/Components/UListView?application_version=5.5) distinguishes items and visible rows. Its general limit is «only creates as many entry widgets as can fit on screen». [IUserObjectListEntry](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/UMG/IUserObjectListEntry) exposes GetListItem. Neither describes the game's group semantics. The [player discussion](https://www.reddit.com/r/oblivion/comments/1kbhiyf) describes separation by character, with no stable identifier for our purpose.

The local [load observations](../testcases/tools/komp-scene/REMOTE.md) and load_menu_hero.lua establish the supported operation on this release. Clicking an item with bIsSectionHeader true expands its rows. The model exposes SaveGameSlot on a child. The previous prefix selector could select a different save. It is not suitable.

## Root cause and plan

INTENT: the driver required one matching group heading. The owner needs one exact full file. Separate heroes can share a heading. A first-match selection by caption or menu order is unsafe.

1. Bind the input file by entire name and digest and require the fresh initial menu. Scan list items under their own heading. On a missing child expand one matching closed header. Read back the entire model after the change. Do not select any slot by row number.
2. Reject a duplicated full slot, a stale row, a foreign group, a dialog change or an expansion that did not expose a child. Exercise the correct first group, second group, a missing slot and a changed list. Preserve the failed snapshots.
3. Before confirming require exactly one matching full slot under the intended caption, a current dialog and no earlier load. Observe the actual event and world. Check the installed files and restore the branch on either outcome.

## Result in d153738pierc

Hygiene: groups.py passed first and second matching sections and refused a missing row, a duplicate full slot and a failed expansion. A duplicate display name is valid.

Functional run: [29 December 14:31–14:33 Minsk](../testcases/reports/2026-12-29_coord38.md). The visible list exposed zero matches before expanding the first of two identically named headings. It then exposed one exact full file. The operator compared the screen with the bound input before confirmation. One load event pair, matching prison position and both health and magicka 80. The second-group path has only fixture evidence. Keep the driver in the operational handover until integrated.
