# The 42 mods he approved and no player has · a draft of versions

> **Created:** 2026-12-24 22:23 +03:00 Minsk · seat care047, for the coordinator main045l
> **Parent:** [the table of the cards](README.md#does-a-player-have-it) · [the list for Nikolai](../../reports/komp_wishes_2026_12_24_ru.md)
> **Status:** ✅ he answered on 25 December 2026 13:28, [interview 063](../../interviews/interview_063_komp_mods42.md): 35 of the 42 stay. The versions stand in [the table for him](../../reports/komp_approved_mods_versions_ru.md), the build steps below stay valid
> **Outbound:** his words: OblivionRemastered [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md) and [plan 104](../../../OblivionRemastered/plans/104_after_review.md) · the towns: [plan 112](../../../OblivionRemastered/plans/112_settlements.md)

**Most of the work exists.** For 13 to 15 December the pack repository holds build steps that stood in the private Full of 685 files: `tools/pack040/balance111.py` (Thieves Guild, blessings), `loot106.py` (prices, loot, weights), `review106.py` (the returning small mods), `world96.py` (wild places, inns, gates, lanterns, travel, traps), `crisis_trial.py` and `random_gates.py`, `animals_trial.py`, `lived_trial.py`, `settlements112.py`. They were written against pack 0.4.0. So each batch is: put the step on today's base, compare the records with the audit of [epic 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), one run in the game, both languages.

## [AI] The draft

| Batch | What the player gets | Mods | Build step | Why here |
|---|---|---|---|---|
| **1. Small rules,** first pack behind 0.4.7 | Stronger blessings, ×5 at the fence of the Thieves Guild, prices of clothes, jewels and books, traps and campfires, fast travel only to towns he has seen, new voices of trolls and flame atronachs, the sprint with closed palms | 4428, 732, 2967, 2716, 1701, 259, 3944, 3950, 384 | balance111, loot106, world96, review106 | records alone, no new places, a wrong one is taken out without harm to the save |
| **1a. Our own small ones,** the same pack | The amulet stays on the chest, the chime of nirnroot from afar, dead skeletons do not stretch, people greet from near, water in the wells | 5865, 5797, 5672, 234, 5505 | the amulet is written, branch `feature/amulet` of 23 December, the others not begun | each a small module or a few records |
| **2. With its skill,** epic 176 | Marks in the menu of alchemy with Alchemy · tired archers and lasting arrows with Marksman | 2954 · 3782, 3787, 833 | none for the marks · review106 | two mods on one mechanic would be made twice |
| **3. The wild,** 0.5.0 with the generator | New beasts, fish and ghosts, animals that flee or stand, rare Daedra, gates that open anew after seven days, wars of goblins, better fighters, loot by the level | 2207, 4028, 4173, 2228, 309, 4040, 2973, 2792, 2269 | world96, animals_trial, crisis_trial, random_gates, loot106, review106 | his order of 13 December: one list for each kind of country, and that list belongs to the generator |
| **4. Places,** 0.5.0 or a pack of its own behind it | The living Imperial City, houses to buy at the edge of the towns, Pell's Gate, wayshrines, Bruma, the Elven Gardens, Wither's Lodge, inns, county gates, lanterns, the island, the flock, paid travel | 4405, 4497, 3876, 3967, 2727, 4043, 1797, 4171, 1834, 3433, 2892, 2357, 1496 | lived_trial, settlements112, world96 | new cells and people stay in a save, texts want a translation, houses and doors want a walk |
| **5. Rain and cold** | Breath in the frost, drops in the rain | 5868 | none | a module of its own on the events of the weather |

**One is overtaken.** Fewer double potions, 3776, was approved on 13 December. On 24 December he agreed another rule for Alchemy, the first bottle always and the others by the chain, [epic 176](../../../OblivionRemastered/plans/176_EPIC_skills_without_end.md). [AI] So 3776 leaves the list, one line to him is enough.

## What can go wrong

- **High: two old crashes of the trial pack have no cause,** a door by the lake and a start, [bug 09](../../../OblivionRemastered/bugs/09_world96_stand_crashes.md). They come before batches 3 and 4.
- **High: the base has moved.** Between 0.4.0 and 0.4.6 came own modules for light, altars, soul gems, sneaking and four repairs of records (bugs 273, 275, 288, 290). A step of December may take one of them back, the same way Bashed Patch did.
- **Medium: memory and frames of batch 4,** never measured beside today's pack.
- **Low: the sheep lay below the ground after a far transfer,** [bug 190](../../bugs/190_komp_meadow_return.md).

## His to decide

1. The order of the batches, and whether the places become a version of their own.
2. Whether 3776 goes.
