# Test cases — trapped souls top up partly filled gems

**Created:** 2026-12-22 18:47 +03:00 Minsk · **Under test:** KrinikOblivionSmartSoulGems 0.2.0, branch `feature/soul-gems` of both Oblivion repositories
**Test basis:** [plan 101](../../OblivionRemastered/plans/101_smart_soul_gems.md), the owner's words of 13 December: pour until the gem is full, the rest goes into another gem of the inventory · design in `researches/200_soul_gems.md` of the branch
**Offline part:** [komp_souls101.py](tools/komp_souls101.py) on the game's own code, broken versions in [komp_souls101_mutants.py](tools/komp_souls101_mutants.py). It proves the choice of gems, the numbers the four menu places read and the refusal of altered code. It cannot prove anything below.

**Stand.** Guarded run under the machine lock as kumm-souls, saves and settings restored by hash. A disposable hero from a copy of a save. Souls are caught for real: Soul Trap on creatures of a known size, not written by the remote. Take rats 00025314 for a petty soul, sheep only faint ([OWNER] 22 December 2026 21:05 «Спамь себе смертных крых и на них тестуруй»). Gems come from the console: petty 00023D67, lesser 00023D69, common 00015B8B, greater 00015B8C, grand 00015B8E, black 00000192, Azura's Star 00000193. Numbers below are the game's own charge, 150 · 300 · 800 · 1200 · 1600 for the five sizes (until 22 December 20:50 the cases counted in enchantment limits, [why that was wrong](../../OblivionRemastered/plans/101_smart_soul_gems.md)).

**One command** for A1 to A3 and the spill: `python -X utf8 testcases/tools/komp-souls/souls.py go <run> .work/ft_soul_gems/_work/dll`. It takes the lock as kumm-souls, starts the game twice and cleans up. The plugin writes one line per capture into its log: size, every gem with its charge before and after, what was lost, microseconds.

## Before anything else

| # | Case | Expected | Status |
|---|---|---|---|
| A1 smoke | Start with the plugin, load the hero | The plugin's own log says «on», the game is alive after 30 s | pass, [run s1a](reports/2026-12-22_komp_souls101_game1.md) |
| A2 smoke | One empty grand gem, a petty soul, then a common soul | One gem, 150 then 950. No second gem is filled | pass, [game 2](reports/2026-12-22_komp_souls101_game2.md) |
| A3 smoke | Save, leave the game, start it again, load, one more petty soul | The log pours from the kept charge, 1100 to 1250. **If not, stop: the design falls** | pass, 1100 to 1250 after the restart, [game 2](reports/2026-12-22_komp_souls101_game2.md) |
| A4 control | The same two souls without the plugin | Two gems or the message that no gem is large enough, as in the stock game | pass on 0.4.2, 22 December 22:50: «Вы захватили душу!», then «В вашем инвентаре нет достаточно большого камня душ для захвата этой души.», [game 2](reports/2026-12-22_komp_souls101_game2.md) |

## Pouring

| # | Case | Expected | Status |
|---|---|---|---|
| B1 | Grand gem at 1250, two grand gems from the shop with a petty soul (000382DB), a greater soul 1200 | 1600 and 1000, the second shop gem keeps 150 | 1600 and 1000 seen in [game 2](reports/2026-12-22_komp_souls101_game2.md), the second shop gem was not read |
| B2 | Three empty petty gems only, a grand soul | Three gems at 150, the rest is lost, no message | |
| B3 | No gem at all, any soul | The message of the game, once | |
| B4 | A person with a black and an empty grand gem | Only the black gem is filled | |
| B5 | A creature with a black and an empty common gem | The common gem is filled, the black one stays empty | |
| B6 | Azura's Star at a petty soul, then a lesser soul | 450 in the star | |
| B7 | Two equal gems at 950 in one row, then a petty soul | 1100 and 950, two rows | |
| B8 | A quest gem or a gem of another mod in the inventory | It is treated as in the stock game | |

## Using the charge

