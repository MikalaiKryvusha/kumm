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
| L18 | «Настройки сборки» window: game folder (read-only + «Обзор…»), pack language, variant cards, «Применить», «Удалить сборку»; no voice choice (the variant sets the voice) | owner 22:30, 0.2.0 `native-preview.js` openSetup | press, change variant and language, apply; press «Удалить сборку» | not built: the sheet first (owner 22:56) |
| L19 | «Удалить сборку» asks one question, «Нет» by default, then removes the pack by the layout map (`KompInstall`, intent remove); the window stays open and shows «Установить сборку» | HOUSE_RULES 26, 0.2.0 `showRemoval` / `showPlan` | press, «Да», hash check against the originals | **fail: the button does nothing** — `Uninstall()` looks for the Conan uninstaller, `BuildInfo.UninstallCmd` is empty |
| L20 | «Играть» starts the launch program of the installed variant from the journal (OBSE loader for full, `OblivionRemastered.exe` for fixed) and closes the launcher | 0.2.0 `InstallTransaction.Play` | press, read the process started | **pass 23:32 on the owner's game** (public `0e4cf53`): launcher log «запуск игры: …obse64_loader.exe», launcher closed, OBSE 6 of 6 plugins loaded, UE4SS started KillSlowMotion, KrinikOblivionManager, SlowMotionShortcutWheel, StatusEffectFix, main menu with the pack logo and «Отзыв» (`KUMM/.work/launcher030/smoke_menu2.jpg`); fixed variant not walked |
| SM1 | Smoke of pack 0.3.0 full ru on the owner's game (HOUSE_RULES 46): new game, world, two minutes | plan 85 header (owner 21:29) | launcher Play → new game → hero «Smoke» → 120 s of W bursts with turns | **pass 23:45**: OBSE 6/6, UE4SS 4 mods started, no crash window, game alive and responding (7.5 GB working set), UE4SS log without new errors, the intro and the cell guards in Russian (`KUMM/.work/launcher30/ng9.jpg`, `ng11.jpg`); not done: Bruma — the console did not open on synthetic input (`coc Bruma` not executed), the run stayed in the starting prison; defects seen: the KOMP logo and «Отзыв» drawn over the intro cinematic, the character creation's key hint shows «None» |
| L22 | The update screen appears only after the player answers «Да» to the size question | owner 23:24 (his frame: «Обновление сборки до 0.3.0 0 % · Проверено 0,0 из 0,0 МБ» behind the open question) | update from the local feed | **fail 23:24** (inherited from Conan `RunJob`: the job screen is entered before `confirm`) |
| L23 | After an update the launcher says nothing false: no «Лаунчер новой сборки лежит в …» (the KOMP pack folder holds no launcher) | 23:31 message box after the update | update from the local feed | **fail 23:31** (Conan `Finished` → `box.update.placed`) |
| L24 | The update installs a catalog with MagicLoader files | 0.2.0 `Planning.cs:373` | update 0.1.0 → 0.3.0 from the local feed | **pass 23:30** after the fix in `0e4cf53`: full ru, 579 operations, 25 s; before it — «Каталог содержит путь за пределами файлов сборки: MagicLoader/hostfxr.dll» (23:26) |
| L21 | «Установить сборку» first opens «Установка сборки» (folder, language, variant) and installs the chosen variant and language | sheet stronghold-install, 0.2.0 openSetup | press on a clean copy | **fail by code reading:** the install starts at once with «full» and the window language (`BuildUpdate.Target` is never set) |
| L17 | The language list of 0.2.0 (owner 22:47, his frame): under «RU ⌃», a dark plate #30271f with a thin gold border #c69b57, «Русский» and «English» in Georgia 16 px #ffedc5, the current one marked by a gold bar 3 px on the left (#e4b466) — `round-two.css` `.language-options` | owner 22:47 | press RU, snapshot the open list | to build |

## Nikolai's requirements and remarks for the sheet

The owner's order at 22:56: the KUIPS sheet «Имперская застава» is finished by these requirements and remarks, shown to him for approval, and only then
the window is rebuilt by the sheet and the 0.2.0 look (HOUSE_RULES 49, second paragraph). Verbatim words live in OblivionRemastered plan 84, step 5a.

