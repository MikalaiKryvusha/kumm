# Test cases 273 · Two goblins born with items of their own

> **Created:** 2026-12-23 16:43 +03:00 Minsk · by the seat `helper4`, on the seat `creatures`
> **Parent:** `plans/NEW_native_birth.md` of `feature/creature-generator`, step «Where they are handed over»
> **Status:** passed in the game on 23 December 2026, 21:05 to 21:26, [run report](reports/2026-12-23_komp050_native273.md). I7 not run
> **Outbound:** [runner](tools/komp-scene/actor272/run.py) · [probe](tools/komp-scene/actor272/native272.cpp) · [cases 272](TC_komp_native272.md) · the code of the game in `researches/132_birth_paths.md` of the branch, «how the factory hands over the items»

**Command:** `python -B -X utf8 testcases/tools/komp-scene/actor272/run.py go i1 goblins`, lock `kumm-altars`, 20 minutes, behind `testcases/tools/komp_hidden.py <output>` while he uses the machine, two starts of the game.

**Basis.** [OWNER] 23 December 2026 02:57 Minsk, verbatim in [GOAL.md](../GOAL.md#generation-and-inheritance-in-krinik-oblivion): the items of a creature are made by our manager. <!-- attribution-ok: his words stand in GOAL.md, section Generation and inheritance --> Contract 134: everything a life has is decided and given before anybody can see it.

**The question of this run.** Do prepared things, handed over inside the factory by the game's own two calls, belong to the creature from the first reading, does it wield them by itself, and are they the same things after a restart. Which things a level gets is not asked here, that rule is proven without the game in case 271.

The pair: CreatureGoblin3Berserker 0001FCB3, level 8 with 68 health in the game, a weapon and a shield from lists there. The first version of this case expected 187 and 688 health: it was written from Oblivion.esm, while AltarESPMain.esp of the remaster has the last word (68 health, 65 fatigue, attack 8 for 170, 300 and 4). Since 23 December 2026 21:05 `run.py check` compares both species with the installed plugins. Level 9 gets a steel mace, a leather shield and 9 gold. Level 37 gets a dwarven war axe, a dwarven shield and 37 gold.

| # | Case | Expected | Status |
|---|---|---|---|
| I1 smoke | Two copies by CreateFullActorCopy | Two goblins with a body and a mesh, level 9 with 75 health, level 37 with 275 | pass |
| I2 smoke | What the reference holds in the call of the factory | Exactly the three things of its level with their counts, no fourth row: nothing of the species, nothing rolled | pass |
| I3 smoke | The body after three seconds, picture `born.webp` and the meshes on it | Mace and leather shield on the first, dwarven axe and dwarven shield on the second, no command to equip | pass |
| I4 | Quicksave, quit, start, Continue | The same bodies with the same weapon and shield in the hands, health 69 and 275, picture `cold.webp` | pass |
| I5 | Death after the restart, the window of the pockets, pictures `pockets_L9.webp` and `pockets_L37.webp` | The three things of each, 9 and 37 gold, nothing twice | pass in i2. In i1 the console command had added the things of its source |
| I6 | Number of goblins near the hero after the restart | Three: the copied one and the two | pass |
| I7 control | The wolves of case 272 with the same probe, `go w2 wolves` | As on 23 December 05:17, no thing given | not run |

## Case 274 · a group the game makes by itself

**Command:** `python -B -X utf8 testcases/tools/komp-scene/actor272/run.py go e1 encounter`, the same lock, 20 minutes, two starts. Nobody places anything: the hero is set to level 40 and travels to cell 9 7 of Tamriel, where [the points](tools/komp_encounter_points.py) give goblins and mud crabs. The level of each head is thrown from the hero, the level of each find from the head, what a list gives at that level the game decides.

| # | Case | Expected | Status |
|---|---|---|---|
| E1 smoke | The hero arrives in a cell nobody has seen | At least three heads, each with a record of its own, level = ⌈40 × throw / 80⌉, at least 1, the first reading has that level and its health | pass, 21 heads |
| E2 smoke | Their bodies, pictures `met_0` to `met_2` | A body with a mesh each, armed goblins hold what the log says, the plate shows the level of the log | pass for bodies and weapons, the plate does not appear over a calm creature |
| E3 | Levels of the finds | The level of the head × its own throw / 80, rounded up, so up to 124 % of the head, one level higher where an open row stays empty. The first version of this case said «never above the head» and was wrong, rule 3.6 | pass, 25 lists |
| E4 | Quicksave, quit, start, Continue | The same heads with the same level and health, nothing rolled again for them | pass, 20 of 21, the game took the last one out of the world at the edge of the loaded area |
| E5 | The pockets of the best armed one, picture | The things of the log and nothing else | pass, seven things |

**What would refute the case:** a head with the level of the stock game · a body that stands without its weapon while the log gave one · a second group at the same point after the restart · an empty place where the stock game has goblins.

**Not covered:** the reset of a cell after three days, a point the save had filled before, summons, people, creatures of quests (left alone by design), the pelt of a wolf (a plain row, given as it stands), cost of a birth.

**What would refute the way of case 273:** another row in I2 · empty hands in I3 while I2 holds · things missing or doubled in I4 or I5 · a crash inside 67DD960, because the creature has no cell yet.

**Not covered here:** a natural encounter, things with an enchantment or a script, arrows and a bow, the things of death (`Profile::death`), a reset of the cell, persons (NPC_), theft from the pockets, cost.

Hygiene, 23 December 2026 16:42: `run.py check` connects five calls on a private copy of the game file, refuses a foreign call without a change, refuses a second connection, writes the numbers of both levels for the wolf and the goblin, leaves the species as it was.
