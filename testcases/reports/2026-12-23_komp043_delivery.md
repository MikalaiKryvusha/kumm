# Test run report — 0.4.3 without the voices on its way to the player: P4 and P5

**Created:** 2026-12-23 07:33 +03:00 · **Run by:** Claude Opus 5.6, coordinator, chat 2 of the relay, e8a542 · **Version/build:** pack ca4293952ad1 without the voices, staged as v0.4.3 on this machine only, the published Launcher 0.5.1

## 1. Work

[TC_komp043](../TC_komp043.md), «The way to the player», cases P4 and P5. Basis: [epic 175](../../../OblivionRemastered/plans/175_EPIC_komp043.md). Nothing was published, the feed is a server of the stand on this machine.

## 2. Contour

`testcases/tools/komp042_stage.py` cuts the pack into the files of a release: 118 parts in the full inventory, 28 files and 73 MB to upload on top of v0.4.0. `komp040_transfer.py` prepares a copy of the game with 0.4.1 installed and runs the launcher of the players against it, P5 through its window on a private desktop. No game may run meanwhile.

REAL WORLD: accumulated — a copy of the game made by the stand, with foreign folders of the same names in it; data and machine — his machine, not his installation; path — P5 presses the buttons of the window, P4 calls the same code without the window.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 07:16 +03:00 | `python -B -X utf8 testcases/tools/komp042_stage.py .work/ft_build43/_work/cand3/Krinik_Oblivion_Mod_Pack_0_4_3 .work/d43 .work/komp043/notes043_stand.md 0.4.3` | exit 0, patch bd19f6576392fc47 |
| 2 | 2026-12-23 07:17 +03:00 | P5, command 3 of the case file | exit 1, the launcher saw the running game of another test and refused to install |
| 3 | 2026-12-23 07:29 +03:00 | P5 again | exit 1, the stand waited for the number 0.4.2, fixed in `komp042_window.py` and now given by the pack |
| 4 | 2026-12-23 07:30 +03:00 | P4: `komp040_transfer.py … --edition full --language ru --from 0.4.1` | exit 0 |
| 5 | 2026-12-23 07:32 +03:00 | P5 a third time | exit 0 |
| 6 | 2026-12-23 08:24 to 08:29 +03:00 | P1 on the installed game with 7adb21c33264: `komp_switch.ps1 … -Voice original`, then `-Voice SynthVoiceRu` | exit 0 twice |

## 4. Checks

Hygiene: both changed tools compile
Functional run: the published launcher on a copy of the game · read: its buttons and its question, the installed files by hash, the requests to the server

| Case | Status | Observation |
|---|---|---|
| P5 Fixed Vanilla, English, by the window in Russian | pass | «Обновить сборку» appears, «Что нового» leads to v0.4.3, the question reads «Обновить сборку с 0.4.1 до 0.4.3? Нужно скачать 0 Б», «Да», then «Играть» is back and the receipt says 0.4.3. Served: 819,560 bytes, the lists alone |
| P4 Full, Russian, broken off in the middle | pass | after the cut the old installation is whole, the second try goes on at byte 1,306,304, 640 files equal by hash, voices and language kept, 26 files of the old pack removed, three foreign folders untouched |
| P1 speech Russian, English, Russian | pass, without the window | 678 files verified with the English speech, the eleven .bsa files of the game back, 750 files with the Russian speech afterwards |
| The launcher beside a running game | pass, by chance in run 2 | «Игра запущена. Закройте её и нажмите …», nothing was installed |

## 5. Found

- none in the pack and in the launcher
- Not covered: P5 in Russian and from 0.4.2 as the installed version, both runs start from 0.4.1 · P2 and P3 · the update button with the voices
- My mistake: P5 was started while a game ran, run 2 is lost to that

## 6. Traces

`KUMM/.work/komp043/stage.txt`, `p4.txt`, `p5.txt`, staged files in `KUMM/.work/d43`. Not in git.

## 7. Verdict

partial — P4 and P5 pass for the pack without the voices, P1 for the pack with them. Open: P2, P3 and the update button with the voices.
