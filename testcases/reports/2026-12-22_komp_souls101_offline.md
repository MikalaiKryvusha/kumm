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

## 8. Second round, 20:50–21:00, version 0.2.0

**Why.** The first version poured in enchantment limits (120 … 800) and paid out in charge (150 … 1600), so two petty souls became 800 instead of 300. Section 4 above proved the module against the same wrong table, the stand could not see it. Now the stand reads the charge from the game's settings and counts the energy before and after in that unit.

- 20:55 +03:00 · `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_souls101.py .work/ft_soul_gems/_work/dll 600` · PASS. 29 altered bytes refused. Every charge in steps of 50 read exactly at the four menu places with two different sets of settings. 614 inventories end as the rules say (394 whole, 23 partly lost, 197 without room), gems born with a soul among them. 26 captures equal to the stock function byte for byte. Settings that do not rise leave the capture to the game. A log line takes 6 µs with its write.
- 20:56 +03:00 · `… komp_souls101_mutants.py .work/ft_soul_gems .work/ft_soul_gems/_work/mutants3` · all 18 broken versions caught.
- 20:53 +03:00 · `_work/compare_rules.py` · the rules in the stand and the old `soul.lua` with the same numbers agree in 20000 inventories. After that the Lua model, its ledger and its test `komp_soul_gems.lua` were removed.
- 20:58 +03:00 · `_work/try_add.py` with the catalogue of candidate 0.4.2 (full13) · the build step adds the plugin to the four Full variants and to no Fixed one, a second call changes nothing, a foreign copy is refused.

Build: KrinikOblivionSmartSoulGems.dll, 151040 bytes, SHA-256 93839ab3ea3f…

Functional run: still NONE in the game. Verdict stays partial.
