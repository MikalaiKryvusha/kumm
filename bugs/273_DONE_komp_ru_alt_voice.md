# Bug 273 — our Bashed Patch gives 236 people of the Russian voices their English voice back

> ✅ **DONE, public since pack 0.4.3.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 heard in the game on the trial pack ca4293952ad1, 23 December 2026, 03:22: the prison guard and M'aiq speak Russian, both named by the recordings, «Хорошая стальная сабля» has its name, [report](../testcases/reports/2026-12-23_komp043_game.md). Waits for the release of 0.4.3
**Severity:** S2, with Russian voices people speak English in towns, forts and quests
**Version/build:** public Full 0.4.2 with SynthVoiceRu, `Bashed Patch, 0.esp` sha256 db12beb92263, `AllOriginalVoices.esp` 4a7072ad7ab9 · **When/context:** 2026-12-22 22:13 +03:00, seat `voices`, while measuring the Russian voices for [issue 5](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/5)
**Goal:** Achieve. Every person who has a Russian line speaks it, when the player chose the Russian voices.
**Fixing:** branch `feature/voices` of the private pack, commit f3660f9. The version, 0.4.3 or 0.5.0, is Nikolai's decision, the coordinator asks him after the game run.

## Symptom

A player reports in issue 5 that an NPC speaks English now and then in the Russian version.

## Cause

1. The remaster added second voices for the races. A person gets one through the faction `AltVoiceFaction`, form 000802 of `AltarESPMain.esp`. The sounds of these voices carry `altvoice` in the event name.
2. SynthVoiceRu, our voice pack, holds no Russian sound for any `altvoice` line and for any `beggar` line. It covers the first voices almost fully.
3. `AllOriginalVoices.esp` is in the pack for this reason. It takes the faction away from 928 people.
4. `Bashed Patch, 0.esp` loads later and holds a merged copy of the same people. It took the factions from the Unofficial Patch, with the faction inside. So 236 of the 928 speak English again.

Affected are the variants with Russian voices: Russian text with Russian voices, and English text with Russian voices. The variants with the original voices do not contain AllOriginalVoices, there the second voice is English by design. The Fixed Vanilla editions have no Bashed Patch.

Examples: ICPrisonJailorNight, ICPalaceGuardPostDay03, ImperialLegionForester4, MGMageApprentice, SEUshnarGroShadborgob, SECutter.

**The other 18 people with the faction at the end of the load order:**

- 16 enemies of the Deluxe quest DEM02, made by `AltarDeluxe.esp`. Their quest lines were recorded for the second voice only. Without the faction they would fall silent, so they keep it.
- Ilav Dralgoner. AllOriginalVoices keeps his faction itself, his Deluxe lines exist for the second voice only.
- M'aiq the Liar. The Unofficial Patch gives him the faction, AllOriginalVoices does not hold him. His lines have Russian sound for the first voice, so the step takes his faction as well.

## Evidence

| What | Number |
|---|---|
| spoken events of the game | 135 378 |
| with Russian sound in our pack | 91 749 |
| English | 43 629, of them 43 497 `altvoice` or `beggar` |
| texts without Russian sound in any voice | 172 different texts, 392 events, mostly the Deluxe quests, partly battle lines of Mankar Camoran |

The measuring scripts lie in `KUMM/.work/voice_lipsync/tools`, not in git, they only read the installation.

## Fix

`tools/pack050/bashed_voices.py`: every Full variant with AllOriginalVoices gets its own copy of the Bashed Patch without the faction entry of these 237 people. Nothing else in the file changes, the other variants keep the shared file. [TESTED: 2026-12-22 · without the game, testcases/reports/2026-12-22_komp_voices273_offline.md: the published patch is refused with 237 people, one file changes in exactly two variants, every other byte of every person stays, a second call changes nothing, two builds are equal, damaged files are refused]

The new file read back with a second, independent reader: 17 people with the faction, exactly those named above.

