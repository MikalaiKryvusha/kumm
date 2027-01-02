# Wet and Cold Breath

1 January 2027 · Full RU 0.6.0 d39 ships KrinikOblivionBreath 1.0.0 build 4. The installed script matched the catalog SHA-256 53bffaed2971b73c81fecd26be627591b9ea411899f04b87c0c1e0f21e311a35 and the project source after its generated build label. The original Nexus mod is neither installed nor required. Our UE4SS script uses the game's NS_Static_GasCloud_01 and NS_Static_DrippingWater_01. [Visual checks and first-minute cost still to verify in foreground](../../bugs/336_DONE_komp_breath_black_squares.md). The design notes below predate implementation.

🎯 [OWNER] 25 December 2026 13:28 Minsk, [interview 063](../../interviews/interview_063_komp_mods42.md) · «хочу» · «пишем сами.». [AI] Proposed for 0.4.9. Our own. [/AI] [Issue 27](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/27), closed when a pack holds it.

> **Created:** 2026-12-23 · **Parent:** [KOMP mod intake](README.md)
> **Status:** read on 23 December 2026 by the seat main050, never started. [AI] Advice: the idea as a module of our own on the events of the weather. [/AI] **Decided:** 21:24 «5868, пар и капли Пишем сами».

[OWNER] 23 December 2026 Minsk · 21:15 «хочется взять»

**Source:** [Nexus 5868](https://www.nexusmods.com/oblivionremastered/mods/5868), acai0121, version 1.4, files 24725 (UE4SS 1164) and 24726 (stable), 21 KB, 22 December 2026. All 15 comments and the one bug read.

**What a player gets.** Breath in the cold for the hero, people and horses near him. Drops and small splashes after rain and swimming.

- **Conflicts.** One UE4SS folder, no asset, no plugin. It uses three effects of the game: `NS_CharacterEffect_DisintegrateArmor`, `NS_Static_GasCloud_01`, `NS_CharStep_Water_01`. The place of the snow regions is a table of its own.
- **Adaptation.** Two builds, one for UE4SS 1164. A comment tells of an endless loading screen with UE4SS 4.0 and the wrong build. The pack carries 4.0.0 (30afe5ff), so it needs a run first.
- **Localisation.** No text in the game. The comments in the code are Chinese.
- **Quality.** 1831 lines of Lua hang on `BP_OblivionPlayerCharacter_C:ReceiveTick`, that is every frame. `FindAllOf("VPairedCharacter")` and `FindAllOf("VPairedCreature")` every 180 frames. That is against house rule 7, the price was not measured. The effects appear and vanish at once by a comment.

**Way for our own.** `VWeatherAudioPlayer:SetRainIntensity` tells the rain, the weather actor the snow. Effects hang on the character and live by themselves, so nothing has to run in a frame.

**Read further on 23 December, the seat main050b, not seen in the game.**

- The game tells the snow too: `VWeatherAudioPlayer:SetSnowIntensity`, beside `SetRainIntensity` and `SetWindIntensity`. These three are the triggers, no table of regions and no look at the weather in a frame.
- The foreign mod dresses up effects that are made for something else, a gas cloud and a dissolving armour. The game has better ones: `NS_Static_DrippingWater_01`, `NS_Static_BreathBottle_01`, `NS_se09breathactivate_vfx_Idle`. `testcases/tools/komp-amulet/effects.py` shows each on the hero in Bruma, the choice is for the eye.
- Open: how often the three functions are called while the weather changes, whether an effect lets its rate be set, how a breath comes and goes without a timer in every person.
