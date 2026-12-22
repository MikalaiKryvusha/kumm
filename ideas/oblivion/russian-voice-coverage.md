# Russian voices for every line of the remaster

> **Created:** 2026-12-22 17:43 +03:00 +03:00
> **Parent:** public [issue 5](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/5), 22 December 2026, player report on the Russian version
> **Status:** wanted by the owner, he answered in the issue on 22 December 14:42 Minsk that he will look for fuller voice packs. Not in 0.4.2.
> **Outbound:** [Full 0.5.0](../../../OblivionRemastered/plans/139_EPIC_komp050.md) · [voice decisions](../../interviews/interview_043_komp_npc_voices.md) · [inclusion records](../../games/OblivionRemastered/PACK_CANDIDATES.md)

**Priority.** [OWNER] 22 December 2026 20:59 Minsk · «Так же важно с русской озвучкой разобраться. После релиза 0.4.2 - будет первым приоритетом попробовать ту озвучку с Плейграундн». So the candidate of GarikGrea below is the first work after the release of 0.4.2, before the other works of 0.5.0.

## Goal

Achieve: a player of the Russian version hears Russian speech from every NPC, the lines added by the remaster and the Deluxe edition included.

## What is known

- The pack uses SynthVoiceRu, a port of the 1C voices of 2006. The player reports English speech from some NPC now and then. Likely these are lines that did not exist in 2006, not measured yet.
- The player points to Shimon Mood, who according to him voices the new lines of the remaster and Deluxe.
- We had Shimon Mood 1.0 installed on 8 December 2026 and removed it: the owner heard lines cut off and poor lip sync. That was one version, a newer one may differ.
- The two archives replace the same files, so they cannot simply lie on top of each other (plan 63).

## Candidate · 1C voices with LipSync 0.6 by GarikGrea

[OWNER] 22 December 2026 18:29 Minsk · «Еще мне говорили, что есть полная русская локализация лучше, чем у нас. Мол она с липсинком и больше фраз переведено, так как через ИИ доозвучили. Нашел что-то вот» [link](https://www.playground.ru/elder_scrolls_4_oblivion_remastered/file/the_elder_scrolls_4_oblivion_remastered_rusifikator_zvuka_na_baze_1s_lipsync_0_6-1879204) · «Нужно изучить, заснять с ним диалог в тюрьме с императором, я отсмотрю».

What the author's page says, read on 22 December 18:30, nothing checked in the game yet:

- 1C voices of the Golden Edition moved to all lines, new lines of the remaster voiced by a neural network. Counts of version 0.3: 63 415 slots in their own 1C voice, 56 499 in the 1C voice of a neighbouring race as in the game of 2006, 25 from another topic, 302 neural (178 lines).
- Lip movement generated for every line that has a face animation. Only the mouth is new, the upper face is stretched from the English version. About 3200 animations were checked by hand. Since 0.5 the model is trained from scratch.
- Tested by the author on Steam 1.512.105.0. "Lines are not cut off in the base game and in the remaster content." Three lines of one Argonian, three of a fire soldier and one of Fatis Ules stay without animation or sound.
- 4.2 GB in total. Installed only by the author's own `obvr-ru-mod-installer.exe`, it restores the lip data on the spot and can remove the mod. It replaces or mixes with other voice mods.
- The page states no terms of use. [OWNER] 22 December 2026 18:35 Minsk · «нет, писать автору не нужно. распространяется на ПГ все свободно». The author is named and linked in our credits, no letter to him.

Read from the files on 22 December 18:39, the installer was not started:

- `obvr-mod.json` lists five archives with sizes and SHA-256. The voices replace eleven `.bsa` files in `ObvData/Data`: both Oblivion voice archives, Shivering Isles, Knights, AltarDeluxe, AltarESPMain and five small DLC. SynthVoiceRu replaces only three of them. The lip sync goes to `Paks/~mods/OBVR_RU_*`.
- The archives of 0.6 carry `.ofp` files (3.7 GB unpacked in the main part) instead of ready paks, the installer rebuilds them on the spot. It is a Python 3.12 program packed with PyInstaller, its own code is encrypted, see above.
- Downloads: `.work/voice_lipsync/get.py <id> <name> <sha256 or -> files`, the list is in `want.txt`, about 600 KB/s with a wait of 60 s per file, 4.2 GB. The three voice archives named 0.4 on the page are 0.6 in the manifest, the hash of the first one is the same.

**Size on the player's disk, read from `obvr-mod.json` on 22 December 21:26.** The download is small because the lip data come as differences to the game's own files, the installer writes them out in full.

| Archive | What | Download, GB | On disk, GB |
|---|---|---|---|
| OBVR_RU_Voices_Legacy | BSA голосов: mp3-заглушки и .lip (заменяют ванильные) | 0.26 | 0.73 |
| OBVR_RU_Voices_Main | звук: квесты, гильдии, DLC + звук роликов | 1.42 | 2.35 |
| OBVR_RU_Voices_Gen | звук: общие банки рас | 1.78 | 3.41 |
| OBVR_RU_LipSync_Gen | лица: общие банки рас | 0.62 | 14.84 |
| OBVR_RU_LipSync_Main | лица: квесты, гильдии, DLC | 0.46 | 12.93 |
| together | | 4.54 | 34.27 |

The eleven `.bsa` files replace files of the game, the rest is added. Our own voices take three `.bsa` files of 2.96 GB together. If Nikolai likes this pack, the disk space is the question for the players: ask him with this table. Look first whether the lip paks can hold the changed animations only.

State of the download, 21:26: Voices_Legacy complete, Voices_Main 1.19 of 1.42 GB, the site cuts the connection now and then. `.work/voice_lipsync/download.log` ends with ALL_ENDED or FAILED. **The installer cannot be read.** Unpacked as data on 22 December 21:35 with `tools/unpack_installer.py` (the copy is deleted again), its script is one block encrypted by PyArmor (`pyarmor_runtime_000000`). We do not break the author's protection. The earlier line below, that its logic can be read, is wrong.

Ways left, [AI]: 1. Look at the `.ofp` files as data when the lip archives are here, they are differences to the game's own animation files. 2. Let the installer work in a sandbox folder with copies of the files it needs, without network, after a Defender scan, and take the ordinary game files it writes there. The first film for Nikolai can come from that folder. The free disk space decides: 75 GB on D on 22 December, the pack alone takes 34 GB.

- [ ] Get the files, check them with Defender, read the installer before it runs, never let it into the owner's game folder unguarded.
- [ ] List what it changes against SynthVoiceRu, All Original Voices, UORP and our text.
- [ ] Film the talk with the Emperor in the prison, ours and this one, same place and same lines. Nikolai decides by ear and eye.
- [ ] No installer of the author in our pack. [OWNER] 22 December 2026 18:36 Minsk · «вот это плохо, нам не подходит. Придется распаковать» · «и перепаковать, если нам понравится и решим брать себе». Read the format of the `.ofp` files and of `obvr-mod.json`, restore the ordinary game files ourselves, for the film as well.
- [ ] If he likes it: measure the size of an update for the players, credit GarikGrea with the link to his page.

## Next step, after 0.4.2

- [ ] Count the lines without a Russian file. Compare the voice archives of the game with those of SynthVoiceRu and list the missing topics.
- [ ] Look for current voice packs, Shimon Mood first: version, coverage, permission to redistribute.
- [ ] If the missing lines can be taken alone, add only them beside SynthVoiceRu and listen to them in the game for length and lip sync.
- [ ] The owner chooses by ear.
