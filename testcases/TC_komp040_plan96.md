# TC · Krinik Oblivion 0.4.0 · plan 96

**Intent.** Prove that the launcher respects the chosen installation, recovers a partial transaction, applies all four private profiles and leaves an English baseline and Fixed Vanilla clean. Prove the new text is available through actual in-game UI. Local only. No publication or email.

## Launcher

- [L1] Run `python -I -X utf8 testcases/tools/komp040_launcher.py --ui` with the game closed. Two independent disposable directories, a real A→B folder change through the settings controls and confirmation. Cancel must preserve both, Yes must remove only B. Reject malformed receipts, mismatched and absent declared programs. Verify explicit bootstrap and alternative owned launchers. With the operation lock already held, an injected launch action must never run.
- [L2] Run `python -I -X utf8 testcases/tools/komp040_launcher_mutations.py`. Each mutation must fail exactly the expected tests without changing production files.
- [L3] Run `python -I -X utf8 testcases/tools/komp040_selfupdate.py` against the real previous and new builds. Require two successful handshakes, rejection of a wrong digest and successful rollback when the new process exits before opening its window. Test files are disposable. No public assets are uploaded.
- [L4] Run `python -I -X utf8 testcases/tools/komp040_launcher_screen.py`. Compare Russian 96 DPI and English 144 DPI states to the KUIPS Stronghold installed screen. A pending transaction offers restoration. A malformed receipt must never offer Play. Run the existing guide and verification stands against the matching bundle.
- [L5] Run `powershell -NoProfile -File testcases/tools/komp040_plan96_stand.ps1`. Copy the seven verified originals into an isolated fixture. Start with Fixed EN 0.3.0, update to Fixed EN 0.4.0, then Full EN, Full RU, Fixed RU and remove. Require the exact catalogue counts, declared executable and restored SHA-256 of every original. The fixture script never installs in the source game.

- [L6] With the private delivery under OblivionRemastered/_work/plan96/release_v0.4.0, run `python -I -X utf8 testcases/tools/komp040_transfer.py`. Require an incomplete first transfer, unchanged 0.3.0 receipt, nonzero HTTP range on resume, three preserved note files and all manifest hashes. This is separate from L3 which tests the executable itself.

## Builds and localization

- [M1] From the sibling OblivionRemastered repo run `python -I -X utf8 tools/pack040/build_plan96.py` and optionally repeat with `--lived-in`. Archives are local and pinned. Do not change the active trial catalogue before its rollback.
- [M2] From KUMM run `python -I -X utf8 testcases/tools/komp040_world96.py`, `python -I -X utf8 testcases/tools/komp040_lived96.py`, `python -I -X utf8 testcases/tools/komp040_translation_files.py`. Require 218 new keys, 65 trial keys and 16,355 prior keys. Verify compatibility, master order, flags, compiler output and no changes to either Fixed profile.
- [M3] The live test uses `testcases/tools/komp040_plan96_preview.ps1`. No switch applies by default. The -Apply sequence is Preview, optionally LivedIn and EndLivedIn, then Restore. Require the corresponding current receipt and a closed game. Use guarded new characters and a temporary save directory. Stop the stand before every profile change.
- [M4] Test paid travel, zero-gold refusal, both menu pages, NPC prompt and actual destination. Verify the one remaining lamp at the sign, the relocated light, and real actor mappings for all four new creature records. Enter the university and test the optional tavern from the street, then start the quest by dialogue. Direct interior jumps alone cannot prove door traversal.
- [M5] Run `python -I -X utf8 testcases/tools/komp040_complete_walk.py`. Neither the actor stopping at a lamp nor a game restart passes. Require all 42 waypoints and at least 120 seconds on foot. Preserve the crash evidence locally.
- [M6] Run `node testcases/tools/komp040_plan96_page.cjs` to check the review pages and `lua testcases/tools/komp040_magic96.lua` after building the magic trial. The Lua harness checks the actual mod scripts with UI doubles, not the in-game altar.

## Truth and mirror checks

| Source | Mirror | Command |
|---|---|---|
| Compiled launcher, approved game recipe, private catalogue, source comparison pages and scene manifest | Game and staged executables, approved files, private transfer set, local review pages and rendered cut | `python -I -X utf8 testcases/tools/komp040_delivery.py` |
| Translation modules | Plugin fields and Game.locres | `python -I -X utf8 testcases/tools/komp040_world96.py` and `python -I -X utf8 testcases/tools/komp040_lived96.py` |
| Runtime screenshot pairs and CPU measurements | Local controls and twelve scene selections | `node testcases/tools/komp040_plan96_page.cjs` |
