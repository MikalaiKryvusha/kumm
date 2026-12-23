# ReAjusted-Unenchanted Staves

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md)
> **Status:** read on 23 December 2026 by the seat main050, never started. [AI] Advice: the goods from here, the enchanting of staves in our own altar module. [/AI] **Decided:** 21:24 «5842, посохи - берем, зачарование мы делаем свое, да».

[OWNER] 23 December 2026 Minsk · 21:16 «Хочется взять, чтобы дать игрокам возможность свои посохи зачаровывать» · «нужна будет локализация, проверка на совместимость»

**Loot too, decided on 23 December 2026 22:08 Minsk.** [OWNER] «незачарованные посохи должны стать частью случайного лута, который может быть найден в контейнерах, и в некоторых врагах-магах, шачанах». Rindir is not the only source: the leveled lists of the game get the blank staves, chests and some hostile mages and shamans. **22:32** · «не только в сундуках магов. посохи можно найти в пещерах, в планах обливиона - как редкий ценный лут, как кольца или амулеты». **22:34** · «не обязательно посохи привязывать в зависимсоть к амулетам» · «они самостоятельный ценный лут». So every container with loot in dungeons, camps and the planes of Oblivion can hold a blank staff: 10 of 100 in the chests of leaders and mages, 3 of 100 in all others. [AI] The two numbers are mine, about one staff in two or three dungeons. [/AI]

**Source:** [Nexus 5842](https://www.nexusmods.com/oblivionremastered/mods/5842), RobertX13forNexus, version 1.1, files 24633 (generic), 24634 (rare), 24635 (replicas), 15 December 2026. No comments.

**What a player gets.** Rindir in the Imperial City sells blank staves. The replica version has 13: three wooden ones, goblin, crystal, bones, nature, ice, scamp, and copies of Sanguine's Rose, the Skull of Corruption, Wabbajack and the staff of Sheogorath.

🔴 **It does not enchant.** Without a mod for that the staves are decoration, the page says so.

- **Conflicts.** 13 new records and one changed, the chest of Rindir `000CA137`. No plugin of Full 0.4.4 changes it, read with `.work/team050/esp.py`. The looks come through `SyncMap`, which Full uses for ten plugins already.
- **Localisation.** 13 names in plain English, they need Russian ones.
- **Quality.** A small clean plugin. All DLC are masters, Full has them.

**The mod behind it,** [Custom Staff Enchanting 1245](https://www.nexusmods.com/oblivionremastered/mods/1245), lobsteractivity, 6 June 2025, is not fit for the pack. Its author: the effects of a staff disappear on reload. Comments: without the mod the saves crash on load (28 May 2025), it knows a staff by its English name, sigil stones come out as «on strike».

**Way for our own.** KrinikOblivionMagicAltars and the soul gems already work on this page of the game. Needed: a staff is accepted, the range Self, Touch or Target instead of Strike, the enchantment is saved with its right type and survives a restart and the removal of the module. Cases also for a sigil stone.

**All three ranges,** [OWNER] 23 December 2026 23:29 Minsk · «должны работать все три типа посохов»: at the target, by touch, on the hero himself. [Cases](../../testcases/TC_komp_staves.md).

**The shares in 0.4.5:** 10 of 100 in the chests of leaders and mages, 3 of 100 in every other container with loot in dungeons, camps and Oblivion, 10 of 100 on a dead hostile mage or shaman. Seen in the game for the chests, [run t2](../../testcases/reports/2026-12-23_komp045_t2.md). Nikolai was asked in the chat of main045 whether this is too often or too seldom, 23 December 2026 23:47 Minsk, no answer yet.
