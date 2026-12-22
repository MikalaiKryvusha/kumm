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
- **Who speaks with a voice of the neural network,** counted on 23 December from the lists: 170 lines that no voice of the 1C edition has, `tools/pack043/voices/neural.py`. 51 of the quest dem02 (a Dremora woman of the Mythic Dawn quest, weapons and armor), 38 of deak02 and 13 of deak01 (the priest Ilav Dralgoner, person 0002d6ec, stands as 0002ecb8), 33 of mq15, the rest single lines. He says the long ones when `DEAk01` stands at 10 (the people who vanish near Anvil) and at 40 (the wound in time). [OWNER] 22 December 2026 23:59 Minsk · «Знаешь героев, которым через ИИ синтезировали озвучку? Дашь с таким поговорить?» Shown on 23 December, the talk about the people who vanish. **His verdict on the voice:** [OWNER] 23 December 2026 00:31 Minsk · «голос годится за неимением другого». So the 170 lines go in, a better voice for them may replace them later.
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

**The format is open, our rebuilt files do not load yet.** On 22 December 23:33 the engine refused the first of them, [bug 274](../../bugs/274_komp_voice_demo_crashes.md). Whether the installer can be done without is decided when a check sum matches. Read from the data on 22 December 2026, 22:23 to 22:46, seat `voices`. The installer stays closed: its script is one block encrypted by PyArmor and we do not break the author's protection. The `.ofp` files are open, nothing of his code was read or run.

- An `.ofp` file is `OFP1`, a JSON head and four sections. It holds complete face animations, not differences to the game: the package header and the frame of the game's own animation, the curves of the upper face as numbers of a frame and steps of 1/4096, the curves of jaw, mouth, tongue and teeth as steps of 1/256.
- The upper face comes from the English animation. It lies in the file with its English times and has to be stretched to the Russian line by the builder. Only the mouth is new and timed on the Russian sound.
- **Sound, lips AND the eleven old archives go together.** The core ends a line by the length of the mp3 in the `.bsa`. With the English archive all 51 lines of Ilav Dralgoner were cut, up to 6.3 s, 23 December 00:23, bug 274.
- **Two lengths stand in every entry:** f64 seconds of the English animation, u32 milliseconds of the Russian sound. The sequence has to get the Russian one, [bug 274](../../bugs/274_komp_voice_demo_crashes.md).
- The tools are in `KUMM/.work/voice_lipsync/tools`, not in git: `ofp.py` rebuilds the animations, `slopes.py` has the rule for the tangents of the keys, checked bit by bit on 40 783 keys of a game animation, 37 differ.
- The rebuilt sizes add up to the size of his container within 0.03 % (Misc 156 948 670 of 156 991 536 bytes, the rest is the table of the container). The check sum of a single file is not reached yet, the last bits of the mouth tangents are open. I took that for a trifle of the last bits and it was wrong: the engine stops at «Bad name index». Since 22 December 23:45 the engine reads the repaired files, the check sum is still open and no condition any more, bug 274.
- **The whole pack is built, 23 December 2026, 02:18:** 11.46 GB instead of 34. Lips 8.04 GB with Oodle, 29 % of the raw size. Sound 2.69 GB instead of 5.76: he stores the same recording once for every race that uses it, in our paks two names point to one content. Old archives 0.73 GB. Steps and numbers: branch `0.4.3-voices`, `tools/pack043/voices/README.md`, [report](../../testcases/reports/2026-12-23_komp_voices_whole.md).
- **34 GB is no fate.** His containers are not compressed. The prison scene, 345 animations, takes 460.6 MB his way and 130.5 MB with Oodle, 28 %, measured on 22 December 22:58. If the rest packs as well, the 27.8 GB of lip data become about 8 GB and the whole pack about 14 GB.
- `container.py` writes the table of an IoStore container, `scene_lips.py` builds a container with the lines of one quest. Read back, all 346 chunks are equal. The game mounted the container and could not read the animations in it.

**The scene with the Emperor** lies in the two Gen archives: 161 animations of the Emperor, Glenroy and other Imperials, 114 of Baurus, 43 of Valen Dreth, 18 of Renote, 9 of the last assassin. The voices are expected in Voices_Gen, they are in none of the ten files of Voices_Main.

**Archives.** Voices_Legacy, Voices_Main, LipSync_Main and LipSync_Gen are complete, their sha256 are the author's, Defender found nothing in them (22:23 and 22:48). Voices_Gen is on its way. `fetch_rest.py` continues it and skips what is complete. The site was unreachable from 21:28 to 22:10 until Nikolai changed the VPN.

