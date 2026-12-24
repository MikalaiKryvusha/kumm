# Pack 0.4.3, the Russian version, in the game

> **Created:** 2026-12-23 02:30 +03:00
> **Parent:** [epic 175](../../OblivionRemastered/plans/175_EPIC_komp043.md) · [bug 273](../bugs/273_DONE_komp_ru_alt_voice.md) · [bug 274](../bugs/274_DONE_komp_voice_demo_crashes.md) · [bug 275](../bugs/275_DONE_komp_lost_texts.md)
> **Status:** T1 to T11 have run on the first pack ca4293952ad1, V has run once, see the rows, P is open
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
| T7 | | A camp of LittleLocations on the map | «Лагерь». Rests on the lookup by words, concluded from the data only | not applicable: the game shows none of the four markers in any language, so a player has nothing to read, [run](reports/2026-12-23_komp043_game.md) |
| T8 | | A shrine with too little fame. The stuffed bag searched to its end | Russian messages, the bag names its find and not the next line | pass 03:19 and 03:20, [run](reports/2026-12-23_komp043_game.md) |
| T9 | | The guard 0018D1F4 and M'aiq, the talk begun by the hero | Russian speech, the recording fits its sound file best | pass 03:22 and 03:23, by the recordings, [run](reports/2026-12-23_komp043_game.md) |
| T10 | boundary | English Full with `--english`: the journal of TG05 at stage 15, the whistle | English text, no key and no empty line | pass 23 December 03:45 to 03:49, [run](reports/2026-12-23_komp043_game.md) |
| T11 | control | The same places of T2 to T6 on 0.4.2 | The English or missing text is there, so the rows can fail | pass 23 December 03:53, English or «<MISSING STRING TABLE ENTRY>» at the places of T2 to T6, the place name was not looked at, [run](reports/2026-12-23_komp043_game.md) |

## Candidate 2, the voices of GarikGrea

| # | Kind | Case | Expected | Status |
|---|---|---|---|---|
| V1 | smoke | Update by the launcher from candidate 1, then a talk in the prison | The game loads, Valen Dreth speaks Russian, the mouth moves to the end of the line | pass 23 December 08:17: 750 files by the launcher code, then the whole scene, four taunts of Dreth, the guards, the Emperor, every line to its end, [run](reports/2026-12-23_komp043_prison.md) |
| V2 | boundary | The announcer of the Arena, `arenaic_icannouncer_00048377`, 20.95 s, the longest line | Heard to the last word, the mouth with it | pass at 16.88 s only: Claudius Arcadia whole to the last word, the mouth with it, [run](reports/2026-12-23_komp043_game.md). The announcer was not heard, tried again on 23 December 12:11, [run](reports/2026-12-23_komp043_palace.md) |
| V3 | boundary | Lines with a length of `archives.py` that the game uses: the greeting of a legionary, `imperiallegiondialogue_greeting_0004762c`, 13.04 s, 9.43 in the author's archive. An Orc at the shrine of Malacath, 00026b66, 11.84 s, 9.20 | Heard to the last word | pass 04:52 for Adamus Phillida, 13.04 s, whole. The Orc at the shrine not run, [run](reports/2026-12-23_komp043_game.md) |
| V4 | | A guard with `altvoice`, a beggar of the Imperial City, a Khajiit, an Argonian, an Orc | Russian speech, one of each race is enough | pass 04:33 to 04:48: guard, beggar, Khajiit, Argonian, Dunmer, Orc, all by the recordings, [run](reports/2026-12-23_komp043_game.md) |
| V5 | | Ilav Dralgoner, `DEAk01` at 10, a voice of the neural network | As Nikolai heard it on 23 December 00:28 | pass 04:50, «Договор нарушен. Враг победил.», 5.13 s, whole. By ear nobody, [run](reports/2026-12-23_komp043_game.md) |
| V6 | | Shivering Isles: Sheogorath, se08, 00091351. Knights: Sir Thedret or another knight, nd00 | Russian speech and mouth | pass for Knights, Sir Thedret, two lines whole, and for a woman of Dementia, 5.55 s. Sheogorath on his throne speaks Russian, his first line of 9.63 s whole, 23 December 12:18. He had been silent because no quest of his had begun, [run](reports/2026-12-23_komp043_palace.md) |
| V7 | | Amusei, tg04, 00010708. His four faces have the odd form that `lips_check.py` had refused | The mouth moves, no crash | pass 04:34, «Продолжай.», the mouth opens and closes with the line, [run](reports/2026-12-23_komp043_game.md) |
| V8 | | The intro film of a new game | Its Russian sound, the music is there | pass, 23 December 14:39, by the recording of 08:02. `Intro_21_9.bk2` has 3480 frames at 30 a second and no sound of its own, 116 s, its sound is 205096107, 115.5 s. The recording began 2.9 s after the film, so the search for the whole sound had to fail. Eight pieces of the Russian sound lie in it at one and the same offset, likeness 0.40 to 0.70. The English one fits only where nobody speaks, `.work/komp043/film2.py`. By ear nobody |
| V9 | neighbours | A shop, a fight with shouts, a book, footsteps and music for ten minutes | No silent person, no missing sound, no crash record | partial: a fight of 40 s and 25 minutes of play in two games. One crash at 04:42:52, bug 274, when the script closed a talk in the middle of a line. A shop, a book and music not looked at, [run](reports/2026-12-23_komp043_game.md) |
| V10 | cost | The same walk and talk with 0.4.2 and with the candidate, the game in front | Frame time and spikes no worse. Three times as many files are open | pass standing: 66.5 frames a second and 14.7 ms CPU, 66.1 and 14.8 on 0.4.2, worst 1 % 17.2 and 19.4. In a talk 89 and 68, with different people, so no comparison, [run](reports/2026-12-23_komp043_game.md) |
| V11 | control | V3 with the author's archive instead of the repaired one | The legionary ends after about 9.4 s. Without this row V3 proves nothing about the repair | fail as a control 05:11: with the author's two archives the line of V3 is whole too. So V3 does not prove the repair of the archives, [run](reports/2026-12-23_komp043_game.md) |

