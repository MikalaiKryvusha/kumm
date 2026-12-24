# Test cases — one smooth difficulty slider

**Created:** 2026-12-22 18:29 +03:00 Minsk · **Under test:** KrinikOblivionDifficultySettings, branch `feature/difficulty-scale` · **Basis:** the owner's word of 22 December 17:47 in [bug 191](../bugs/191_DONE_komp_damage_scale.md)

WHEN the player moves the slider, the damage the hero deals and the damage he takes shall change at once by 2^(|d| / 50), one up and the other down, d from −100 to +100: 2 at 50, 4 at 100 ([OWNER] 22 December 2026 21:48, verbatim in the bug).

## Without the game

`PYTHONPATH=.work/poison255/python python -X utf8 testcases/tools/komp_difficulty191.py <mod> <SDK include> <game exe>`

The game's own function 0x65A7DF0 runs in an emulator on the tables written by the mod.

- [x] Control, the stock tables: a spell of 6 gives 36, 21, 6, 2.4, 1.71 and 1. The first three equal the hits measured in the game in December.
- [x] Eleven positions from −100 to +100, both sides, with any step in the hero's own fields.
- [x] Healing and damage between others stay as they are. Values outside the scale and no number stay inside it.
- [x] A changed byte in the damage code: the mod refuses and the game keeps its own difficulty.

- [x] The menu half: `lua tools/pack050/test_difficulty_menu.lua github/mods/KrinikOblivionDifficultySettings` in the branch. 41 stops there and back through the four digits the game keeps, the damage of the native half at every stop, Reset with the stock default 2, a row built twice, other sliders untouched. Six broken versions caught.
- [x] The table: `tools/pack050/difficulty_menu.py <game> <out>` builds both languages, reads the mounted archive back and compares the six neighbour rows.

## In the game

**Put in for a run, nothing of it is installed now:** the DLL of `github/mods/KrinikOblivionDifficultySettings/build.py` into `MSPR/mods`, the folder `KrinikOblivionDifficultySettings` with `Scripts/main.lua` and an empty `enabled.txt` into `ue4ss/Mods`, the three files of `_work/menu/ru` into `Content/Paks/~mods`. Look first at the row itself: name, number, both ends, arrow keys, Reset.

**The rest is short.** [OWNER] 23 December 2026 16:51 Minsk · «Не понимаю, что по сложности можно так долго проверять. Если видно, что игра коэффициенты получила в тот же путь, которым нативно пользуется». The module writes into the table the game reads its damage from, so the positions are proven by reading the coefficients there, and one blow at the hero right of the middle proves the way into the damage. D3 needs no blow at every position, D5 needs the coefficient after a restart.

One target that stands still, the same spell and the same dagger, health read before and after. A named test save.

**First game, 23 December 2026 14:56:** D1, D2, D6 for step 3, D9, D10 in Russian and D12 pass, D3 in part, D5, D7, D8 and D11 open, [run d1](reports/2026-12-23_komp_difficulty_d1.md). **On candidate 8, 23 December 16:59:** D3 passes, the factors stand in the two tables the game reads, a blow takes 8 in the middle and 16 at +50, D5 and D10 in English pass too, [run c10](reports/2026-12-23_komp_cand8_c10.md).

| # | Case | Expected |
|---|---|---|
| D1 smoke | Slider in the middle, spell and dagger | Damage as in the stock game on Adept |
| D2 smoke | −100, −50, +50, +100, spell and dagger | ×4, ×2, ÷2, ÷4 of D1 |
| D3 | The same positions, the enemy hits the hero | ÷4, ÷2, ×2, ×4 |
| D4 | Move the slider in the middle of a fight | The next hit follows, no restart |
| D5 | Save, restart the game, load, hit before the menu was opened | The chosen difficulty is in force |
| D6 | Update with a saved step of the stock game, all six | The slider stands at −100, −50, 0, 30, 50, 100, the damage follows our line, not the step of the game |
| D7 | An arrow, an enchanted weapon, a spell over time, a poison | D2, the poison noted as seen |
| D8 neighbour | A fall, drowning, damage between two enemies, healing | As in the stock game |
| D9 neighbour | The other rows of the page, autosave switches | Work as before |
| D10 | Page in Russian and English, mouse, arrow keys, edges | One row, nothing cut off, the end stops |
| D11 | The mod removed | The game takes the step below, no error |
| D12 | Log | One line per change, nothing while playing |
