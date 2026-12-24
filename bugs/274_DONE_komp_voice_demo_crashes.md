# Bug 274 — the game crashed three times in the live demo of the Russian voices

> ✅ **DONE, public since pack 0.4.3, the crash of the editor since 0.4.5.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🟡 the lips are repaired and accepted, [report](../testcases/reports/2026-12-22_komp_lips274.md) · the crash after M'aiq and Sir Thedret comes from our remote, a player who skips with E does not cause it, [run](../testcases/reports/2026-12-23_komp043_skip274.md) · the crash of the editor comes from [bug 280](280_DONE_komp_cyrillic_font_crash.md), Russian letters in the old fonts
**Severity:** S1, Nikolai saw all three live. Nothing of it is in a published pack.
**Version/build:** Full RU 0.4.2 with the repaired Bashed Patch (catalogue 2997bf217660), Steam 1.512.105.0 · **When/context:** 22 December 2026, 23:27 to 23:33, seat `voices`
**Goal:** Avoid. No file or command of a test brings the game down before the owner.
**Fixing:** the next session of the voices, before any other film with lips.

[OWNER] 22 December 2026 23:33 Minsk · «Креш когда я попытался сделать импорт героя» · «Починка крешей приоритет #1» · «Креш в тюремной камере».

## The three crashes

| Time | Where | Record | Cause |
|---|---|---|---|
| 23:33:29 | prison cell, run `king_owner1`, no remote in use | `UECC-Windows-…`, newest of 22 December | **Proven.** ObjectSerializationError, `Facial/ValenDreth/A_charactergen_chargentaunt2_0003333d_1`: Bad name index 3918591/782, AsyncLoading2.cpp:1793. Our rebuilt mouth animation cannot be read by the engine |
| 23:31:33 | character editor, hero import, run `demo_king1` | `UECC-Windows-E6F75EE0…`, reading 0x1d0525cf718 | **Another cause than we thought, 23 December 22:42:** the record stands at exe+68E3BD1, where the old fonts read a Russian letter as a negative number, [bug 280](280_DONE_komp_cyrillic_font_crash.md). The same address crashed on 14 December without this scene. The remote (`king.py`, SetCurrentName at 23:31:26) wrote the Russian name that was laid out, it was the occasion and not the fault. That the same import went through at 23:33:20 fits: it depends on what lies in memory in front of the font |
| 23:27:50 | after the talk with M'aiq, run `demo_people` | `UECC-Windows-26D9955C…`, reading 0x8, +d890e0 +472c3bb +4590dbb | **Place found, trigger likely.** The game closed the subtitles of a speaker who was gone for it, see below. Before it the remote had switched off his movement (DisableMovement), begun the talk (startconversation player), closed the dialogue menu and sent `prid`. The new voices and lips were not in the game yet |

## The place of 22 December 23:27 once more · 23 December 2026, 04:42:52

`UECC-Windows-…`, newest of that morning: reading 0x8, +d890e0 +472c3bb +4590dbb, the three addresses of the talk with M'aiq. Pack 7adb21c33264 with the new voices, run `.work/komp043/v1`. Sir Thedret (0A000F76, placed, 110 units away, movement off) was speaking his third line when `talk.py` closed the menu by `RegisterSendClickedCloseIcon`. The game was gone 40 ms later.

| Seen | Talk begun by | Person near | Line still running at the close | Crash |
|---|---|---|---|---|
| 22 December 23:27, M'aiq, voices of 0.4.2 | startconversation | no, by the note above | not recorded | yes |
| 23 December 03:22 to 04:42, eight talks, guard, M'aiq, Adamus, beggar and others | the hero's own action | yes | no, the subtitle was already hidden | no |
| 23 December 04:42, Sir Thedret | the hero's own action | yes | **yes** | yes |

So the new voices are not needed for it, and the distance is not the condition either. The line that is cut off by the close is the suspect, seen once. **Esc of a player, 23 December 05:27, 0.4.2, run `esc_0525`:** pressed 5 s into the line of Claudius Arcadia and of Jastira Nan. The game lived both times. With Jastira the line stopped and the talk stayed open. So the first Esc does not close the menu over a running line, our remote did. **Seen again on 23 December 08:32 with the new voices, by film:** while Claudius Arcadia speaks, Esc does nothing at all, the game offers only «E Пропустить», he goes on to the end. A player can cut a line only by skipping it with E. That case has not run: the next start hung while loading, [bug 202](202_komp_load_hang.md). `queue043.py leave <run> <who>` skips with E three times now and leaves with Esc at the answers. Not settled: leaving the talk by Esc did not work on this stand, where the AI of people is off, and nobody tried it with a person of the world or with the new voices. Until then `talk.py` waits for three silent seconds before it closes.