**One queue for V, run on 23 December 04:23 to 05:11.** `python -B -X utf8 testcases/tools/komp-voices/queue043.py go`, lock kumm-voices, starts from the published 0.4.2 (7c3aec8f4fc7). Its steps can be named one by one: `before` · `install` · `talks` · `prison` · `control`. It writes heard.txt (which sound file a recording holds) and ends.txt (was the line heard to its last word) into `.work/komp043/v*`. The end check was tried on the recordings of T9: the guard 10.60 s and M'aiq 6.86 s, both whole. V9 in the queue is a fight and the whole playing time, a shop and a book are still by hand.

## A line cut short by the player, bug 274

**Basis.** [Bug 274](../bugs/274_DONE_komp_voice_demo_crashes.md): on 23 December 04:42 the game ended when our script closed a talk in the middle of a line. A player has one way to cut a line, E, «Пропустить». Question: does the game live after it? Tool `testcases/tools/komp-voices/skip274.py`, the real key E, the pack with the voices.

**Dimensions.** What follows the line: the answers, or the end of the talk (flag Goodbye of the line, the menu closes while the voice is being stopped) · moment of the press: 0.2 s, 2.5 s after the start · number of presses: one, two within 0.08 s, six within half a second, one every half second · who begins the talk: the hero, or the person (the Emperor) · add-ons: Knights, Shivering Isles. Not covered: a gamepad, a person who dies or is attacked during the talk.

| # | Kind | Case | Expected | Status |
|---|---|---|---|---|
| S1 | smoke | A greeting that ends the talk, Claudius Arcadia, one press early and one in the middle | The voice stops, the menu closes, the game lives | pass 23 December 11:02, [run](reports/2026-12-23_komp043_skip274.md) |
| S2 | boundary | The same with two and six quick presses, the last ones meet a menu that is closing | The game lives. The talk may begin again, E is also the key to talk | pass 11:03, the talk begins again, [run](reports/2026-12-23_komp043_skip274.md) |
| S3 | | Ocato, Gregory Arne, Ortis, the arena recruit, Casta Flavus, the same | as S1 and S2 | pass 11:04 and 11:29 to 11:31, 25 lines, [run](reports/2026-12-23_komp043_skip274.md) |
| S4 | | A greeting that leads to the answers: Adamus Phillida, Jastira Nanus, Sir Thedret of the crash, a beggar. Then Esc at the answers | The answers appear at once, Esc leaves the talk, the game lives | pass 11:23 to 11:29, [run](reports/2026-12-23_komp043_skip274.md) |
| S5 | smoke | The prison at the start of a new game, every line of the guards and the Emperor is skipped, the answers are taken with E | The scene goes on to the secret door, the game lives | pass twice, 11:12 and 11:20, [run](reports/2026-12-23_komp043_skip274.md) |
| S6 | control | The place of the crash can be reached at all: the record of 23 December 04:42 with our script | The same three addresses | seen on 22 and 23 December, not repeated on purpose, [house rule 46c](../HOUSE_RULES.md) |

## The way to the player

**Queue for P, prepared on 23 December 04:18, not run yet.** From KUMM, after V:

