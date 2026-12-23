# Pack 0.4.3, the Russian version, in the game

> **Created:** 2026-12-23 02:30 +03:00
> **Parent:** [epic 175](../../OblivionRemastered/plans/175_EPIC_komp043.md) · [bug 273](../bugs/273_komp_ru_alt_voice.md) · [bug 274](../bugs/274_komp_voice_demo_crashes.md) · [bug 275](../bugs/275_komp_lost_texts.md)
> **Status:** T1 to T11 have run on the first pack ca4293952ad1, V and P are open
> **Outbound:** [report of the voice build](reports/2026-12-23_komp_voices_whole.md) · composer `tools/pack043/build.py`, branch `0.4.3-build` of the private pack

**Basis.** [OWNER] 22 December 2026 23:41 Minsk · «0.4.3 будет посвящена русской локализации + то, что еще успеем сделать». The expected texts and lengths come from the files, each named in its row.

**Dimensions.** Edition (Full in Russian, Full in English, both Fixed), voices (Russian, English), kind of text (name, description, message, marker, question), kind of voice (first, second, beggar, neural network, add-ons), length of a line, source of the sound (the author, our earlier pack), way of installation. Not covered: every one of the 135,020 lines by ear, other languages, Game Pass.

**Order of the coordinator,** 23 December 02:26: a candidate without the new voices first, then a second one with them.

## Hygiene, without the game

`test_build.py`, `test_texts.py`, `test_strings.py`, `test_bashed.py` and the tests of `voices/`. They prove the files, never the game.

## Candidate 1, names and texts

| # | Kind | Case | Expected | Status |
|---|---|---|---|---|
| T1 | smoke | Update 0.4.2 to the candidate through the launcher, Play, load a named test save | The game loads, «0.4.3» in the main menu, settings and save as before | pass 23 December 03:05, installed by the launcher's code without its window, [run](reports/2026-12-23_komp043_game.md) |
| T2 | smoke | Class editor, Block next to an untouched skill | Description and four ranks in Russian with the highlights of the remaster. The same for Light Armor, Heavy Armor and Sneak | pass 03:21, read in the character menu, not in the class editor, Blade beside it, [run](reports/2026-12-23_komp043_game.md) |
| T3 | | The steel cutlass 000055AB in the inventory | «Хорошая стальная сабля» | pass 03:07, [run](reports/2026-12-23_komp043_game.md) |
| T4 | | Magic: the whistle spell, cast without a horse | «Свисток для лошади», then «У вас нет лошади, которую можно вызвать.» Written straight into the string table, so this row proves that way for all 18 strings | pass 03:08, [run](reports/2026-12-23_komp043_game.md) |
| T5 | | Magic: Left Shift and left click on a spell | «Удалить это заклинание?» | pass 03:08, [run](reports/2026-12-23_komp043_game.md) |
| T6 | | Enter Bawn, cell 0009DE73. A gold vein 0011939F, a varla stone of the mod, a cloak 00005FD8 of RobesUnlocker | Russian names | pass 03:07 to 03:17 for «Баун Латта», «Золотая жила», «Плащ отвода чар». The stone of the mod was not seen, [run](reports/2026-12-23_komp043_game.md) |
| T7 | | A camp of LittleLocations on the map | «Лагерь». Rests on the lookup by words, concluded from the data only | blocked, not a pass: the player does not see this translation, the game shows none of the four markers in any language, [run](reports/2026-12-23_komp043_game.md) |
| T8 | | A shrine with too little fame. The stuffed bag searched to its end | Russian messages, the bag names its find and not the next line | pass 03:19 and 03:20, [run](reports/2026-12-23_komp043_game.md) |
| T9 | | The guard 0018D1F4 and M'aiq, the talk begun by the hero | Russian speech, the recording fits its sound file best | pass 03:22 and 03:23, by the recordings, [run](reports/2026-12-23_komp043_game.md) |
| T10 | boundary | English Full with `--english`: the journal of TG05 at stage 15, the whistle | English text, no key and no empty line | pass 23 December 03:45 to 03:49, [run](reports/2026-12-23_komp043_game.md) |
| T11 | control | The same places of T2 to T6 on 0.4.2 | The English or missing text is there, so the rows can fail | pass 23 December 03:53, English or «<MISSING STRING TABLE ENTRY>» at the places of T2 to T6, the place name was not looked at, [run](reports/2026-12-23_komp043_game.md) |

## Candidate 2, the voices of GarikGrea

