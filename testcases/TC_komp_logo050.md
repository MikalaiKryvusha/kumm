# TC — KOMP main-menu logo before the key press (0.5.0 change in the Full RU test main)

> **Basis:** owner, 19 December 2026 15:57 and 16:04 (plan 139 of OblivionRemastered, queue head). Installed by `python -I -X utf8 testcases/tools/komp_logo_install.py`.
> **Stand:** the owner's single installation, Full RU 0.4.0-rc1 + LTSharpe 2.0.2 + the new manager script; game started by the same loader as the launcher's Play.

| # | Kind | Step | Expected | Status |
|---|---|---|---|---|
| L0 | smoke | Open the desktop launcher | Main button reads «Играть» | pass 16:21, frame `launcher_after.jpg` |
| L1 | smoke | Game reaches the «Нажмите любую кнопку» screen | KOMP logo beside the game logo; no version line, no «Отзыв» | pass 16:23, `title_6.jpg` |
| L2 | smoke | Press a key | Version line and «Отзыв» fade in together with the menu buttons | pass 16:24, `press_sheet.jpg`: frame at 0.9 s shows the logo only, at 2.1 s version, button and row together |
| L3 | neighbour | Open «Настройки», then go back | Logo, version and button hide with the game logo and buttons, then return | pass 16:26, `settings_sheet.jpg` |
| L3b | neighbour | Open «Моды» (MSPR list), then go back | Logo, version and button do not stay over the mods list; all return after | pass 16:34 (run 2), `r2/mods_sheet.jpg` |
| L4 | neighbour | Open the exit confirmation | Group stays dimmed under the dialog, button not clickable | partial 16:28, `exit_dialog3.jpg`: dimmed with the menu; clicking «Отзыв» under the dialog not tried |
| L5 | neighbour | UE4SS.log after start | `Main-menu logo, version and feedback ready`, no manager error lines | pass, ready line 16:23:05, no other manager lines |

Run 2 (16:32–16:34) after the judge's fixes repeated L1, L2 and the exit dialog and added L3b: all as in run 1, no manager error in `UE4SS.log`. Frames: `KUMM/.work/logo050/` and `r2/` (working set, deleted when the change is accepted). The game was closed by its own «Выйти из игры»; 674 installed files matched the receipt after exit.
