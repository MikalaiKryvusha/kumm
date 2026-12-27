# Bug 308 — Nobody gives the key of Frostcrag Spire, the tower stays shut in every published Full

> ✅ **DONE, pack 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 seen in 0.4.6: the archmage had robe and hood and no key, 25 December 2026 14:42, run old144017, and at 15:05 the door answered «Этот замок невозможно взломать. Вам нужен ключ.», run olddoor150245. The repair, row `tower_key`, is merged into 0.5.0 and was seen in the trial pack t3 at 15:26, run key152232: a new archmage gets one key beside robe and hood, a hero below the end has none and the door is shut for him, the quest of the spire begins. Seven windows of the guild hold the world for 18 s after the last quest, the key comes when the last one is closed. After a new start he has one, and a key that is taken away does not come again, 15:31, run keykept. The archmage of 0.4.6 has it right after the load, one, and the door answers «Дверь открыта. Использован: Ключ от Шпиля Фросткрег.», he stands inside, 15:35, run keyold. So the acceptance below is met in Full RU. Open: the name in Full EN, the release
**Severity:** S2: a whole house of the game, its altars and its travel are closed for every player of Full who plays by the rules
**Version/build:** Full 0.4.1, 0.4.2, 0.4.4, 0.4.5 and 0.4.6, both languages, by the packs on the disk. Fixed Vanilla: to be confirmed that it does not hold the mod
**When/context:** 25 December 2026 14:13, found by the chat «Моды дорог Krinik Oblivion 0.4.7» while reading mod 1496
**Goal:** Achieve. The archmage gets one key of the spire, and a hero who became archmage in an earlier pack gets it too.
**Fix accepted when (observable):**
- Situation. A save with quest MG18 at stage 100, the hero has no key.
- Action. The save is loaded in the pack with `tower_key`.
- Result. The bag holds one key of the spire, the door opens. After a second load the bag still holds one.
- Check. The same save in 0.4.6 gives no key and the door says that a key is needed. Cases stand in `.work/team047/QUEUE.md`.
**Fixing:** done in the trial pack, goes out with 0.5.0
**GitHub:** no issue yet

## Symptom

- **Steps:** become archmage, go to Frostcrag Spire, use the door.
- **Expected:** the door opens, the mod promises the tower as the reward of the Mages Guild.
- **Actual, by the records:** the door 003EF3 and the chest 06F664 ask for the key 000D50 of DLCFrostcrag.esp, and nothing in the load order hands that key out.

## Forensics

`python -B -X utf8 .work/coord047/key308.py` over the installed Full RU 0.4.6, the last version of every record:

| Record | Last plugin | What it does with the key |
|---|---|---|
| door 003EF3, chest 06F664 | Frostcrag Spire home access only after mages guild questline.esp, mod 2471 | the lock asks for it |
| script 000D54 of the start | the same | names the form, the line that gave the key is gone from the text |
| quest 000D53 | Unofficial Oblivion Remastered Patch.esp | the line `player.additem FrostcragSpireKey 1` is a comment |
| anything else, containers and scripts included | none | |

In the game, Full RU 0.4.6, `komp_common047.py old`, 25 December 2026 14:42: before stage 100 of MG18KingofWorms the bag holds no key, after it robe and hood came, ten seconds later the key was still missing. The stand sees a thing that is given, case T0. What the door says was not readable, a window of the guild lay over it.

## Root cause

Mod 2471 was changed by us in December: it no longer gives the key at the start, the key was to come with the robe of the archmage from our own `KrinikMapQuest.esp`, [notes of the mod](../ideas/oblivion/nexus-2471.md). The run of 15 December proved exactly that, on the private 0.4.0, [report](../testcases/reports/2026-12-15_komp040_tower192.md). `KrinikMapQuest.esp` was made together with mod 259 and left the pack with it before 0.4.1. The lock stayed. The audit of epic 180 then trusted the run of 0.4.0, because the plugin of 2471 was the same byte for byte.

## Fix plan

1. The start script of the spire in the plugin of 2471 gives the key once when MG18 has reached stage 100 and the hero has none. No record of a quest is touched, so it does not depend on 1496 and 259.
2. The class: a repair of ours that lives in another plugin than the mod it serves. When a plugin leaves the pack, everything it gave to others has to be asked for. To be searched: all our own plugins that were in the private 0.4.0 and are in no published pack.

