# Bug 292 — Trousers show through the belt of a robe since Robe Unlocker

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired and seen in the game, before and after, Lady Rogbut and Arriana Valga, 24 December 2026 16:47, [report](../testcases/reports/2026-12-24_komp046_trials.md). Step `long_shirts.py`, `feature/lua-one-thread`, closed with the release of 0.4.6
**Severity:** S3 for the look, but it stands in front of the player at named people: Umbacano, Lucien Lachance, Corvus Umbranox
**Version/build:** Full in both languages, every one with RobesUnlocker.esp, [Nexus 836](https://www.nexusmods.com/oblivionremastered/mods/836), 1.0, seen on 0.4.5 c7 · **When/context:** 2026-12-24 12:32 +03:00 Minsk, the tour of [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), run tour_1227, seat lua046c
**Goal:** Achieve. The hero may wear greaves, gloves and boots under a robe, and nobody in the world looks worse for it.
**Fixing:** the look at four of the people comes with the next turn of this seat in the game today, the repair after it, before the candidate of 0.4.6 or with the first pack behind it, the coordinator decides.

## Symptom

![The robe with the belt torn by another cloth](../testcases/reports/2026-12-24_komp292_robe.webp)

- **Expected:** the belt and the skirt of the robe are whole.
- **Actual:** patches of pink cloth stand out over the belt and below it.

## Repro

The remote places Velwyn Benirus 0003628D, gives him the robe of a conjurer 000748AB and leather gauntlets 00023199, both put on. His own trousers MiddlePants04 stay on.
`python -B -X utf8 testcases/tools/komp_tour.py guest <lock name> wear`, stills `robe_gloves_25`.

## Root cause

- In the game a robe covers the places body and legs, 18 robes hands and feet too. Trousers come off when it is put on.
- RobesUnlocker takes these places away from 71 robes, that is its promise, «К мантии можно надеть поножи, перчатки и сапоги». So whoever has a robe AND trousers wears both. The cloth of the trousers is wider at the waist than the robe.

## Who is touched

Read from the last word of the load order, 2744 people, `.work/verdicts/robes.py`: 478 own such a robe, **25 of them have something for the legs too.** Most wear one of the long shirts UpperShirt02, 03 or 05, which count as robes, over UpperPants:

SE32Reveler06 052F74 · SE32CountCirion 0120D6 · JalbertREF 0C80FD · AndreLabouche2 0C56E4 · Termanwe 01C16D · Areldil 01FDD5 · GemellusAxius 01FDD4 · NivanDalvilu 01ECC8 · LadyDrad 01EC33 · LordDrad 01EC31 · JakbenImbel 0148D5 · GrayFoxCorvus 00C22D · LadyRogbut 00BE80 · LordRugdumph 00BE7F · AjumKajin 0356CD · FathisUles 02BA47 · Umbacano 02AB4E · ViggetheCautious 0293F3 · LucienLachance 0224ED · SeedNeeus 0234B8 · GureryneSelvilo 0234AD · OtiusLoran 0234AB · ArrianaValga 0234AA · CastaScribonia 0222AC · DLCBattlehornLordKelvyn 013417.

And the hero himself, when he wears greaves under a robe. He has chosen it, still he should know.

## Fix plan

1. [ ] Look at Umbacano, Lady Rogbut, Lucien Lachance and Arriana Valga, placed and held, from four sides. Does it show with their clothes, and how much.
2. [ ] Look at the hero in a robe with iron, leather and ebony greaves. What the page of the author says about it.
3. [ ] If it shows: `tools/pack050/long_shirts.py`, written on 2026-12-24 13:11 and not connected. **23 of the 25 wear no robe at all:** the author counts four long shirts of rich people as robes, UpperShirt02, 03, 05 and the enchanted EnchClothingShirtGlibTongues with the model of 02. The step gives these four the place of the legs back, one byte each, as in the game. The robes keep what the mod promises, and no person is touched. Robe Unlocker has the last word over the four. Tried on the installed plugin: four bytes differ, no other piece of clothing changes.
   - Two are left, Jalbert with a necromancer's robe and Lucien Lachance with the robe of the Black Hand. They wear real robes, to be judged by their stills.
4. [ ] For the hero the guide says what to expect, or the robe hides the legs. How the remaster hides a body under clothes is to be read first.

**Neighbours for the case:** the loot of these people, their quests give no order about trousers, to be checked by the scripts · Robe Clipping Fixes 5862, which looks after gloves and amulets · the five cloaks of the mod.

## Decisions made without the owner

None.

## Links

[Report of the tour](../testcases/reports/2026-12-24_komp180_tour.md) · [card 5862](../ideas/oblivion/nexus-5862.md) · there is no card for 836 yet

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: Four long shirts cover the legs again.
- Where: pack 0.4.6.
- How verified: Lady Rogbut and Arriana Valga, before and after, [report](../testcases/reports/2026-12-24_komp046_trials.md).
