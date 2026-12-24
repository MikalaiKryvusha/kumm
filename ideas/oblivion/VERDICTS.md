# The verdicts of the audit, one row for each mod of Full

> **Created:** 2026-12-24 08:50 +03:00 Minsk · seat lua046e
> **Parent:** [epic 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · the rows follow `docs/guide/mods.json` of pack 0.4.6
> **Status:** living table, the first form was made from what the plan, the cards and the reports say. «open» names what is left
> **Outbound:** check `python -B -X utf8 testcases/tools/komp_verdicts.py <mods.json>` · whose is which file: `tools/pack050/owners.json` of the pack repository

A verdict of the plan stands in a card only for the mods that run code. One table is easier to ask than 156 cards, so the check reads this one, the reasons stay in the cards.

- **keep** wants three things: its code, its records or its files were read, its effect was seen in the game, nothing in it is to be repaired.
- **repair** says what, and whether it is done. **write anew** and **take out** the same, the last word about a mod that leaves is Nikolai's.
- Rows of our own modules name the last report of their cases. Whether every case of such a report has passed stands there and not in this table.
- **open** is an honest «not yet», mostly an archive whose picture nobody has looked at since it came in.

| id | Mod | Verdict | Judged by | Seen | Why, or what is left |
|---|---|---|---|---|---|
| krinikoblivionmanager | KrinikOblivionManager | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_lua281.md) | done, no second thread, [bug 281](../../bugs/281_komp_lua_second_thread.md) |
| 13 | Better HUD Default Size (16:9) | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_clock.md) | health, magicka and fatigue stand in the lower left corner, seen at 4K |
| 141 | No Annoying Messages | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. No report has seen its effect |
| 177 | No Vignettes | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | a hero who sneaks and one with half of his health, the edges stay bright |
| 222 | Better Infoboxes | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_interface.md) | no background, outlined text |
| 1814 | Centered Camera | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | near and far view, the hero in the middle |
| 2998 | Player Camera – Stop Looking at My Back · Krinik Modified | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | the search for the north marker in a room, the stopwatch decides |
| krinikoblivionhideui | KrinikOblivionHideUI | keep | our own cases | [report](../../testcases/reports/2026-12-22_komp_hideui263.md) | — |
| krinikobliviontweaks | KrinikOblivionTweaks | keep | our own cases | [report](../../testcases/reports/2026-12-24_komp045_leaves_cost.md) | — |
| 5803 | Quickbar MSPR | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_walks.md) | 25 us a frame, [card](nexus-5803.md) |
| 5804 | Resource HUD MSPR | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_clock.md) | done, its clock is off by default, bug 286 |
| 1206 | Press to Confirm – E variant | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 1064 | Equipped Item Colors | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_interface.md) | weapon in the hand, arrows and armour are purple, their twins are not |
| oblivion-ui | OblivionUI | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 4370 | Display Date Time Location | take out | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-10_komp_release_discovery.md) | it does nothing, its files lose against the game, [bug 181](../../bugs/181_komp_clock_widget.md). The word is Nikolai's |
| 473 | NL-Tag Remover | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-23_komp044_names.md) | changes the text once at the start |
| krinikoblivioncharactersaver | KrinikOblivionCharacterSaver | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_lua281.md) | done, bug 281, a cancelled export leaves no picture since build 3 |
| krinikoblivionrussiannames | KrinikOblivionRussianNames | keep | our own cases | [report](../../testcases/reports/komp040_kiss78.md) | — |
| krinikobliviondialoguenames | KrinikOblivionDialogueNames | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. No report has seen its effect |
| 4994 | Active Effects HUD Icons Fix | keep | the card, read before it came in | [report](../../testcases/reports/2026-12-24_komp045_r1.md) | the icon goes with its effect |
| 5767 | Configurable Unvoiced Dialogue | open | the card, read before it came in | — | its places are changed, no line without a voice was heard |
| krinikoblivionhud | KrinikOblivionHUD | keep | our own cases | [report](../../testcases/reports/2026-12-24_komp046_walks.md) | — |
| 1201 | Xorberax's Slow Motion Shortcut Wheel | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | no row in the lists up to 0.4.5, [bug 291](../../bugs/291_komp_mods_without_a_row.md). A load while the wheel is open may keep a tenth of the regeneration |
| 2440 | Delete Spells | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-23_komp043_game.md) | the question comes, [bug 251](../../bugs/251_komp_delete_spells_ru.md) wants a button of its own |
| 479 | Additional Map Markers | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | 35 wells of 35 and 24 stones of 24 are on the map |
| 3404 | Additional Map Markers Overhaul | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | each with a name of its own |
| 3915 | Additional Map Markers Overhaul RU | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | 59 names in Russian, no key and no English word |
| 1843 | Russian Map Textures 1C | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_gold_map_game.md) | done, [bug 285](../../bugs/285_komp_ru_gold_map.md) |
| 2159 | Better Map Menu | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 1119 | Auto Local Map · Krinik Modified | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp045_r2_r3.md) | done in 0.4.5, no second thread, bug 281, the maps in a town and in a dungeon |
| 1212 | M To Close Map · Krinik Modified | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-15_komp040_cellars193.md) | waits for the stopwatch |
| 153 | Horse Whistle | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-23_komp043_game.md) | the whistle is cast and answers |
| 698 | Shadowmere DB Saddle Fix | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 3155 | Horse Whistle RU | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-23_komp043_game.md) | done in 0.4.3, bug 275, its texts had not been in the pack |
| 219 | Quest NPCs Run OBR | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 258 | Adjusted Timescale | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | the day runs 9.9 times as fast as ours |
| 1659 | Faster Sleep and Wait | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | nothing to repair in it, the faster clock was not watched |
| 5886 | Show All Active Quest Markers on Map · Krinik Modified | keep | the card, read before it came in | [report](../../testcases/reports/2026-12-24_komp045_c5_c6.md) | several quests, names, keys, cost |
| krinikobliviongraphics | KrinikOblivionGraphics | keep | our own cases | [report](../../testcases/reports/2026-12-23_komp_water_switch.md) | — |
| krinikoblivionmagiclight | KrinikOblivionMagicLight | keep | our own cases | [report](../../testcases/reports/2026-12-20_komp041_release_progress.md) | — |
| 791 | Climates Revised | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. No report has seen its effect |
| 2821 | Brighter Torches | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. No report has seen its effect |
| 3795 | Dynamic Fog Control · Krinik Modified | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | waits for the stopwatch |
| 2852 | Rabbit's Real Lights Imperial City | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 4197 | Rabbit's Real Lights Cheydinhal | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. No report has seen its effect |
| 4460 | Rabbit's Real Lights Bruma | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| rabbit-s-real-lights-skingrad | Rabbit's Real Lights Skingrad | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| rabbit-s-real-lights-wawnet-inn | Rabbit's Real Lights Wawnet Inn | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| rabbit-s-real-lights-west-weald-inn | Rabbit's Real Lights West Weald Inn | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 3100 | Lumière – Lights of Cyrodiil | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. No report has seen its effect |
| 3689 | Traveling NPCs Carry Torches | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. No report has seen its effect |
| white-ayleid-ruins-8k-variant | White Ayleid Ruins – 8k variant | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | Vilverin stands in white stone |
| enhanced-tree-bark | Enhanced Tree Bark | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| greener-grass | Greener grass | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_r9.md) | two of its pictures are drawn, the third was not loaded, bug 282 |
| 855 | Ruins of Sutch | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | the ruins stand in the field |
| 5532 | Display Case Glare Fix | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp045_r1.md) | the stone behind the glass is seen |
| 5577 | Clutter Glare Fix | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp045_r1.md) | the alembic is glass and not white |
| 5262 | Leyawiin Grass Ground Fix | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp045_r1.md) | no grass in the street |
| 5732 | Cabin Window Fix | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp045_r1.md) | warm by day, blue at midnight |
| 5229 | Nirnroot Glow Fix | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp045_r2_r3.md) | the leaves glow at midnight |
| 5213 | Brazier Meets Wood | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp045_r1.md) | logs burn in the basket, the frame cost is open |
| 3371 | Arena - Infinitum | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 3264 | Fighter's Guild - Infinitum | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 3170 | Dark Brotherhood - Infinitum | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 3529 | Thieves Guild - Infinitum | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 3734 | Mages Guild - Infinitum | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 3858 | Radiant Mages Guild Dungeon Quests | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 5470 | Knights of the Nine - Infinitum | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 5478 | Radiant Knights of the Nine Dungeon Quests | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 5724 | County Bounties - Bounty Quests for Oblivion Remastered | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 5519 | Simple Bounty System | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 2225 | Little Locations | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. No report has seen its effect |
| 4277 | Little Locations - Russian | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-23_komp043_game.md) | done in 0.4.3, [bug 275](../../bugs/275_komp_lost_texts.md), the bag speaks Russian to its end |
| 4400 | House Basements · Krinik Modified | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 2471 | Frostcrag Spire as Mages Guild Questline Reward · Krinik Modified | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| krinikoblivionslowmotion | KrinikOblivionSlowMotion | keep | our own cases | [report](../../testcases/reports/2026-12-20_komp_slow_motion.md) | — |
| krinikoblivionautoconfirmpoison | KrinikOblivionAutoConfirmPoison | keep | our own cases | [report](../../testcases/reports/2026-12-21_komp_poison255.md) | — |
| krinikoblivioncombat | KrinikOblivionCombat | keep | our own cases | [report](../../testcases/reports/2026-12-23_komp_trial2_bridge.md) | — |
| krinikoblivionstealth | KrinikOblivionStealth | keep | our own cases | [report](../../testcases/reports/2026-12-23_komp_stealth_c9.md) | — |
| krinikobliviondifficultysettings | KrinikOblivionDifficultySettings | keep | our own cases | [report](../../testcases/reports/2026-12-23_komp_difficulty_d1.md) | — |
| 164 | Better Reticle | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_interface.md) | a light diamond of ten pixels at 4K |
| 18 | No Hit Marker | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. No report has seen its effect |
| 5805 | Enemy Threat MSPR | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_walks.md) | done, [bug 287](../../bugs/287_komp_mspr_walks.md) |
| 5801 | Bow Undraw MSPR | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_bow.md) | three files of the animation come in with 0.4.6, the bow goes down and no arrow is lost. The last arrow is still to be tried, [card](nexus-5801.md) |
| 1228 | Xorberax’s Attack-Cancelling | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | the same, and a block out of a blow was not seen |
| glorious-holes-of-oblivion-gho- | Glorious Holes of Oblivion (GHO) | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 321 | Enemy's Weapon Stays on Corpse | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | the chance to drop the weapon is 0 |
| 1536 | Actor Limit and Corpse Fix | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | eight numbers of eight in the running game |
| 836 | Robe Unlocker | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. No report has seen its effect |
| 5862 | Robe Clipping Fixes | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 256 | Double Weapon and Staff Charges | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| passive-weapon-enchantment-recharging | Passive Weapon Enchantment Recharging | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | nothing to repair in it, its effect was never watched |
| 567 | Auto Upgrade Leveled Items | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| leveled-creature-and-item-diversity | Leveled Creature and Item Diversity | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | both numbers stand in the running game |
| 2457 | Unlimited Rings Redux · Krinik Modified | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | our four rings live in its folder, [epic 82](../../plans/82_EPIC_native_four_rings.md) |
| 4433 | Stop combat guard fix | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | not run, a guard who stops the fight |
| 5759 | Shield Spell Durability Bug Fix · Krinik Modified | keep | the card, read before it came in | [report](../../testcases/reports/2026-12-24_komp045_c5_c6.md) | the armour wears under a shield, measured |
| 2195 | Dungeon Detection Fix · Krinik Modified | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | the distance of an alarm is 1000 in place of 4000 |
| 2445 | Simple Uncapped Skills | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_teachers.md) | done, 110 became 111. Six of its masters had lost their limit, [bug 288](../../bugs/288_komp_teachers_above_100.md) |
| 2323 | Simple Uncapped Attributes | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 1846 | Skill and Magicka Cost Scaling Uncapper | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | read, the damage above 100 was not measured with it alone |
| 2068 | Attributes Damage Scaling Uncapper | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | the same |
| 3965 | Magic Skill Leveling Fixed · Krinik Modified | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-15_komp040_magic187.md) | waits for the stopwatch, `komp_lua_cost.py` |
| 1414 | Skill Leveling XP Curvature Increased | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | both numbers stand in the running game |
| 2776 | Block Experience Multiplied – 2x variant | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 2770 | Sneak Experience Multiplied – 2x variant | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 4045 | Heavy and Light Armor Skill exp multiplier – 2x variant | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| improved-alchemy-4x-variant | Improved Alchemy – 4X variant | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | four numbers of four in the running game |
| 496 | Alchemy Overhaul | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| better-enchanting-and-soul-gems | Better Enchanting and Soul Gems | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | nine numbers of nine in the running game |
| shade-s-repair-and-armorer-tweaks-5x-variant | Shade's Repair and Armorer Tweaks – 5x variant | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | three numbers of three in the running game |
| 2485 | Respawning Ore and Amber and Clam Deposits | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 2488 | Respawning Nirnroot | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 1895 | Respawning Varla and Welkynd Stones | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| valuable-clutter | Valuable Clutter | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 3200 | Unlimited Shop Investments · Krinik Modified | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| krinikoblivionsmartsoulgems | KrinikOblivionSmartSoulGems | keep | our own cases | [report](../../testcases/reports/2026-12-24_komp045_t3.md) | — |
| krinikoblivionmagicaltars | KrinikOblivionMagicAltars | keep | our own cases | [report](../../testcases/reports/2026-12-24_komp045_t3.md) | — |
| 5842 | ReAjusted-Unenchanted Staves · Krinik Modified | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp045_look1.md) | done, the staves are ours, one plugin |
| krinikoblivionchameleon | KrinikOblivionChameleon | keep | our own cases | [report](../../testcases/reports/2026-12-22_komp_effect263.md) | — |
| 445 | Young Textures Revamped | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 1284 | Realistic High Quality Skin | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. No report has seen its effect |
| 1433 | High Quality Underwear and Color Options | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | the cloth is whole, front and back |
| 5850 | Prison Chains Redux | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | the chains in the cell are whole and rusty |
| 108 | H.U.E. – Handmade Unique Eyes | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 673 | Younger Dunmer Lady Head Mesh | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 2570 | Reduced Procedural Slope Leaning | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 1614 | Ultra Quality 8K Body Textures – Imperials | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | the skin is whole, no seam |
| 3904 | HD Reworked Khajiits | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 3233 | HD Reworked Iron Armor | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 4567 | HD Reworked Leather Armor | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 3395 | HD Reworked Ebony Armor | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 609 | Classic Blackwood Company Armor | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 3987 | Fix Persistent Character Glow | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its files win, phase 3. What they show is still to be seen |
| 5851 | No More Shield Effect Outline | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| segnetofaza_ru | Segnetofaza Russian text and textures | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_gold_map_game.md) | its texts stand on every still of the runs |
| garikgrea_voices | GarikGrea – 1C voices with LipSync 0.6 | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-23_komp043_prison.md) | the opening scene heard whole |
| 1237 | All Original Voices Deluxe | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. No report has seen its effect |
| 3312 | UORP-RU Deluxe | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| krinikoblivionrussianlocalisation | KrinikOblivionRussianLocalisation | keep | our own cases | [report](../../testcases/reports/2026-12-12_komp040_evening.md) | — |
| 477 | Unofficial Oblivion Remastered Patch | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | its records are the last word or merged, phase 3. The effect in the game is still to be seen |
| 5709 | OblivionPerfFix | open | — | [report](../../testcases/reports/2026-12-24_komp045_r1.md) | still to be read and seen |
| 282 | OBSE64 | keep | its log, its code is not ours to judge | [report](../../testcases/reports/2026-12-24_komp180_interface.md) | 18 plugins of 18 are loaded, 17 mods of the pack stand on it |
| 4475 | Address Library for OBSE Plugins | keep | who reads it, asked of every library | [report](../../testcases/reports/2026-12-24_komp180_interface.md) | the loader MSPR and four mods need it, two of its three files are for other versions of the game |
| 32 | UE4SS | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/komp040_kiss78.md) | BPML_GenericFunctions: nobody was found calling it, the stopwatch decides |
| 5799 | Mainspring Loader MSPR | repair | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp046_walks.md) | done, the page of the mods, bug 287. The loader hid.dll itself waits for `komp_mspr_frames.py` |
| 1966 | MagicLoader | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp180_tour.md) | the names of the map come through its files |
| 1272 | UE4SS TesSyncMapInjector | take out | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | the loader does its work a second earlier, the word is Nikolai's, [card](nexus-1272.md) |
| 5720 | IC Arboretum Echo Fix | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | the ear of Nikolai |
| 5728 | Nenalata Ruin Muffle Fix | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | the ear of Nikolai |
| 5689 | Anvil Lighthouse Fire SFX Fix | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | the ear of Nikolai |
| 5891 | Gas Trap Bug Fix | keep | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | [report](../../testcases/reports/2026-12-24_komp045_c5_c6.md) | gas hurts near the trap only |
| 4978 | Container and Inventory Menu Fix | keep | the card, read before it came in | [report](../../testcases/reports/2026-12-24_komp045_c5_c6.md) | three rows of one gem |
| 4957 | Unique Container Sound | open | [plan 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) | — | the ear of Nikolai |
| 5884 | Remastered Stability Fixes | open | the card, read before it came in | — | its places are changed, a crash that does not come is no proof |
| 5874 | Welkynd and Varla Stone Use Sound | open | the card, read before it came in | — | the ear of Nikolai |
