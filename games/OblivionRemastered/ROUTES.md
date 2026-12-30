# Oblivion Remastered · start here before a game operation

Read this route with `node .kaif/hooks/work-area-knowledge.mjs read oblivion`. Use the game-knowledge skill. Check [current order](../../STATUS.md) before repeating a case. Start from the verified result and say which input changed.

1. [Installation, files, saves](GAME_STRUCTURE_EXTERNAL_MAP.md) · [mechanics and callers](GAME_ARCHITECTURE_INTERNAL_MAP.md) · [instance notebook](../../../OblivionRemastered/researches/132_instances.md) · [remote commands](../../testcases/tools/komp-scene/REMOTE.md). Search all four by the action, class and visible word. Check the mod dossier and the actual tool source. Treat a failed instrument as missing evidence.
2. One operator. Before changing the stand check the lease, idle game, pending recovery and free space. Follow [settings retention](../../HOUSE_RULES.md#retained-settings-backups), capture and verify with komp_settings_backup.py, protect saves separately. Use the launcher transaction in komp_switch.ps1. Compare both receipts and all installed digests. A language round trip can change receipt writeTime. Keep the fresh receipt. Never substitute an old session or a hash.
3. [Manual entry, camera and exit](../../testcases/reports/2026-12-30_coord45.md). Start via Play, hold the loaded scene still for 30 s. Verify the current process, widgets and actual player. EN uses New and Load even when engine culture is ru. Check MSPR by the game text Steal. Publish reviewed decisions by closed sibling rename once. Never replay a lost response. In System use Exit Game, check both warning lines and buttons. Verify the original process, guard, saves, settings, launcher and payload.
4. [Drink portraits](../../testcases/reports/2026-12-30_coord45.md#bank-45b). Use komp_items_shoot.py with the verified clock hold. Apply weather while time advances, then hold time. Never rewind into the weather start. Verify both ray flags and all light readings.
5. [Empire Heart](../../bugs/326_komp_agni_journal.md) owns Agni. [Outer Suburbs](../../bugs/327_komp_anvil_exit.md) owns the Anvil pier. Only two [furniture checks](../../bugs/325_komp_settlement_quest_containers.md) need the inn. [Four bowls](../../testcases/reports/2026-12-27_komp060_d5.md) and [desk deposits](../../testcases/reports/2026-12-28_coord34.md) are closed. Do not schedule them again on unchanged inputs.

6. Use the built catalogue directory for komp_perffix_latest.py, not a source worktree. [D19 and installation](../../testcases/reports/2026-12-30_coord45.md#english-45d-and-d19).

7. [Inventory](../../testcases/reports/2026-12-30_coord46.md) · prepare ordinary items through the remote on the disposable hero and verify counts. [Full d19 RU inventory H uses IA_UI_Specific_Keyboard_InventoryContainerMenu_HideShowDetails. Match the highlighted form to inv_item_details and resolve list positions separately from InventoryIndex.](../../../OblivionRemastered/researches/132_instances.md#inventory-details-in-full)

After closing Inventory in d19ru46a, IsMenuVisible stayed true with the HUD alone. See operations 024 to 038. [Evidence](../../testcases/reports/2026-12-30_coord46.md).

8. Full RU d19 accepted Agni's first offer at stage 10 without the key. System Exit Game from the tavern returned 0. [First acceptance](../../testcases/reports/2026-12-30_coord46.md#first-acceptance). Keep the earlier shutdown incident distinct.

9. Full d19 EN Inventory uses Miscellaneous for the newspaper. Left icons and right 3D models require separate evidence. [Verified and accepted thumbnails](../../testcases/reports/2026-12-30_coord46.md#english-text-with-synthvoiceru). Do not repeat this path for identical inputs.

Record a new fact here with its evidence link. Put details in the responsible map or notebook. Run the work-area record command. For unchanged results use a reasoned repeat.