| # | Kind | Case | Expected | Status |
|---|---|---|---|---|
| V1 | smoke | Update by the launcher from candidate 1, then a talk in the prison | The game loads, Valen Dreth speaks Russian, the mouth moves to the end of the line | not run |
| V2 | boundary | The announcer of the Arena, `arenaic_icannouncer_00048377`, 20.95 s, the longest line | Heard to the last word, the mouth with it | not run |
| V3 | boundary | Lines with a length of `archives.py` that the game uses: the greeting of a legionary, `imperiallegiondialogue_greeting_0004762c`, 13.04 s, 9.43 in the author's archive. An Orc at the shrine of Malacath, 00026b66, 11.84 s, 9.20 | Heard to the last word | not run |
| V4 | | A guard with `altvoice`, a beggar of the Imperial City, a Khajiit, an Argonian, an Orc | Russian speech, one of each race is enough | not run |
| V5 | | Ilav Dralgoner, `DEAk01` at 10, a voice of the neural network | As Nikolai heard it on 23 December 00:28 | not run |
| V6 | | Shivering Isles: Sheogorath, se08, 00091351. Knights: Sir Thedret or another knight, nd00 | Russian speech and mouth | not run |
| V7 | | Amusei, tg04, 00010708. His four faces have the odd form that `lips_check.py` had refused | The mouth moves, no crash | not run |
| V8 | | The intro film of a new game | Its Russian sound, the music is there | not run |
| V9 | neighbours | A shop, a fight with shouts, a book, footsteps and music for ten minutes | No silent person, no missing sound, no crash record | not run |
| V10 | cost | The same walk and talk with 0.4.2 and with the candidate, the game in front | Frame time and spikes no worse. Three times as many files are open | not run |
| V11 | control | V3 with the author's archive instead of the repaired one | The legionary ends after about 9.4 s. Without this row V3 proves nothing about the repair | not run |

**One queue for V, prepared on 23 December 04:20, not run yet.** `python -B -X utf8 testcases/tools/komp-voices/queue043.py go`, about an hour, lock kumm-voices, starts from the published 0.4.2 (7c3aec8f4fc7). Its steps can be named one by one: `before` · `install` · `talks` · `prison` · `control`. It writes heard.txt (which sound file a recording holds) and ends.txt (was the line heard to its last word) into `.work/komp043/v*`. The end check was tried on the recordings of T9: the guard 10.60 s and M'aiq 6.86 s, both whole. V9 in the queue is a fight and the whole playing time, a shop and a book are still by hand.

## The way to the player

**Queue for P, prepared on 23 December 04:20, not run yet.** From KUMM, after V:

1. P1: `komp_switch.ps1 -Pack .work/ft_build43/_work/cand4/Krinik_Oblivion_Mod_Pack_0_4_3 -Expect 7adb21c33264 -Voice original -Backup .work/komp043/p1a -Apply`, then the same with `-Voice SynthVoiceRu -Backup .work/komp043/p1b`. The script hashes every file and the originals that come back. Seen already with ca4293952ad1 at 03:42 and 03:50, there three `.bsa`, here eleven. Each backup holds up to 11.5 GB, delete it before the next step.
2. Staging without the voices: `python -B -X utf8 testcases/tools/komp042_stage.py .work/ft_build43/_work/cand3/Krinik_Oblivion_Mod_Pack_0_4_3 .work/d43 .work/komp043/notes043_stand.md 0.4.3`. The notes are those of 0.4.2 with the new number, for the stand only.
3. The update button of the published Launcher 0.5.1, P5 with it: `python -B -X utf8 testcases/tools/komp040_transfer.py --candidate .work/d43/delivery --cumulative .work/d43/patch --launcher .work/ft_042_delivery/download/KrinikOblivionLauncher_0.5.1.exe --notes .work/komp043/notes043_stand.md --work .work/d43w --edition fixed --language en --from 0.4.1 --window ru`, on a private desktop, in a copy of the game.
4. P4: the same command without `--window`, with `--edition full --language ru`. The stand breaks the largest file off in the middle and goes on.
5. P2 and P3 have no command yet: the removal on the installed game, and a disk with too little space, the launcher has no switch for it.

The delivery with the voices, 11.5 GB, waits for Nikolai's word about the free space ([epic 175](../../OblivionRemastered/plans/175_EPIC_komp043.md)): 47 GB were free at 04:17, and another launcher would change the very thing that is tested.

| # | Kind | Case | Expected | Status |
|---|---|---|---|---|
| P1 | smoke | Launcher: Russian voices, then English, then Russian again | Each time the chosen speech, the eleven `.bsa` files of the game come back by hash | not run |
| P2 | | Remove the pack | The game folder equals the clean one by hash | not run |
| P3 | boundary | An update with too little free space | The launcher says how much is missing and changes nothing | not run |
| P4 | failure | The update is stopped in the middle and started again | It goes on, no file twice, no half installation | not run |
| P5 | control | Fixed Vanilla, both languages, update from 0.4.2 | Nothing to load but the lists, every file equal by hash | not run |
