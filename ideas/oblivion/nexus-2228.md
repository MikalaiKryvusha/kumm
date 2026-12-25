# [Dynamic AI Behavior - Animals](https://www.nexusmods.com/oblivionremastered/mods/2228)

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу» · «нужна будет локализация и проверка на конфликтность». [AI] Proposed for 0.5.0. Translation and a check of conflicts before it goes in. [/AI] [Issue 31](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/31), closed when a pack holds it.

[OWNER] 2026-12-12 22:53 Minsk · Nikolai is interested subject to compatibility. Scope if included is Full RU and EN. No installation at the time of this decision. [Batch decisions](../../../OblivionRemastered/researches/92_mod_report.md). <!-- attribution-ok: OblivionRemastered/researches/92_mod_report.md, December 12 owner decision log, and KUMM commit 70a1c81a -->

Compare vanilla animal reactions to movement with creatures from ORWO. Check conflicts with other behavior, leveled lists and hunting jobs.

**13 December · [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md).** Separate evaluation, outside the main candidate. Built a private two-script adapter for all ten common animals per language. Verified byte-for-byte ORWO fields apart from the new script link. Check live behavior before selection.

[AI] 2026-12-13 · [Discussion and decision record](../../../OblivionRemastered/researches/99_komp_choices_ru.md). Discussion only. No final selection. V4 contains neither a deer check nor an explicit weapon-drawn condition. GetCurrentTime uses game hours. Check midnight rollover before considering adaptation. No deployment.

[OWNER] 2026-12-13 12:50 Minsk · [Approved Animals integration](../../../OblivionRemastered/plans/96_mod_queue.md#как-объединяем-orwo-krinikoblivionnpcmanager-и-dynamic-ai-behavior--animals). Retain ORWO baselines, NPCManager encounter choices and temporary Animals reactions in game seconds defined by the common world clock. No forced combat on fear. Verify new creature IDs separately. No stock V4 deployment. <!-- attribution-ok: OblivionRemastered/plans/96_mod_queue.md, December 13 selection and Animals decisions -->
