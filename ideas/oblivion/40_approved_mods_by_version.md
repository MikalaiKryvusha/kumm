# Approved mods by version after interview 063

> **Created:** 2026-12-24 22:23 +03:00 Minsk · seat care047, for the coordinator main045l
> **Parent:** [the table of the cards](README.md#does-a-player-have-it) · [the list for Nikolai](../../reports/komp_wishes_2026_12_24_ru.md)
> **Status:** ✅ he answered on 25 December 2026 13:28, [interview 063](../../interviews/interview_063_komp_mods42.md): 35 of the 42 stay. The versions stand in [the table for him](../../reports/komp_approved_mods_versions_ru.md), the build steps below stay valid
> **Outbound:** his words: OblivionRemastered [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md) and [plan 104](../../../OblivionRemastered/plans/104_after_review.md) · the towns: [plan 112](../../../OblivionRemastered/plans/112_settlements.md)

**Most of the work exists.** For 13 to 15 December the pack repository holds build steps that stood in the private Full of 685 files: `tools/pack040/balance111.py` (Thieves Guild, blessings), `loot106.py` (prices, loot, weights), `review106.py` (the returning small mods), `world96.py` (wild places, inns, gates, lanterns, travel, traps), `crisis_trial.py` and `random_gates.py`, `animals_trial.py`, `lived_trial.py`, `settlements112.py`. They were written against pack 0.4.0. So each batch is: put the step on today's base, compare the records with the audit of [epic 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), one run in the game, both languages.

## Release allocation, 25 December 2026

[Plan 182](../../../OblivionRemastered/plans/182_komp047.md) and [epic 186](../../../OblivionRemastered/plans/186_EPIC_komp050_release.md) supersede the pre-interview draft. See [the owner's version table](../../reports/komp_approved_mods_versions_ru.md) for the Nexus IDs and [interview 065](../../interviews/interview_065_komp_050_pictures_version.md) for the provisional number of the next release.

| Batch | Status | What to check |
|---|---|---|
| 0.5.0 Full | 18 changes in the trial, including four in-house adaptations and combat styles | Plan 187, all gameplay gates. Alchemy and the native rings also belong to this version. |
| Owner previews | Sprint and Bruma | Keep out until approval. |
| Later | Remaining 15 approved ideas | Generator and item quality move after 0.5.0. The next number, 0.6.0, is provisional. No individual dates promised. |
| Declined | Seven exclusions from interview 063 | Never restore the old draft groups by copying a historical manifest. |

**One is overtaken.** Fewer double potions, 3776, was approved on 13 December. On 24 December he agreed another rule for Alchemy, the first bottle always and the others by the chain, [epic 176](../../../OblivionRemastered/plans/176_EPIC_skills_without_end.md). [AI] So 3776 leaves the list, one line to him is enough.

## What can go wrong

- **High: two old crashes of the trial pack have no cause,** a door by the lake and a start, [bug 09](../../../OblivionRemastered/bugs/09_world96_stand_crashes.md). They come before batches 3 and 4.
- **High: the base has moved.** Between 0.4.0 and 0.4.6 came own modules for light, altars, soul gems, sneaking and four repairs of records (bugs 273, 275, 288, 290). A step of December may take one of them back, the same way Bashed Patch did.
- **Medium: memory and frames of batch 4,** never measured beside today's pack.
- **Low: the sheep lay below the ground after a far transfer,** [bug 190](../../bugs/190_komp_meadow_return.md).

## His to decide

1. The order of the batches, and whether the places become a version of their own.
2. Whether 3776 goes.
