# Test cases — trapped souls top up partly filled gems

**Created:** 2026-12-22 18:47 +03:00 Minsk · **Under test:** KrinikOblivionSmartSoulGems, branch `feature/soul-gems` of both Oblivion repositories, plugin commit 63b550e
**Test basis:** [plan 101](../../OblivionRemastered/plans/101_smart_soul_gems.md), the owner's words of 13 December: pour until the gem is full, the rest goes into another gem of the inventory · design in `researches/NEW_soul_gems.md` of the branch
**Offline part:** [komp_souls101.py](tools/komp_souls101.py) on the game's own code, broken versions in [komp_souls101_mutants.py](tools/komp_souls101_mutants.py). It proves the choice of gems, the numbers the four menu places read and the refusal of altered code. It cannot prove anything below.

**Stand.** Guarded run under the machine lock as kumm-souls, saves and settings restored by hash. A disposable hero from a copy of a save. Souls are caught for real: Soul Trap on creatures of a known size, not written by the remote. Gems come from the console: petty 00023D67, lesser 00023D69, common 00015B8B, greater 00015B8C, grand 00015B8E, black 00000192, Azura's Star 00000193. Units below are reference units, 120 · 160 · 240 · 400 · 800 for the five sizes.

## Before anything else

| # | Case | Expected | Status |
|---|---|---|---|
| A1 smoke | Start with the plugin, load the hero | The OBSE log loads KrinikOblivionSmartSoulGems, the game is alive after 30 s | |
| A2 smoke | One empty grand gem, a common soul, then a petty soul | One gem, 240 then 360. No second gem is filled | |
| A3 smoke | Save, leave the game, start it again, load | The gem still holds 360. **If not, stop: the design falls** | |
| A4 control | The same two souls without the plugin | Two gems or the message that no gem is large enough, as in the stock game | |

## Pouring

| # | Case | Expected | Status |
|---|---|---|---|
| B1 | Grand gem at 640, an empty grand gem, a greater soul 400 | 800 and 240 | |
| B2 | Three empty petty gems only, a grand soul | Three gems at 120, the rest is lost, no message | |
| B3 | No gem at all, any soul | The message of the game, once | |
| B4 | A person with a black and an empty grand gem | Only the black gem is filled | |
| B5 | A creature with a black and an empty common gem | The common gem is filled, the black one stays empty | |
| B6 | Azura's Star at a petty soul, then a lesser soul | 280 in the star | |
| B7 | Two equal gems at 360 in one row, then a petty soul | 480 and 360, two rows | |
| B8 | A quest gem or a gem of another mod in the inventory | It is treated as in the stock game | |

## Using the charge

| # | Case | Expected | Status |
|---|---|---|---|
| C1 smoke | Recharge a weapon with a gem at 360 | The page shows the charge between a common and a greater soul, the weapon gets exactly the number shown | |
| C2 | Enchant at the altar with the same gem | The maximum charge follows the number, no crash. The word for the soul stays «Common» | |
| C3 | Use a star at 280, then catch a petty soul | The star is empty after the use, then holds 120 | |
| C4 | A gem filled before the plugin, from an old save | The same number as without the plugin | |

## Moving and neighbours

| # | Case | Expected | Status |
|---|---|---|---|
| D1 | Gem at 360 into a chest and back, dropped and picked up, sold and bought back | 360 each time | |
| D2 neighbour | Light a torch, let it burn, put it away, save and load | Its time runs as before, it uses the same field | |
| D3 neighbour | A Varla stone with a gem at 360 in the inventory | Weapons are recharged, the gem keeps 360 | |
| D4 | Remove the plugin, load the save | The game loads, the gem is an ordinary common soul, the altar works | |
| D5 | Time of one capture with 50 gems in the inventory | Well under 1 ms, measured by the plugin's own log line | |

## Dimensions left out

A gamepad. Followers who trap souls. Saves of the Fixed edition, the plugin belongs to Full. English and Russian differ only in the stock texts, one language is enough for everything except A1.