## The class, searched 2026-12-25 15:18 +03:00

**Answer: the key was the only gift of this kind that was lost.** No branch feature/mods-lost-047 was made, there is nothing to repair.

The catalogue of `releases/0.4.0-rc1` is the wrong one to compare with: `KrinikMapQuest.esp` had already left it, only 42 files differ there. The build that still gave the key lies in `OblivionRemastered/_work/menu125-70336665c9c7`, Full with 779 paths, 146 of them and 36 plugins are not in 0.4.6 (the list of RU names AllOriginalVoices too, today it comes with the choice of the voices). Read by

    python -B -X utf8 testcases/tools/komp_lost_repairs.py ../OblivionRemastered/_work/menu125-70336665c9c7/Krinik_Oblivion_Mod_Pack_0_4_0 .work/own046c/Krinik_Oblivion_Mod_Pack_0_4_6 ru

It looks for two ties between a plugin that left and a mod that stayed: both hold the same record and the version of today is another one, or a script, a quest or an answer that left named a thing the mod uses. It finds this very bug, that is its proof: «QUST 00C03C named 000D50 of dlcfrostcrag.esp», a thing of the mod of the spire.

| What left | What it gave to others | Does anything in 0.4.6 wait for it |
|---|---|---|
| `KrinikMapQuest.esp` | the key of the spire at stage 100 of MG18 | **yes, bug 308**, row `tower_key` |
| `KrinikRandomGateCooldown.esp` | the pause between gates of Oblivion, script 084B06 | no. It shares only the clock of the game, 000038 and 000039, with others |
| `KrinikWorldCompatibility.esp` | the two drivers of 1496 and the test person 009AC1 | no. It served 1496, which left too and comes back with its own row `travel` |
| `KrinikLootCompatibility.esp` | 331 records it held together with ChargeX2 (223), our staves (91) and AllOriginalVoices (17): loot of ORWO joined with them | no. ORWO left with it, the versions of ChargeX2, the staves and the voices are the last ones today |
| two patches of `LI_EmpireHeart` | 21 lamps of Lumiere and 25 of RealLightsImperialCity moved out of its way | no. The new heart of the city left, so the lamps have to stand where their authors put them |
| `Patch-UORP-MaxOblivionGates-Standalone.esp` | joined 4 records of the mod with the unofficial patch | no. The mod left with it |
| `KrinikOblivionNPCManager.esp`, `…Animals.esp`, `KrinikOblivionLevelingSystem.esp` | the creature generator, its own feature | no. Branch `feature/creature-generator` |
| 26 plugins of other authors | their own features, towns, water, gates, prices, blessings | no. Eleven of them are rows of 0.5.0: 1496, 259, 1834, 3433, 4171, 3967, 4428, 2967, 1701, 2792, 732 stand in QUEUE.md with their numbers |

The scripts for UE4SS that left were replaced one by one: BetterSneak, SpellSneak and BowHeadshotDamage by KrinikOblivionStealth and KrinikOblivionCombat, StatusEffectFix by KrinikStatus in Tweaks, HideUI and KillSlowMotion by our own, ArrowDuration600 by row `arrows`. Three have no successor that I found by name: GameSettingsLoader itself, which carried only settings, and with it MarksmanFatigue and LessAlchemyDoubleCrafting. They are features and no repairs. Whether they are wanted stands with their cards, not read.

GAP: the tool compares plugins. What an archive with textures or a table of texts gave to another mod is not in it, the names of the archives were read by eye. EN was not run apart, its list of lost plugins is the same but for AllOriginalVoices.

For a player of today: `player.additem xx000D50 1` in the console, xx is the place of DLCFrostcrag.esp in the load order.

## Links

[Mod 2471](../ideas/oblivion/nexus-2471.md) · [verdicts](../ideas/oblivion/VERDICTS.md) · [plan 182](../../OblivionRemastered/plans/182_komp047.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-27 13:37 +03:00)

- What was done: A new archmage gets the key of Frostcrag Spire beside robe and hood, a hero who is archmage already gets it once, row `tower_key`.
- Where: pack 0.5.0.
- How verified: The key was given in the game on the trial pack t3, run key152232, and the door of 0.4.6 without it is on film, run olddoor150245, both named above. The class was searched, no other gift was lost.
