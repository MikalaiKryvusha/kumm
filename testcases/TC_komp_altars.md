# Test cases · the two altars by the Intelligence of the hero

> **Created:** 2026-12-23 19:44 +03:00 Minsk · by the seat `helper7`
> **Parent:** `researches/NEW_magic_altars.md` of `feature/magic-altars` · the gems in [TC_komp_souls101](TC_komp_souls101.md), section E
> **Status:** section A passes without the game. Section B was in the game on 23 December 2026, 21:45 to 22:03, [run](reports/2026-12-23_komp050_altars.md): B1, B2, B4, B7 and B8 pass, B3 and B5 in part, B6 and B9 wait for the repeat, `komp-souls/altars.py go`
> **Outbound:** [stand](tools/komp_altars.py) · [broken versions](tools/komp_altars_mutants.py) · [stand of the gems](tools/komp_souls101.py)

## Current price checks · 28 December 2026

[Live observations](reports/2026-12-28_coord33.md#installed-spell-altar). The final fire spell row, not the input offsets, identifies the job. The 60 and 2 requests yielded 63 points for 3 s. Controls for the ring must check ItemToEnchant_Text even before the player names the ring. On a new name, check the selected item separately from the editor, prices, wallet and selected gem. Reject conflicting labels, another root, missing item caption, duplicate paths and mismatched totals before paying.

[Decision 075](../interviews/interview_075_altar_power.md). The previous A and B price expectations describe the old module. Keep their spell limits, gem and merchant controls.

| Case | Action | Expected result |
|---|---|---|
| C1 smoke | Enchant the 6100 ring at current Intelligence 49, 50, 51, 100, 200, 300, 400 | 6100, 6100, 5863, 1525, 381, 169, 95 |
| C2 | Make a 1010 spell at 100. Repeat a 1000 job at 100 and 200 | 253, 250 and 63 including both half-coin ties |
| C3 | Empty job, cheap positive job, late progression and boosted Intelligence | Zero, at least one coin, no fixed ten-coin plateau. Reverting the boost restores the earlier quote |
| C4 | Repeat each paid case with one coin short and then exact funds. Cancel and reopen first | No debit on refusal or cancellation. One debit for one completed job, including combined constant effects rounded once |
| C5 | Check a merchant, staff, gem, spell limits, save and cold restart, and matched frame times | No merchant discount or changed capacities. The created item survives and there is no new polling or frame regression |
| C6 | Stock and Intelligence pairs (6451,51), (5668,53), (19315,54) | 6200, 5044, 16559. Converting to single precision before rounding would overcharge by one in each case |
| C7 | Change the ring or soul gem after preview, then switch back | The visible label and whole fee follow the current selection. The initial quote returns without a debit |

## Historical checks through 0.3.0

**Basis.** His words of 13 December in plan 96 of the pack: 200, 200 and 240 at Intelligence 100, an ever flatter curve above, «условно 10 золотых на интеллекте 100, а после этого сохраняется этот минимальный ценник», the natural logarithm, 800 for the grand gem. <!-- attribution-ok: his words stand in ../../OblivionRemastered/plans/96_mod_queue.md, lines 43 and 56 --> Interview 061 Q2, B: below 50 the formula goes on down. His line of 23 December 16:07: 1600 is twice as strong as 800.

Modules: KrinikOblivionMagicAltars 0.1.0 for the sliders and the fee, KrinikOblivionSmartSoulGems 0.5.0 for the limit of an enchantment.

## A · Without the game, 23 December 2026 19:43

| # | Case | Expected | Status |
|---|---|---|---|
| A1 smoke | The agreed table, 30 to 300 | 60/72 at 30, 100/120 at 50, 200/240 at 100, 269/323 at 150, 361/433 at 300 | pass |
| A2 boundary | Every Intelligence from 0 to 1000 | Limits never fall, fees never rise | pass |
| A3 | The 16 changed places in the game's own code, 208 runs | The right number, every other register and the flags as the game leaves them | pass |
| A4 | A spell bought with 9, 10 and more gold | At 100 nine are refused, ten are enough | pass, 168 purchases |
| A5 failure | One altered byte in any of the places | The module stays off and changes nothing | pass, 131 bytes |
| A6 neighbour | The shop of finished spells | Its three places are untouched | pass |
| A7 | The limit of an enchantment, 172 charges at nine values of Intelligence | 523 at 50, 800 at 100, 1077 at 150 for a full grand gem, half of it for 800 | pass |
| A8 control | Nine broken versions of the module | Each turns the stand red | pass, 9 of 9 |
| A9 | The fee of a constant effect, page and altar, one and two effects, nine values of Intelligence | The game's own up to 50, 10 from 100 on, two effects are one work | pass, 90 cases, 0.3.0 |

## B · In the game, one run

Set the Intelligence through the remote, house rule 48c. The log `OBSE/Plugins/KrinikOblivionMagicAltars.log` has a line for every new value.

| # | Case | Expected | Status |
|---|---|---|---|
| B1 smoke | The altar of spells, Fire Damage on target, Intelligence 100 | The sliders end at 200, 200 and 240 s, the fee is 10 | pass |
| B2 | The same at 30, 50 and 150 | 60, 100 and 269 for the strength. The fee at 30 and 50 is the one of the game | pass, 30 pays the least fee of 10 where the game asks 9 |
| B3 | Buy the spell of strength 200 with exactly 10 gold, cast it | It is in the magic menu, the purse is empty, the damage is 200 | pass, t1: the purse is empty, 132 of damage beside 46 of the spell of 70 |
| B4 boundary | The same with 9 gold | The altar refuses | pass, «У вас недостаточно золота.» |
| B5 | The altar of enchanting, a sword and a gem of 1600/1600 at 100 | The strongest effect costs 800, the fee is 10 and 10 gold leave the purse | pass by its numbers, t1: strength 200 for 11 s costs 753 of 800, one second more would be 821. Fee 10, purse 0, the sword is there |
| B6 | A gem of 800 in place of it | 400 | pass, [t2](reports/2026-12-23_komp045_t2.md) |
| B7 neighbour | The shop of a mage, the price of one spell before and after the module | The same price | pass by memory: the three places of the shop are the bytes of the game file, the shop was not opened |
| B8 | A potion of Intelligence, then the altar | The limits of the higher value | pass, 120 gives 234 |
| B9 | Save, quit, load | The spell and the sword as they were made | pass on c6, [report](reports/2026-12-24_komp045_c5_c6.md) |
| B10 | A ring with Fortify Attribute and a grand gem at 50 and at 100, 0.3.0 | 6100 gold at 50 as in the game, 10 at 100 | pass, [t2](reports/2026-12-23_komp045_t2.md), before 0.3.0 it was 6100 at 100 too |

**Refuted if** the page, the check and the purse show different sums, a slider jumps back to 100, or the shop is cheaper than before.