1. P1: `komp_switch.ps1 -Pack .work/ft_build43/_work/cand4/Krinik_Oblivion_Mod_Pack_0_4_3 -Expect 7adb21c33264 -Voice original -Backup .work/komp043/p1a -Apply`, then the same with `-Voice SynthVoiceRu -Backup .work/komp043/p1b`. The script hashes every file and the originals that come back. Seen already with ca4293952ad1 at 03:42 and 03:50, there three `.bsa`, here eleven. Each backup holds up to 11.5 GB, delete it before the next step.
2. Staging without the voices: `python -B -X utf8 testcases/tools/komp042_stage.py .work/ft_build43/_work/cand3/Krinik_Oblivion_Mod_Pack_0_4_3 .work/d43 .work/komp043/notes043_stand.md 0.4.3`. The notes are those of 0.4.2 with the new number, for the stand only.
3. The update button of the published Launcher 0.5.1, P5 with it: `python -B -X utf8 testcases/tools/komp040_transfer.py --candidate .work/d43/delivery --cumulative .work/d43/patch --launcher .work/ft_042_delivery/download/KrinikOblivionLauncher_0.5.1.exe --notes .work/komp043/notes043_stand.md --work .work/d43w --edition fixed --language en --from 0.4.1 --window ru`, on a private desktop, in a copy of the game.
4. P4: the same command without `--window`, with `--edition full --language ru`. The stand breaks the largest file off in the middle and goes on.
5. P2 on a copy: command 3 without `--window` and `--from`, with `--edition full --language ru --clean-voice SynthVoiceRu`, it installs on a clean copy and removes the pack. No game may run beside P2, P4 and P5, the launcher refuses then. P2 on the installed game and P3 have no command yet: the removal on the installed game, and a disk with too little space, the launcher has no switch for it.

The delivery with the voices, 11.5 GB, waits for Nikolai's word about the free space ([epic 175](../../OblivionRemastered/plans/175_EPIC_komp043.md)): 47 GB were free at 04:17, and another launcher would change the very thing that is tested.

| # | Kind | Case | Expected | Status |
|---|---|---|---|---|
| P1 | smoke | Launcher: Russian voices, then English, then Russian again | Each time the chosen speech, the eleven `.bsa` files of the game come back by hash | pass 23 December 08:29: Russian, English, Russian, 750, 678 and 750 files by hash, eleven originals back, by the launcher code without its window, [run](reports/2026-12-23_komp043_delivery.md) |
| P2 | | Remove the pack | The game folder equals the clean one by hash | pass 23 December 12:08 on a copy of the game, by the final launcher 0.5.2: a clean installation of 750 files, then the removal, 15 originals back, [run 18](reports/2026-12-23_launcher052.md) |
| P3 | boundary | An update with too little free space | The launcher says how much is missing and changes nothing | pass 23 December 16:17, launcher 0.5.3, a staged 0.4.3 with the voices: «Для установки на диске D: нужно 13,7 ГБ свободного места, а свободно 5,6 ГБ.», every installed file as before by hash, [run](reports/2026-12-23_komp043_space.md). Once more with the final candidate |
| P4 | failure | The update is stopped in the middle and started again | It goes on, no file twice, no half installation | pass without the voices, 640 files by hash, from 0.4.1, [run](reports/2026-12-23_komp043_delivery.md) |
| P5 | control | Fixed Vanilla, both languages, update from 0.4.2 | Nothing to load but the lists, every file equal by hash | pass for English through the window, «Нужно скачать 0 Б», from 0.4.1, [run](reports/2026-12-23_komp043_delivery.md). Pass for Russian from 0.4.2 on 23 December 16:19, 61 files by hash, only the lists loaded, [run](reports/2026-12-23_komp043_space.md). The release brings the guide to Fixed too, so its update weighs 5.6 MB more |
| P6 | neighbours | A save of 0.4.2 with things in the chests of a bought house and four rings on, loaded after the update. «Difficulty Slider Fixed.esp» has left the load order, 15 plugins stand one place lower | Every thing is there, the fifth ring is refused | pass 23 December 16:45 on cand8 in Russian with the voices, 27 things of the moved plugins, six chests, four rings, [run](reports/2026-12-23_komp043_old_save.md). English not run, its order moves in the same way |

## Names in conversations without the plate

Basis: [OWNER] 23 December 2026 15:56 Minsk · «имя в разговоре нравится, делаем в 0.4.3.», his picture `.work/hud_mods/runs/now/now_talk1.webp`. Dimensions: language, light behind the letters, neighbours in the same window. Left out: other resolutions, the letters and their size are those of the game.

| # | Kind | Case | Expected | Status |
|---|---|---|---|---|
| N1 | smoke | Full in Russian on the candidate, talk to the guard of the bridge by day, `.work/dialog_name/walk8.py ru` | The name stands on the picture with a dark outline, no plate and no dark cloud around it | pass, 23 December 17:10, candidate 8, `.work/dialog_name/runs/walk_ru_1707/day1.webp` to `day3.webp`. The first try of 16:44 opened no conversation, the guard had walked off |
| N2 | boundary | Full in English, the same talk by night, over dark ground | The name can be read, no plate | pass, 23 December 17:24, «Imperial Jailor» over dark armour, no plate, [run c10](reports/2026-12-23_komp_cand8_c10.md) |
| N3 | control | A pack without the archive | The black plate is there | pass, the Emperor on candidate 4, `.work/komp043/prison_0802/talk1.webp`, 23 December 08:02 |
| N4 | neighbours | The subtitle under the name, the options on the left, the footer | As before: subtitle below the name, options and footer in their places | pass, the same frames: options, icons and footer in their places. The subtitle was gone before the first frame, its place is open until N2 |
