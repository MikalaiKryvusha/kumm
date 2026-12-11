# TC — KOMP launcher 0.3.0: the window against its approved reference

> **Created:** 2026-12-11 · on the owner's word 22:30 (HOUSE_RULES 49): the window is shown only when finished and every row below passes.
> **Parent:** OblivionRemastered plan 84, step 5а
> **Status:** written 2026-12-11 22:31 +03:00; walked by snapshot only on rows marked so; most rows open
> **Outbound:** —

**Reference.** The 0.2.0 window the owner called beautiful (22:16, `KUMM/.work/launcher030/komp020.webp`) and the KUIPS sheet
`OblivionRemastered/github/design/flow-map-stronghold.html` with the owner's edits of 22:17–22:29. **Stand:** the local feed
`KUMM/.work/launcher030/feed.cmd` (port 8765), `KRINIK_LAUNCHER_SEARCH_ROOTS=D:\Games`, a scratch state dir; snapshot by
`KRINIK_LAUNCHER_SNAPSHOT=<png>;144`; a press by `KRINIK_LAUNCHER_NOACTIVATE=1` and BM_CLICK (Conan `_config/launcher/test/click.ps1`).

| # | Element | Reference | Check | Status |
|---|---|---|---|---|
| L1 | Wallpaper fills the window, 0.2.0 veil | komp020 | snapshot | pass by snapshot 22:26 (snap3) |
| L2 | White logo top-left, pack number under it in WHITE, engraved divider | sheet · owner 22:29 | snapshot | pass by snapshot 22:34 (snap4) |
| L3 | RU · — · × in the ivory plates, no frame around RU | sheet · owner 22:20 | snapshot + press RU, —, × | plates pass by snapshot; presses not walked |
| L4 | «Лаунчер x.y.z» top-right under the window buttons, the RU plate's border | owner 22:17, 22:21 | snapshot | pass by snapshot 22:36 (snap8, `a0cbe64`) |
| L5 | Bottom-left row «О сборке» · «Руководство» · «Отзыв», dark plates, one row | owner 22:17, 22:21 | snapshot + press each | **fail: «О сборке» does not exist** |
| L6 | «О сборке» opens the About window of the sheet (author, links, rights) | sheet stronghold-about | press | **fail: no About window** |
| L7 | «Руководство» active; opens the PDF next to the launcher or in the pack, else the guide on GitHub | owner 22:28 | press, read what opened | active by snapshot (snap4); not pressed — the GitHub address answers only after the guide commit is pushed |
| L8 | «Отзыв» opens the KOMP feedback window (0.2.0), not the Conan aside with «Conan-report» | owner 22:29 | press, read the window | **fail 22:32:** the press (`KUMM/.work/launcher030/press_feedback.ps1`, BM_CLICK) opens «Отзыв о сборке — Krinik Oblivion», but its layout is broken at 300 %: the label covers the ZIP buttons, the list overlaps «Написать письмо» (`feedback_window.webp`). The 0.2.0 host was .NET 10 PerMonitorV2; under the .NET Framework host the `visualScale` 1.30 and the DPI of the dialog need the same handling as the Conan report window (EXP on DPI of the CLR4 helper) |
| L9 | «Играть» bottom-right, ivory | sheet | snapshot + press (OBSE for full, the exe for fixed) | placed by snapshot; press not walked |
| L10 | «Настройки сборки» above «Играть»: variant, language, uninstall | sheet stronghold-settings · owner 22:30 | press | **fail: no settings window; «Удалить сборку» stands in its place** |
| L11 | Update notice: ivory panel with its contour frame, dark text, dark «Обновить сборку» | sheet installed-updates · owner 22:27–22:28 | snapshot + press | look pass by snapshot 22:36 (snap8, `a0cbe64`); press not walked |
| L12 | Approved icon in the title bar and the taskbar | 0.2.0 `Komp.Launcher.ico` · owner 22:29 | look at the taskbar | rebuilt 22:29, not seen |
| L13 | No Conan words anywhere (Conan, ConanSandbox, Krinik Mod Pack, Conan-report) | owner 22:14 | `Select-String` over the strings + every screen | **fail:** the game sign `ConanSandbox` → `OblivionRemastered` (22:33); left: the report strings `report.*` («Conan-report», the aside is no longer opened — remove it), the crash folder `ConanSandbox\Saved\Crashes` (line ~197) — Oblivion's crash folder NOT observed: no `Crashes` under `%LOCALAPPDATA%\OblivionRemastered\Saved`, `Documents\My Games\Oblivion Remastered\Saved` or the game's `OblivionRemastered\Saved` on 2026-12-11; find it by a forced crash on the stand or the game's own reporter config before writing the path |
| L14 | Install screen (fresh game): status plate of the game and «Установить сборку» | sheet stronghold-home | snapshot on a stand without the journal | not walked |
| L15 | Download and install progress on the ivory panel | sheet download-progress, install-progress | run the update from the feed | not walked |
| L16 | Every screen at 100 % and 300 % | HOUSE_RULES 17 | snapshots 96 and 288 dpi | not walked |
| L17 | The language list of 0.2.0 (owner 22:47, his frame): under «RU ⌃», a dark plate #30271f with a thin gold border #c69b57, «Русский» and «English» in Georgia 16 px #ffedc5, the current one marked by a gold bar 3 px on the left (#e4b466) — `round-two.css` `.language-options` | owner 22:47 | press RU, snapshot the open list | to build |
