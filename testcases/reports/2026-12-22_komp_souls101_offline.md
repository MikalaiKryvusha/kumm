# Test run report — trapped souls top up partly filled gems, offline

**Created:** 2026-12-22 18:49 +03:00 Minsk · **Run by:** Claude Opus 5.6 · **Version/build:** KrinikOblivionSmartSoulGems, plugin source 63b550e, Steam 1.512.105.0

## 1. Work

[Plan 101](../../../OblivionRemastered/plans/101_smart_soul_gems.md), the rules of 13 December. Cases for the game: [TC_komp_souls101](../TC_komp_souls101.md).

## 2. Contour

The pinned executable in the Unicorn emulator, the plugin's own machine code beside it. Mocks: allocator, memset, locks, dynamic_cast, the message, the container of the owner's base form. Oracle for the choice of gems: `soul.lua` and `items.lua`. The game was not started.

## 3. Runs

- 2026-12-22 18:40 +03:00 · `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_souls101.py .work/ft_soul_gems/_work/dll .work/ft_soul_gems/github/mods/KrinikOblivionSmartSoulGems 600` · PASS
- 2026-12-22 18:48 +03:00 · `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_souls101_mutants.py .work/ft_soul_gems .work/ft_soul_gems/_work/mutants` · PASS

## 4. Checks

Hygiene: compiles with /W4 /WX, 29 altered bytes refused without a change, a second installation refused, no test entry in the shipped DLL.
Functional run: NONE in the game. Read offline: 610 inventories end with the same gems as the rules model (455 souls taken whole, 25 partly lost for want of room, 130 refused with the stock message, up to 10 gems for one soul). 26 captures into a single empty gem leave the same bytes as the stock function. Four menu call sites read the exact charge for 21 charges with two sets of capacities. Seven fields that disagree with the size are ignored. Without the plugin a gem with 640 reads as an ordinary soul of 400. All 15 deliberately broken versions are caught.

## 5. Found

- In a tie, two gems with equal room, the game's list order decides. The model takes the older gem. No rule of the owner covers it.
- The pack's variant of DynamicMagicCrafting does not set the soul capacities, my earlier note said it did. Corrected in the research.
- Not covered by any offline case: 659F4C0 and the torch, the Varla stone, the altar page itself, a save and a restart, hooks of Mainspring inside 66486C0, which our capture bypasses.

## 6. Traces

`.work/ft_soul_gems/_work`: disassembly of every function named in the research. Branches `feature/soul-gems` of both Oblivion repositories.

## 7. Verdict

partial — the rules and the numbers hold offline. The branch is not ready for the merge: no build step for the pack, no log line of the plugin, no game run.