**All five archives are here** since 22 December 23:05, sizes and sha256 are the author's.

**What his voices give, counted over all twenty of his voice paks:** of our 43 629 English lines he speaks 43 271, 358 stay English in both. That covers 34 919 `altvoice` and 8 234 `beggar` lines. 1 465 lines have a Russian sound with us and none with him: 833 sounds. 524 of the lines have a name the game uses today, mostly shouts in a fight and words of the Daedra, 128 are names of 2006 whose line of today he speaks, the rest have no face in any voice. They stay in, 32 MB in a pak of their own. His old archives hold another length for 250 of them, `archives.py` repairs it. The prison scene is complete but for 13 short calls.

**Rank of the paks, from the way the engine orders them, not seen in the game yet:** our present voices lie in `Paks/OblivionRemastered-Windows_P.pak`, a name that ranks above every `_P.pak` in `~mods`. His paks beside ours would not be heard. Ours have to go, or his need a patch number in the name, `_1_P.pak`.

**The first count, without the last archive:** he replaces 14 863 `altvoice` and 1 600 `beggar` lines that are English in our pack, and 117 lines of the first voices. Nothing is known yet about the 27 049 lines left, most of them are generic talk of the towns, which is what the last archive is named after.

- [ ] Get the files, check them with Defender, read the installer before it runs, never let it into the owner's game folder unguarded.
- [ ] List what it changes against SynthVoiceRu, All Original Voices, UORP and our text.
- [ ] Film the talk with the Emperor in the prison, ours and this one, same place and same lines. Nikolai decides by ear and eye.
  - [OWNER] 22 December 2026 22:52 Minsk · «Я буду слушать короля и смотреть на губы. Фразы не скипай» · «Слушай их тоже». 23:36, to the seat SSR · «Я императора только ради липсинка хотел смотреть. Без липсинка это безыдейно. Нужно чинить.»
  - [OWNER] 22 December 2026 23:20 Minsk · «Страницу делать мне не нужно» · «В игре демо мне сделаешь» · «Этих всех нпс ты можешь обездвижить». So he sees it live in the game: the guard and M'aiq held in place before the hero, then a new game with the Emperor. No rehearsal, 23:22: «Я сразу буду смотреть, не нужен твой отдельный прогон». He is called by voice before it begins.
  - Every line plays to its end, nothing is clicked away. The face fills the frame, the mouth is seen.
  - The agent listens before he does: each line in the recording is compared with its sound file over the whole length, right line, not cut off, and the frames of the mouth are looked at.
- [ ] No installer of the author in our pack. [OWNER] 22 December 2026 18:36 Minsk · «вот это плохо, нам не подходит. Придется распаковать» · «и перепаковать, если нам понравится и решим брать себе». Read the format of the `.ofp` files and of `obvr-mod.json`, restore the ordinary game files ourselves, for the film as well.
- [ ] If he likes it: measure the size of an update for the players, credit GarikGrea with the link to his page.

## How the players would get it

[OWNER] 22 December 2026 23:12 Minsk · «Если мы сделаем русскую озвучку новую в 0.4.3 - как её поставить игрокам, кто уже с нашей старой версией? Через настройки лаунчера?» Answered in the chat with the two ways below.

[OWNER] 22 December 2026 23:18 Minsk · «1 Новая озвучка заменяет старую, такой вариант пока предварительно.» So the first way, for now. The final word comes after he has listened to the Emperor.

- Replace the old voices, recommended: an ordinary update of the launcher. The catalogue keeps the voice id `SynthVoiceRu`, the launcher takes the new files and removes the old ones.
- A choice of three voices needs a new launcher first: `KrinikOblivionInstall.cs` accepts only `original` and `SynthVoiceRu` and exactly four plus four profiles.
- The size, measured on 23 December: 11.46 GB to download, 6.5 GB more in the game folder, about 24 GB free for the update because the launcher keeps a second copy, epic 175. His download is 4.5 GB because the installer writes the lip data on the player's machine. The launcher could rebuild the lip data from the `.ofp` files itself, the format is known.

## Next step, after 0.4.2

- [ ] Count the lines without a Russian file. Compare the voice archives of the game with those of SynthVoiceRu and list the missing topics.
- [ ] Look for current voice packs, Shimon Mood first: version, coverage, permission to redistribute.
- [ ] If the missing lines can be taken alone, add only them beside SynthVoiceRu and listen to them in the game for length and lip sync.
- [ ] The owner chooses by ear.
