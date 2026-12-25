# [Max Possible Oblivion Gates](https://www.nexusmods.com/oblivionremastered/mods/4040)

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу». [AI] Proposed for 0.5.0. [/AI] [Issue 33](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/33), closed when a pack holds it.

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Postgame approved: quarter of the crisis chance, cap 30 after MQ16. Using the peak 50% as the reference gives 12.5%. During crisis 90. Seven game-day cooldown per site. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/4040?tab=posts). Comment coverage is partial, no complete transcript.

[OWNER] 13 December 2026, 02:27 Minsk. Plan to restore gates reopening across Cyrodiil after individual closures. This is a Full candidate. Not installed. The historical played list, line 121 in _config/modlist-2025-06.md and the old manifest name Reopen 1.0, with a cap of 100. The retained refresh is Always Reopen 1.1. <!-- attribution-ok: OblivionRemastered/plans/96_mod_queue.md, December 13 selection and Animals decisions -->

Check differences between the historical and refreshed rules, whether reopening depends on the main quest and how the cap is applied. Verify the [UORP compatibility patch](https://www.nexusmods.com/oblivionremastered/mods/5696) against installed UORP and this specific variant. Check ordinary gates separately from Kvatch and scripted quest gates, including the end of the main story. Verify closure, return to a closed site, map state, a save and reload and the weather. Keep active gate weather. Do not silently include Disable Random Oblivion Gate Weather. Inspect player-facing text and any Russian translation. Reconcile any overlaps with ORWO and Better Oblivion Crisis. No live result yet.

**13 December · [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md).** Separate evaluation, outside the main candidate. Compared 14935, 19412, 19413 and UORP patch 23921. The old cap is 100. Both 1.1 variants enforce 90 on MQ03 stage 100, but only Always Reopen repeatedly forces randomGateChance to 100. The UORP patch reproduces all three installed quest records. Russian drafts prepared separately. Late quest and save checks remain open.

[OWNER] 2026-12-13 · [Discussion and decision record](../../../OblivionRemastered/researches/99_komp_choices_ru.md). Select Reopen 1.1 (19412) with UORP patch 23921. No post-finale policy chosen. MQ16Script zeroes both settings, while Reopen can restore the cap. Check real transitions. No deployment.

[OWNER] 13 December 12:17–12:19 Minsk · «в этой локации если врата закрыл, то новые могут появиться случайно, но не раньше чем через 7 дней после закрытия» · «лимит врат в мине в 90 тоже хорошо». Keep cap 90. Require a saved per-site cooldown of 168 elapsed game hours starting at actual closure. At expiry resume random eligibility, without forcing a spawn. Reopen 1.1 does not implement that cooldown.

## Original Nexus description

Nexus API 1.1, retrieved 2026-12-13. External material, local reference only.

    In vanilla Oblivion, only a maximum of 60 Oblivion gates can open in a single playthrough despite there being a total of 100 potential locations. [url=https://en.uesp.net/wiki/Oblivion:Oblivion_Gates#Maximum_Number_of_Gates_and_Timeline]Source: UESP[/url]

     The maximum gates value changes as you progress through the main quests, as well as the % chance of them opening when you get close enough.

    This mod sets the maximum value to 90 so now all 100 gates [i]can[/i] spawn (including the mandatory 10), but are not guaranteed to.



    I have included a version of this mod that allows gates to reopen after they are closed, which is tied to the vanilla % chance value.

    [b]Update 1.1:[/b] I have included an additional version that allows gates to reopen after they are closed and sets the chance to 100%. All versions now also update their associated values in the event that the related quests have already been completed. You will know when any values needed updating if the mod displays a message.