| # | Requirement or remark | Source | On the sheet |
|---|---|---|---|
| S1 | The look is the 0.2.0 window: wallpaper, white logo, white pack number, ivory plates | owner 22:16 («вот это красиво»), 22:29 | open |
| S2 | Bottom-left row «О сборке» · «Руководство» · «Отзыв» | owner 22:17, 22:21 | present |
| S3 | «Лаунчер x.y.z» top-right under the window buttons | owner 22:17 | present |
| S4 | «Играть» bottom-right | owner 20:51–20:52 | present |
| S5 | «⚙ Настройки сборки» above «Играть» on the installed screen, as in the 0.2.0 window | owner 22:16, 22:30 | only in the variant frame «Как в Conan»; the installed screen still shows the old status block |
| S6 | «Настройки сборки»: variant, language, «Удалить сборку» | owner 22:30 | open: the frame shows a voice choice and no removal |
| S7 | Update notice: ivory panel with its contour frame, dark text, dark «Обновить сборку» | owner 22:27–22:28 | present |
| S8 | The language list under «RU»: the same plate picture as «RU» and the window buttons, opened under «RU» to the left, its right edge short of the «Лаунчер x.y.z» plate; the version plate is never covered and never hidden | owner 22:47; 23:11 «плохо!» (flat list over the version plate) · 23:12 «перекрыло плашку версии!» · «НЕ ПРЯТАТЬ ПЛАШКУ ВЕРСИИ» · «двигать выпадайку левее» | on the sheet 23:13 (frame stronghold-language) |
| S9 | «Отзыв» opens the KOMP feedback window | owner 22:29 | open: no frame |
| S10 | Installation and About dialogs on aged paper; a variant title fits one line; the short copy describes the experience | HOUSE_RULES 49 (owner 2026-12-10 23:06–23:09) | present |
| S11 | Each available update on its own plate, object and version in plain Russian, its own action | HOUSE_RULES 49 | present |
| S12 | No Conan words anywhere | owner 22:14 | check the frames' captions and notes |
| S13 | The variant explorations already decided (two buttons side by side, Play with a gear) leave the sheet: the chosen layout is S5 | owner 22:16 (the 0.2.0 window chosen), 22:59 «другие убирай» | open |
| S14 | Every dropdown of the sheet and the launcher has the same chevron, the drawn chevron of «Язык сборки»; the browser's own select arrow appears nowhere | owner 22:59 «что с шевронами» (his frame: «Язык сборки» with the drawn chevron, «Озвучка» with the browser arrow) | open |
| S16 | The feedback program is drawn on the sheet in the paper style (note, «Собрать журналы», file list with preview, «Сохранить ZIP…», «Показать ZIP», «Написать письмо», «GitHub Issues»), then the real window is fixed by it (no overlap at 300 %) and wears our icon `Komp.Launcher.ico` | owner 23:00 «можешь в макет добавить вид подпрограммы отзыва» · «только починить его нужно» · 23:01 «и иконку нашу поставить» | on the sheet 23:04 (frames stronghold-feedback, stronghold-feedback-logs); **owner 23:05 on the frame «Журналы собраны»: «да, вот это красиво»**; the real window — to build by it. Owner 23:06: the field's label is general (a player may write something good too), not «что произошло и как это повторить» → «Напишите отзыв, поделитесь идеями или сообщите об ошибке.» (the accepted README's words). Owner 23:07 «кнопки вразнабой, непонятно, как ими пользоваться» · «нужно сильно упростить» · «чтобы отзыв написать - 5 кнопок - НОНСЕНС!!!» → one field and one button (frame stronghold-feedback-sent); 23:09 «сначала со мной согласуй, поясни. как работает - если я одобрю, тогда только переносить будешь»; 23:10 «архив на рабочем столе. а зачем тогда эта форма и кнопка отправить отзыв?» · «всё нужно самому собирать из разных мест?» · «задохуя действий для игрока»: the player must not assemble anything; a real «Отправить» needs a delivery channel — the owner's choice, nothing is transferred to the window before his approval |
| S15 | «⚙ Настройки сборки» is a narrow dark plate centred above «Играть» with a clear gap, as in his 0.2.0 frame | owner 22:58 (frame of the 0.2.0 window) | open |