**A player cuts lines with E, 23 December 2026, 11:02 to 11:31, pack with the voices: no crash.** 55 lines of eleven people, in 35 of them the talk ended together with the line, one to six presses, the Emperor in the prison twice, Sir Thedret of 04:42 too. [Run](../testcases/reports/2026-12-23_komp043_skip274.md), tool `skip274.py`. Why, read in the executable: skip stops the voice first (`Stop_Dialogue`) and takes the next line while the menu is whole. Our `RegisterSendClickedCloseIcon` fades the menu out over the running voice, [notebook](../../OblivionRemastered/researches/132_instances.md#22-december--messages-from-the-old-core-to-unreal-may-arrive-without-their-actor). The window offers no «leave» while somebody speaks. Nothing to repair in the pack. Not covered: a gamepad, an attack in the middle of a talk.

## What went wrong in the work

The rebuilt animations were checked by size, by header and by reading the container back. No reader of Unreal assets had opened one, and the author's check sum had not been reached. Both were known and the file went into the game before the owner all the same.

## Cause of the third crash, found and repaired without the game · 22 December 2026, 23:42, seat SSR (fb0b67)

[OWNER] 22 December 2026 23:36 Minsk · «Я императора только ради липсинка хотел смотреть. Без липсинка это безыдейно. Нужно чинить.»

[OWNER] 22 December 2026 23:43 Minsk · «Можно битые файлы починить?» · «Если не понятно, какая анимация должна быть - просто завершать анимацию, чтобы герой закрывал рот». So the fallback for a line that cannot be rebuilt is a mouth that closes, never the English movement and never a broken file. Not needed so far, all 345 were repaired.

- **Cause.** The compressed part of an animation begins with: raw size, number of tracks n and n track numbers, number of curve names and the names. `ofp.py` wrote the raw size 8 bytes before the names. Right for a file without a track. In a file with one track that place is n itself: 1 became 11925 in 0003333d_1, the engine read 11925 track numbers and then names out of the middle of nowhere, «Bad name index 3918591/782».
- **Extent.** 211 of the 345 animations of the prologue have a track and were broken, 134 were right.
- **Repair.** `ofp.py` steps 4 bytes back when it finds the 1. The existing container was repaired in place: `.work/voice_lipsync/lips_fixed/KOMP_TEST_lips_charactergen_P.{utoc,ucas,pak}`.
- **Check.** `python -B -X utf8 .work/voice_lipsync/tools/lips_check.py <container.utoc>` reads every file as the engine does: tracks, names, curve heads without a gap, rising times, length of the stream, the bytes behind it. The broken container: 211 refused, 0003333d_1 among them. The repaired one: 345 of 345. The game's own files pass the same reader up to their other curve codecs, the bytes behind the curves are equal in all 24 that were compared.
- **Not proven.** The author's check sum still does not match, our curves are all cubic and the game mixes three codecs. No run in the game yet. The reader is ours, the engine is the judge.

## The mouth closes before the line ends · 22 December 2026, 23:48

[OWNER] 23:48 Minsk, to the coordinator, playing run `king_fix1` with the repaired lips · «Не у всех фраз губы шевелятся. То есть, у начала фразы правильно, а потом герой рот закрывает, хотя реплика еще звучит дальше.»

- **The crash is gone in this run.** At 23:45:45 he left the editor into the cell, the game was alive minutes later. In `king_owner1` it had ended two seconds after that point.
- **Measured,** `.work/ssr_marks/lengths.py`: in 295 of 345 files the last key lies more than 0.1 s behind the end of the sequence, median 1.43 s. The movement for the whole Russian line is in the file, the length of the sequence is still the English one, so the engine stops early.
- The start of our files equals the game's except for three numbers, the length is not among them. It stands as f32 behind the u32 30 of the frame rate, 13.33 in 0003333d_1. In 35 files that mark does not find it.
- **Cause, measured by the coordinator on 22 December 23:52.** Our own reading of the format was wrong. The u32 behind the seconds of an `.ofp` entry is the length of the RUSSIAN sound in milliseconds: 11925 in 0003333d_1, and the sound of that line lasts 11.93 s. We had taken it for the size of the raw data and written it over that field. The seconds in front of it are the length of the ENGLISH animation, and we wrote them back unchanged. [OWNER] 23:48 «Что-то словно ограничивает длительность анимации», 23:49 «Может оригинальные англискикие таймфреймы?» He was right.
- **Numbers over 496 rows of voice and line,** `.work/lip_len/lengths.py`, ten per cent steps: the mouth keys end 0.02 to 0.05 s before the Russian sound in every line. The length of the sequence was 2.8 s too short to 0.55 s too long.
- **The old voice archive is not the limit IN THE PRISON,** see the next section for the lines where it is. Checked because Nikolai asked at 23:48 whether something conflicts: its mp3 files are 0.07 to 0.09 s longer than the Russian sound in all 340 lines that have one.
- **Repair.** `ofp.py`: the length is the Russian sound, rounded up to a frame. The upper face comes from the English animation and is stretched to the new length, the slopes of its keys become flatter by the same quotient. The size of the raw data stays the game's. A mouth key behind the end of the sequence stops the build. `lips_check.py` got `ends`, `scene_lips.py` calls it for every file.
- **Result without the game,** `.work/voice_lipsync/lips_ru`: 345 of 345 readable, the length 0.00 to 0.03 s behind the end of the sound. The same measurement on the container of before shows the defect.
- The author's check sum still does not match in 288 variants of the arithmetic, `.work/lip_len/match.py`. Our curves are all cubic, the game mixes three codecs, so equal bytes are not to be expected.

## The line itself is cut: the old voice archive holds its length · 23 December 2026, 00:23

[OWNER] 00:23 Minsk, in the talk with Ilav Dralgoner, run `ilav2` · «обрезаются фразы на конце, по длительности английских реплик» · 00:24 «можно это починить?»

- **Measured,** `.work/lip_len/deluxe.py`: in the game's own `AltarDeluxe.bsa` all 51 lines of his two quests are shorter than the Russian sound, by 0.55 to 6.29 s. In the author's archive of the same name the lengths are the Russian ones, 0.06 s longer at most, one general line is 0.47 s shorter.
- **So the core takes the length of a line from the mp3 in the old archive,** [AI] by the match of his words with the numbers. In the prison nothing was cut because the archives of SynthVoiceRu, already Russian, were installed there.
- **Repair:** all eleven archives of `OBVR_RU_Voices_Legacy` belong to the voice pack, sound and lips alone are not enough. Tried in run `ilav3` with his `AltarDeluxe.bsa`, the original renamed beside it, `.work/lip_len/swap.py`. **Heard by the owner:** [OWNER] 23 December 2026 00:28 Minsk · «да, сейчас хорошо я фразами, не образаются на концах».
- His other topics (the attack on the chapel of Anvil and the like) were English: they belong to Knights, whose files were not in the trial.

**The whole pack, 23 December 2026, 02:18.** In the author's own archives 263 names are too short, by up to 7.62 s: 250 of them he left English and our old pack has a sound for them, 13 are his own (Altmer and Dunmer women in msfin, men in ms13alt, one line in ms31). Only some of them are ever heard: 70 have the name the game uses today, 16 of those a face of their own voice. The others are names of 2006, the line of today stands beside them under another quest or topic and was right already. `archives.py` gives all of them a content of the right length. Afterwards all 135 020 lines lie between 0.01 s too short and 0.28 s too long, [report](../testcases/reports/2026-12-23_komp_voices_whole.md). Four faces of Amusei have a track and only 12 bytes behind the curves, the game's own files too, `lips_check.py` accepts that now.

## Next steps

- [x] The length of the sequence, above.
- [x] Nikolai saw the scene with it, run `king_ru1`, 23:55 to 00:01, exit 0. [OWNER] 22 December 2026 23:59 Minsk · «Да, работает отлично.»
- [ ] Open a rebuilt animation offline with a reader that parses AnimSequence (UAssetAPI or CUE4Parse) next to the game's own. The red case is 0003333d_1, a file with 782 names. The first generic faces have about 200.
- [ ] The way proposed by the seat SSR, who read the third record independently and named the same file: turn every lip asset back with `retoc to-legacy` and open it with UAssetGUI. All 345, not one: a neighbour can spoil memory without a message.
- [x] Suspects, the first one was it: the place where `ofp.py` writes the raw size (`place_raw`), the closing block of 12 bytes instead of 8 in some files, curves that are not cubic.
- [ ] The author's check sum, BLAKE3 of the finished file, first 20 bytes, algorithm confirmed on the game's own container, would prove equality with his files. Since run `king_fix1` it is no condition any more: the engine reads our files.
- [ ] `king.py` waits for «Character editor ready» in UE4SS.log before it touches the editor.
- [x] The first crash, read from the executable by the seat SSR (fb0b67), 22 December 23:35: the queue of messages from the old core to Unreal (+4590da0) called the handler +472c3b0 with an empty `VPairingEntry`, and +d890e0 reads field 8 of it. The message is `Hide_Dialogue_Subtitle`. So at the close of the talk the speaker had no pair any more. One of two places that queue this handler was read, 0x6761b80, the other, 0x6761842, was not. That the remote's commands took the pair away is likely and not proven.
- [ ] For later talks: begin them by the hero's own interaction, not by startconversation, and close them while the person is near and loaded.

The broken container is kept in `.work/voice_lipsync/lips_broken`, the archives in `.work/voice_lipsync/files`.

## Links

[Voice notes with the format](../ideas/oblivion/russian-voice-coverage.md) · [bug 273](273_DONE_komp_ru_alt_voice.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the lips are written anew and as long as the Russian sound, the editor fell by [the old fonts](280_DONE_komp_cyrillic_font_crash.md), the crash after a talk comes from a command of our remote alone.
- Where: public since pack 0.4.3, the crash of the editor since 0.4.5.
- How verified: he accepted the lips on 22 December at 23:59, [report](../testcases/reports/2026-12-22_komp_lips274.md). 55 lines of eleven people cut short with E, no crash, [run](../testcases/reports/2026-12-23_komp043_skip274.md).
