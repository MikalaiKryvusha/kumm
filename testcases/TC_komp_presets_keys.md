# TC — keyboard in the character editor after the native «Облики» tab (bug 199, runs 31–32)

**Basis:** Nikolai 2026-12-19 23:29 «да, Enter для «Выбрать» только в редакторе»; 23:37 — Enter was not checked on «Облики»; research 199 (keyboard map of the game).
**Stand:** the owner's Full RU, new game through `testcases/tools/komp-editor/editor.py`, the mod from the 0.5.0 working tree via `komp_presets_install.py`.
**Dimensions:** six tabs (Раса, Тело, Голова, Волосы, Обзор, Облики) × {footer hint, Enter press with the stock focus, Enter press after a mouse choice on «Облики»}; E/Q at both edges; neighbours: the name field on «Обзор» (Enter commits the text there), the «Облики» dialog (Да/Нет).
Not covered here: controller, mouse beyond one choice, English, sound.

| # | Case | Steps | Expected | Status |
|---|---|---|---|---|
| K1 smoke | Footer on «Облики» | E ×5 from «Раса», frame of the footer | «[Enter] Выбрать», Escape «Назад», no empty icon | |
| K2 | Enter on «Облики», nothing chosen | on «Облики» press Enter | nothing changes behind the page: race, sex, page index stay (probe `kcsnative`, frame) | |
| K3 | Enter on «Облики» after choosing an entry with the mouse | click «Криник_1», press Enter | what the stock Accept does with the focused entry, read from the frame; no change of the hero | |
| K4 | Footer and Enter on «Раса» | on «Раса» frame, press Enter | «[Enter] Выбрать · [F] …»; Enter presses the focused race tile like stock E did | |
| K5 | Footer on «Голова» | frame | «[Enter] Выбрать · (R) Сбросить всё» | pass (run 31) |
| K6 | Footer on «Тело», «Волосы», «Обзор» | frame each | «[Enter] Выбрать» on each | |
| K7 | E/Q edges | E on «Облики», Q on «Раса» | index stays 5 / 0 | pass (run 30, E edge); Q edge — |
| K8 neighbour | Name field on «Обзор» | click the field, type, press Enter | the text is committed, no page turns, letters E/Q typed | |
| K10 smoke | F icon at the opening | `opening_video.sh <name>` from the title, 60 fps footer strip | «[F] Открыть статистику» on «Раса» carries F in the first frame the footer shows | |
| K11 neighbour | Q/E hints of the header at the opening | the same video, header frames | Q left of the tabs from the first frame; E right of them | |
| K12 neighbour | F works at once | right after «Character editor ready» press F on «Раса» | the stats panel opens, the footer text turns to «Закрыть статистику» | |
| K13 neighbour | Keys after the editor closes | finish the editor («Продолжить» on «Обзор», confirm), in the world press F and Q | F and Q do what the stock game does in the world (no stats panel, no tab turn); `kcskeys` lists no CharacterCreation context applied | |

## Run 32 (2026-12-19 23:38–23:41, `.work/komp-editor/keys32.sh`, frames `.work/komp-editor/k*.jpg`)

- K1 smoke: E ×5 from «Раса» → 1, 2, 3, 4, 5 (`kcsnative` each step, switcher `active` follows); the «Облики» footer (`k1_oblik.jpg`) reads «[Escape] Назад · [Enter] Выбрать · [F] Открыть статистику» — **pass**.
- K2: Enter on «Облики» → index 5, page 5, race Imperial, the same male hero and page in `k2_after_enter.jpg` — **pass**. Gap found: our page takes no keyboard focus, so arrows and Enter choose nothing there while stock pages navigate by keyboard — open (rule 55 acceptance).
- K7: E on «Облики» stays 5 — **pass**; Q edge — **blocked**: the game lost the foreground while Nikolai typed, `input.ps1` refused (Q ×5 went 5→3).
- K4, K3, K8 — **not run** (same focus loss / not reached).
- K6 «Обзор»: footer «[Enter] Выбрать · Сбросить всё» — **fail**: no key icon at «Сбросить всё» (Nikolai, 23:39). R hold lives in `IMC_UI_Specific_CharacterCreation_GenericPage`; whether «Обзор» shows it in the stock game is unknown — next: a control run with the mod's key layer off.
- Saves: only `saves_meta.sav` changed (165 bytes, SaveHash), restored from `backup32`; remote restored (77c5bec8); lock FREE.

## Run 35 (2026-12-20 00:04–00:07, the menu pak `KrinikOblivionCharacterEditor_P` in `~mods`, `.work/komp-editor/menu35.sh`)

- K6 «Обзор»: «[Enter] Выбрать · [F] Открыть статистику» by the tab press and by E from «Волосы» — **pass** (the run-32 fail fixed by the pak).
- K1 «Облики»: «[Escape] Назад · [Enter] Выбрать», no reset, no stats — **pass**. «Волосы»: «[Enter] Выбрать · (R) Сбросить всё» — **pass**.
- K10 (new, Nikolai 00:07): «Открыть статистику» on «Раса» is drawn without the F icon for about a second when the editor opens — **fail**, open;
  check on a 60 fps video of the opening (native version, and with the mod's key layer added a second later).
- K10 run 36 (00:11): reproduced on a 60 fps video of the opening — F absent ≈ 1.9 s after the footer fades in, Enter present from the first frame; cause not yet attributed (control with the mod's layer delayed is next).
