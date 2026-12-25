# [Better Oblivion Crisis - Daedra Roam Wilderness - OBR](https://www.nexusmods.com/oblivionremastered/mods/309)

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу». [AI] Proposed for 0.5.0. [/AI] [Issue 32](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/32), closed when a pack holds it.

[OWNER] 2026-12-12 22:57 Minsk · Conditional on compatibility. Scope if included is Full RU and EN. No installation at the time of this decision. [Batch decisions](../../../OblivionRemastered/researches/92_mod_report.md). <!-- attribution-ok: OblivionRemastered/researches/92_mod_report.md, December 12 owner decision log, and KUMM commit 70a1c81a -->

Compare file 5297 with ORWO Unleveled patch 7590, effective spawn lists, names and translation. No variant chosen yet.

**13 December · [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md).** Separate evaluation, outside the main candidate. Retrieved 5281 and compared 5297 with 7590. The old patch lost nine level 18 Ebony Warrior entries. Rebuilt 11 lists on ORWO 1.6 retaining both sources. Optional encounter frequency remains untested.

[AI] 2026-12-13 · [Discussion and decision record](../../../OblivionRemastered/researches/99_komp_choices_ru.md). The two nested lists in Halved Spawns override the base FormIDs, with a possible two Dremora rolls on a selected entry. No story-stage gate in these lists. No deployment.

[OWNER] 2026-12-13 11:52 Minsk · «нет, даэдра могут появляться всегда, но поставим на разные этапы игры разные проценты шанса встречи» · «мне нравится твое предложение». Approved 1%, 4%, 8%, 4%, 2% of nonempty wilderness encounters before Find the Heir, after Find the Heir, Dagon Shrine, Paradise and the finale respectively. A pair of Dremora counts once. Separate from gate behavior. Current static trial does not implement these odds.

[OWNER] 2026-12-13 12:01 Minsk · [Plan 96, owner wording](../../../OblivionRemastered/plans/96_mod_queue.md). Merge contributions at build time into one resolved list per habitat. [AI] Preserve intentional duplicate weights and nested empty outcomes. In Oblivion.esm REFR 00064CCC points to LL1WildernessForest 000343DD. In the 1.6 trial that list has 12 entries including a nested 55% empty trophy roll. Both language profiles have ORWO as sole contributor to the 11 target LVLC records before adding Crisis. The separate static patch keeps the 12 forest entries and adds four, with no stage switching yet.
