# [Wither's Lodge](https://www.nexusmods.com/oblivionremastered/mods/1797)

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу». [AI] Proposed for 0.5.1. [/AI] [Issue 41](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/41), closed when a pack holds it.

[OWNER] 27 December 2026 16:00 Minsk · «Что такие сильно имбаланстные вещи убрал - правильно сделал». [AI] Said of the 122 treasures, the four altars and the purse of 65535 gold that stay out, `tools/pack050/lodge.py`. His yes to the house itself stands since 12 and 25 December. [/AI]

[OWNER] 27 December 2026 16:40 Minsk · «Задавая этот вопрос координатору 22, я ждал развернутый ответ с описанием мода, но не дождался.» [AI] Coordinator 23 gave it at 16:42: outside, inside, who lives there, how it is found, what stays out, with three stills of 13 December on his phone page. 75 stores in the house keep what is laid into them, read in the files by people21. New stills with his graphics are still owed after the run of 0.6.0. [/AI]

[OWNER] 2026-12-12 22:43 Minsk · Approved by Nikolai. Scope if included is Full RU and EN. No installation at the time of this decision. [Batch decisions](../../../OblivionRemastered/researches/92_mod_report.md). <!-- attribution-ok: OblivionRemastered/researches/92_mod_report.md, December 12 owner decision log, and KUMM commit 70a1c81a -->

[OWNER] 13 December 01:05. Use the no-teleport option. The played line 120 is 2.0 No Teles No Statues, file 7607, now archived. File 16946 is 3.0 No Teleports. The plugin places a statue of Mara at 2391,155098,27846 in Tamriel. Do not equate the variants. <!-- attribution-ok: OblivionRemastered/plans/96_mod_queue.md, December 13 selection and Animals decisions -->

Home by Applewatch. Check the former no-statues preference against No Teleports 3.0 and verify storage, NPCs and service names.

 Temporary trial on 13 December confirmed the exterior, staircase and Mara statue. Nikolai selected Pace_Lodge_03_4K_RU for the 115+ caption. Restored the original list. Interior, ownership, localization, and final inclusion tests remain open.

**13 December · [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md).** Included in private Full RU/EN only. 3.0 No Teleports. The shared Frostcrag cell mislabeled the entrance. Now uses local 0805 with a separate navigation record and MagicLoader cell mapping. Verified front door, well, both exits, the merchant and the real DLC tower door in game. The map marker retains the author's Isolated House meaning.

**27 December 2026 20:07 · the violet flames, issue 43, read from the plugin of trial d4.** Four flames, base 0006DB3E, hang beside the bowls of four dragon lamps, base 0006C274. All four have one offset from the pivot of their lamp: 48 units to the side, 2 along X, 68 down. Flame and lamp: 010019 and 010016, 01001A and 010018, 01001D and 01001F, 010020 and 01001C. The lamps are turned by 90 and by −90. So one offset in the frame of the lamp repairs all four. Nikolai wants both fires inside the lantern, nothing is taken away, PROJECT_HISTORY.md, 27 December. **Repaired at 20:17 in lodge.py, both fires burn in the bowl.** Coordinator 26 measured it in the running game, two lamps from two sides: the violet fire stands on the axis of the bowl, 28 cm above the point of the orange one, at three quarters of its size, because it burns below its own origin and is wider than the bowl. The size, XSCL, stands behind the base, the order of the author. 11 tests of test_lodge.py on f17. The finished pack is still to be seen in the game.