- [x] **Before, heard by the owner.** Run `before1` on the published 0.4.2, 22 December 22:54. [OWNER] 22:55 Minsk · «На английском поприветствовал». Which of the three people it was he did not say. They stood 4 to 9 m away, so no talk opened and the tool had no line on the screen to compare. The same run showed «Fine Steel Cutlass» in the Russian game. 64 saves equal afterwards.
- [x] After, with the repair, M'aiq: run `demo_people`, 22 December 23:27. He says «М'Айк знает много, говорит мало…», the recording equals the Russian sound file with 0.445, the next best is an English one with 0.056. Then the game crashed at the close of the talk, [bug 274](274_DONE_komp_voice_demo_crashes.md).
- [ ] The guard and the others, still open: the guard stayed silent in that run. Meant to be heard with `testcases/tools/komp-voices/voices.py`: the jailor, a forester, a mage apprentice, M'aiq. The tool records the sound of the game alone and compares it with the sound files of the line on the screen. Its check is proven on a made-up recording: 0.93 and 0.90 for the right file, 0.14 at most for any other.
- [ ] Who uses the `beggar` voices. Four beggars of the Shivering Isles have the faction `BeggarsShivering` (000803). For the beggars of Cyrodiil the choice is not found, the 8315 `beggar` events are English as well.

## The same class: what else the Bashed Patch takes back

`tools/pack050/bashed_audit.py` walks every record of the patch through the load order. 2118 records, 2082 of them with two or more earlier plugins. Read from the files, not looked at in the game.

**Right as it is.** Where AllOriginalVoices carries old inventories, statistics, packages and scripts, the patch returns the corrections of the Unofficial Patch. That is its purpose.

**Taken back by mistake, in all Full editions:**

| Record | What the remaster says | What the patch says |
|---|---|---|
| WayshrineAltarTiberSeptim01, 02, 03 | the key of «Дорожное святилище Талоса» | the plain text `Wayshrine of Talos`, English in every language |
| cell DLDunbarrowHaven | the key of «Сумеречная пещера» | `Dunbarrow Cove` |
| cell DLDunbarrowHaven03 | the key of «Черный Флаг» | `The Black Flag` |
| cell CheydinhalMagesGuild | the key of «Гильдия магов Чейдинхола» | `Cheydinhal Mages Guild` |
| WeapSteelCutlassSharp | the key of «Хорошая стальная сабля» | `Fine Steel Cutlass` |
| PonderItem, TestErik | keys | `Ring`, `Test DLC`, test objects |
| FGC10RewardHarlun, reward of a Fighters Guild quest | ring 20 from level 10, ring 30 from level 20 | the order of 2006, swapped: from level 20 the hero gets the ring that is meant for level 10 |
| FGD07InterrogationList, reward of a Fighters Guild quest | amulet 2 from level 5, amulet 3 from level 10 | swapped in the same way |
| LL0BoundArmorMajor100, MajorLvl100, Minor100, MinorLvl100 | a new spell of the remaster at level 25 | the greaves spell 0A97B9 of 2006 |

Three bounty chiefs lose their bounty item in the patch as well, `KrinikQuestCompatibility.esp` returns it since 0.4.0.

**The lists of bound armor are the same defect, no exception.** The remaster replaced the greaves by a helmet at level 25, the patch holds both. The rule stays one: the value of the plugin that corrected the record before the patch.

- [x] Second step `tools/pack050/bashed_remaster.py`, apart from the voices, decided by the coordinator on 22 December 22:33. It returns these 15 records in every Full variant and works before or after the voice step. Both steps share `plugin_file.py`. [TESTED: 2026-12-22 · without the game, testcases/reports/2026-12-22_komp_voices273_offline.md: names and lists equal AltarESPMain.esp of the game, the audit finds the records before and none after, the order of the steps does not matter] All nine keys have a Russian text in our translation, looked up at 22:21.
- [x] The second step is committed and pushed, 6d363a4, after the check of the auto mode had refused the command at 22:36. [OWNER] 22 December 2026 23:39 Minsk · «Разрешаю, да».
- [ ] Seen in the game: the steel cutlass 000055AB by its Russian name, `voices.py` reads it from the screen.

## Decisions made without the owner

- The step goes by the presence of AllOriginalVoices and not by the text language, because the edition with English text and Russian voices is affected as well.
- M'aiq is treated like the others, by name.

## Links

[Voice notes](../ideas/oblivion/russian-voice-coverage.md) · [game map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · [interview 043, voices of the NPC](../interviews/interview_043_komp_npc_voices.md)

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: 237 people lose the second English voice in the variants with Russian voices, and fifteen records of the Bashed Patch have the values of the remaster again.
- Where: public since pack 0.4.3.
- How verified: the guard of the prison and M'aiq named by their recordings, the steel cutlass by its Russian name, cases T3 and T9 of [the run](../testcases/reports/2026-12-23_komp043_game.md), eleven people with the new voices in the same report. Public issue 5 is closed, [release](../testcases/reports/2026-12-23_komp043_release.md).