| # | Case | Expected | Status |
|---|---|---|---|
| C1 smoke | Recharge a weapon with a gem at 950 | The page shows 950, the weapon gets exactly that much | pass with 450, 22 December 23:17: the soul counts as «Малая душа», 300 in the stock game, the page offers 329, all that the sword lacked (3911 of 4240). The gem is gone after it, its rest of 121 too, [new rule of the owner](../../OblivionRemastered/plans/101_smart_soul_gems.md) |
| C2 | Enchant at the altar with the same gem | The maximum charge follows the number, no crash. The word for the soul stays «Common» | |
| C3 | Use a star at 450, then catch a petty soul | The star is empty after the use, then holds 150 | |
| C4 | A gem filled before the plugin, from an old save | The same number as without the plugin | |

## Moving and neighbours

| # | Case | Expected | Status |
|---|---|---|---|
| D1 | Gem at 950 into a chest and back, dropped and picked up, sold and bought back | 950 each time | |
| D2 neighbour | Light a torch, let it burn, put it away, save and load | Its time runs as before, it uses the same field | |
| D3 neighbour | A Varla stone with a gem at 950 in the inventory | Weapons are recharged, the gem keeps 950 | |
| D4 | Remove the plugin, load the save | The game loads, the gem is an ordinary common soul, the altar works | |
| D5 | Time of one capture with 50 gems in the inventory | Well under 1 ms, measured by the plugin's own log line | |

## E · wear, module 0.3.0, `feature/soul-wear`

Basis: [OWNER] 22 December 2026 23:15 to 23:41 Minsk, [plan 101](../../OblivionRemastered/plans/101_smart_soul_gems.md). Green on the stand without the game on 23 December 02:52. First run in the game on 23 December 07:33.

| # | Case | Expected | Status |
|---|---|---|---|
| E1 smoke | A gem of 450/1600, a sword that lacks 329 | The sword is full, the gem stays with 121/1271, log line «worn» | pass, 450/1600 minus 16 is 434/1584, [run](reports/2026-12-23_komp_soul_wear.md) |
| E2 smoke | The recharge window, the inventory row, its details, the altar row | «121/1271» in place of the word. No empty line, no raw key | the window passes, «Заряд: 450/1600». The row at the altar fails, «Заряд: Малая», [run](reports/2026-12-23_komp_soul_sentence.md). The row and the details of the inventory were not looked at **0.3.1:** pass at the altar too, «Заряд: 450/1600» in the list, 23 December 12:47, [section 8](reports/2026-12-23_komp_soul_sentence.md). The details page of the inventory is not looked at |
| E3 | The same gem, a sword that lacks more than 121 | The gem reads 0/1150 and stays | pass, 434/1584 to 0/1150, [run](reports/2026-12-23_komp_soul_wear.md) |
| E4 | A soul into the gem of E3 | It stops at 1150, the rest goes on | pass, a soul of 1200 stops at 1150, [run](reports/2026-12-23_komp_soul_wear.md) |
| E5 boundary | A full petty gem 150/150 used up whole | The gem is gone, its quick key too | pass, 150/150 is gone, [run](reports/2026-12-23_komp_soul_wear.md). The quick key was not looked at |
| E6 | Enchant with a gem of 950/1600 | The weapon gets 950, the gem reads 0/650 | pass with 450/1600: the altar offers 450, the gem reads 0/1150, [run](reports/2026-12-23_komp_soul_sentence.md) |
| E7 | Azura's Star at 1600, a sword that lacks 329 | 1271/1600, never gone | pass, 1200/1600 to 1171/1600, [run](reports/2026-12-23_komp_soul_wear.md) |
| E8 | A sold full gem 000382DF, a sword that lacks 100. Then the same until it is empty | 1500/1500. Drained, an empty gem of the same size lies in the inventory with the wear | partial, 1600/1600 to 1267/1267, [run](reports/2026-12-23_komp_soul_wear.md). Drained to nothing is open |
| E9 | Save, quit, load with the gems of E3 and E8 | The same numbers | pass, three gems with the same numbers, [run](reports/2026-12-23_komp_soul_wear.md) |
| E10 | The strongest effect the altar offers with a gem of 1600/1600, of 1500/1500 and of 950/1600, Intelligence 100 | Module 0.5.0: 800, 750 and 475. Half of it is the setting of the pack, the Intelligence of 100 doubles it, [altars](TC_komp_altars.md). At 50: 523, 490 and 310 | pass in the game for the five full gems at 50, 100 and 150, [t2](reports/2026-12-23_komp045_t2.md) |
| E11 smoke | Fortify Attribute on a ring with gems of 1600, 800 and 150 | +61, +31 and +6. Module 0.3.1 and the stock altar with Better Enchanting: +61, +59 and +57 | pass in the game, read from the fee at 50, [t2](reports/2026-12-23_komp045_t2.md) |
| E12 | A gem of 800 on the altar, a weapon with an effect that costs more than 400 and less than 800 | The page says it is too much, the altar makes nothing. The first text of this case changed the gem under an effect, the game takes the effect off then, run t1 | pass, [t2](reports/2026-12-23_komp045_t2.md) |
| E13 neighbour | A sigil stone, a gem of another mod, Azura's Star at 1271 | The sigil stone as in the stock game, the others on the same line, the star 317 | the last two pass on the stand without the game |

**What decides about the strength of an enchantment, open since 23 December 2026 16:04.** Pouring, spilling and wear were compared with his orders word by word and with the lines of the module, they agree. The strength at the altar was never ordered: the game asks for one of five sizes, the module gives the size that fits the charge, so a full worn gem 1500/1500 counts one step lower than a new one. [OWNER] 16:01 to 16:03 Minsk · «при чем тут великий камень? или мы сделали универсальную локигу заливки душ и переливки в другие камни свободные?» · «по твоему примеру в этот камень больше НИЧЕГО НЕ ВОЙДЕТ вообще, он уже ЗАРЯЖЕН полностью!» · «Если не понял - спроси меня, согласуй». Asked in the chat of helper3, for 1500/1500: by the charge without steps · as now, 200, with a line in the guide · by the size of the gem, 400.

✅ **Decided: the altar goes by the charge, in one straight line.** [OWNER] 23 December 2026 16:07 Minsk · «Зачарование на алтаре переделываем. Она смотрит на заряд, который можем взять из каменя. 5 фиксированных размеров душ отменяем.» · «можно зачаровать кааменем с зарядом 800, а можно 1600 - второй заряд будет сильнее в два раза. Так теперь будут работать алтари» · «чем больше заряд в камень герой может поймать и принести такой камень к алтарю зачарования, тем сильнее зачарование может сделать герой». So limit = limit of the grand soul × charge / charge of the grand soul, with the settings of Full 400 × charge / 1600: 150 → 37.5, 800 → 200, 1200 → 300, 1500 → 375, 1600 → 400. The table was shown to him at 16:07. 16:09, to the question about a full worn gem of 1500/1500 beside 400 for a new one: «Ответ: по заряду пропорционально», so 375.

🔴 **The soul gems leave 0.4.3 altogether, the altar comes first.** [OWNER] 23 December 2026 16:09 Minsk, to the coordinator main043b · «давай камени в 0.4.3 не брать. я вижу, что алтарь сровно еще не доделан». So the whole module goes into the version after it, together with the line «Заряд», and the paragraph below is the order of that work without a date.

**The work, seat helper3, ordered by the coordinator main043b on 23 December 16:09,** put after the release by him at 16:10. Own folder and branch, never `.work/ft_build43`. Done when the page of the altar shows the limit 400 × charge / 1600 as a number for gems of 800, 1500 and 1600 and for a worn one · a black gem and Azura's Star are looked at · E1, E3 to E7 and E9 hold · Better Enchanting beside it does not quarrel, the line «Заряд» is whole, both languages · a run report, the build number and the digest for `SEEN`. The code is read by helper4 or the coordinator.

Not covered by the stand: pouring into worn gems beside random others (one case only), the six broken versions of `komp-souls/wear_mutants.py`, which has not run.

## Dimensions left out

A gamepad. Followers who trap souls. Saves of the Fixed edition, the plugin belongs to Full. English and Russian differ only in the stock texts, one language is enough for everything except A1.
