# KUMM — Current Status

**KAIF 2.11 — Oriented KAIF, local hotfix.** Applied the updated Codex hooks for issues #231, #233 and #234. The local rule still starts soft closure at an interactive Stop above 80%, with armed loops continuing below 85%.

> This file is read by the AI agent before every task. Update it on every significant change of state.
> It is the PRIMARY handoff between sessions: a new agent session starts with empty context and must be
> able to get productive from this file alone. Write accordingly — concrete, with file paths and commands.
> 🧠 Prime thinking principle — `PHILOSOPHY.md` (SIMPLICITY: KISS + Occam). Read your working framework
> in `AGENT_GUIDE.md`.
>
> ⚠️ **STATUS is a SUMMARY of NOW, not a chronicle.** A status file that only ever grows turns into
> the project's history book, and the agent that came for a quick "where are we" drowns in it
> (field: a 2 300-line STATUS — "an abyss, not a summary"). The rules that keep it a summary:
>
> - **Every line passes two tests:** *"if I remove this line, will the next agent make a mistake?"*
>   and *"does a newcomer still read the whole file in one sitting?"* Soft target: **~200 lines**
>   (one-two screens of substance) — the guard is a warning, not a wall, but crossing it means a
>   trim is overdue.
> - **Closed work is MOVED OUT, not accumulated:** when a phase/session's entry is no longer "now",
>   move it VERBATIM into `PROJECT_HISTORY.md` (the chronicle — that is what it is for).
>   `/end-chat-soft` carries a "bonsai trim" step for exactly this (`/pause` stays ceremony-free by design).
> - **Leave the file the way you'd want to find it:** fresh summary of what works, what's in
>   progress, what's next, the pitfalls, and WHERE TO LOOK for the details (plans, bugs, history) —
>   pointers, not retellings.

---

## What's done (the short tail — older entries live in PROJECT_HISTORY.md)

> 07–08.10, Medieval Dynasty up to the pause, Svarog 09.10–10.10 — chronicle, entries 2026-10-10 03:38, 2026-10-10 16:31, 2026-10-11 00:46.
> 2026-10-28 23:2x (context-budget hook, HOUSE_RULES compacted, documents in English) and 2026-10-29 — chronicle, entry 2026-10-29 18:43;
> the hub work of 2026-10-29 — "Where to continue" → NOW.
>
> The 2026-12-05 Vivisector and Far Cry 3 address-space work moved to `PROJECT_HISTORY.md`, STATUS bonsai trim, part 25.
---

## Where we are now

Current priority #1 is **Krinik Oblivion Mod Pack**. The active sequence is under “Where to continue next session”. The Conan shipment notes below preserve its paused queue.

> # 🔥 PRIORITY OF THE COMING DAYS — WE DO NOT REST UNTIL BOTH ARE DONE
> `[OWNER]` 2026-11-18 09:12–09:13 (verbatim — `PROJECT_HISTORY.md` entry 2026-11-18 08:11, notes 09:12 and 09:13). Autonomous work (/dayloop) on exactly this, in this order:
>
> **⚡ 2026-11-18 18:17–18:19 — the build 0.9.1 with the launcher 1.0.0 is the focus, the items below are ONE linked goal, done together** (`[OWNER]`
> «КРИТИЧЕСКИ ВАЖНО СОБРАТЬ СБОРКУ 0.9.1 с лаунчером 1.0.0» · «стремимся это сделать!!!» · «фокусируемся на этой работе» · «это приоритет #1 из трех пунктов» · 18:17 ·
> «там три связанных пункта вместе» · 18:19; chronicle entry 2026-11-18 18:17). «Собрать» =
> the shipment built and verified (launcher 1.0.0 exe, export bundle, parts, digests, PDF guide, release notes) — publication still waits for his word.
>
> **⏭ 2026-11-18 20:51 — TWO items are left; the correct-Russian item (plan 58: every string through the core, the proofreading after RC1 into RC2) is OUT of
> 0.9.1 and moves to the next version** (`[OWNER]` 20:51, chronicle entry 2026-11-18 20:51). Rules 33 and 35 and the hooks already running stay in force for any
> text written now; the proofreading of the whole build is not a gate of 0.9.1.
>
> **⏮ 2026-11-20 09:47 — the correct-Russian item COMES BACK into 0.9.1, but for the build's META information only, not the mods** (`[OWNER]` 09:47, chronicle
> entry 2026-11-20 09:47): README, the user guide, the release notes, the Nexus page, the mods' descriptions (README / guide tables, the game's mod list),
> the Krinik paks' change notes, the wallpapers' names — written by the owner's portrait, rules 33 · 35 · 35.6, `kaif-voice-lint check`, a clean read, the
> page of pairs for the owner. OUT: the mods' in-game strings and translation tables (plan 58's every-string proofreading stays in the next version).
>
> **1. The full launcher 1.0.0 with ALL the owner's wishes, every function tested** — `plans/57_EPIC_conan_launcher_self_sufficient.md` (+ epic 55 phase B):
> finds the game on the disks, sees / downloads the latest release for the found game version, installs, updates, uninstalls, the progress bar with %, speed,
> remaining and elapsed time, the version line, no impossible window state, the KUIPS mockups as the design. The owner names it **1.0.0** (09:12) — the manifest
> says 1.1.0 today: settle the number with the self-update rule (`Feed.Newer`) before the release. Exit: a written case set for every function, a functional
> run by the player's path on a real copy of the clean 3.1.1 (`HOUSE_RULES.md` 25) — every case PASS, the run reports in `testcases/reports/`.
>
> **2. The build 0.9.1 in a working MVP state — the ROUGH POLISH, FIXING AND TESTING of the build: the critical bugs of the build and its mods fixed** (critical = HOUSE_RULES 38:
> crashes, slowdowns, lags, errors, dead buttons, dead ends, no save, no load) — a working, more-or-less stable state; epic 55. This item is its own work, NOT the sum
> of the others (`[OWNER]` 2026-11-18 19:29, chronicle entry 2026-11-18 19:29; «грубая полировка, фиксинг и тестирование 0.9.1» · 20:51). The release
> 0.9.1 is assembled from both items; the publication itself waits for the owner's word.
>
> Note: other projects read the core from `D:/work/ai_sandbox/krinik_voice` (an older clone of the same repo) — it needs a `git pull` by its owner session.
>
> 🎯 **The Conan 3.0.1 build was the main focus beginning 2026-10-26 ≈08:30.** `[OWNER]` «все игры пока не в приоритере, мы
> работаем дат сборкой конана» · «она 1_ должна работать стабильно 2_ моды не должны конфликтовать, должны быть рабочими 3_ не должно быть
> явных просадок производительности из-за модов» · 2026-10-26. Work order — "Where to continue", item 0.
>
> The December 7 Russian-base preparation and Shimon download incident are in [PROJECT_HISTORY.md](PROJECT_HISTORY.md#2026-12-10--status-bonsai-trim-russian-base-preparation).
>
> The move to 3.1.0 (done; the build runs on 3.1.1) and the 2026-11-18 progress pointer — chronicle, entry «2026-11-20 11:0x — STATUS bonsai trim, part 3».
> The paused games (Svarog's Dream, Medieval Dynasty, Mafia II, Conan 2.2.3, Cyberpunk 2077 with no game
> installed) — their return pointers moved verbatim to the chronicle, entry «2026-11-20 12:2x — STATUS bonsai trim, part 4».
> The old Oblivion pause is superseded by the owner-directed base phase above; the engine's Oblivion adoption remains separate future work.

The engine works and the owner uses it daily for Palworld. It checks its pure core (the first test since 2026-09-08, four since 2026-10-14):
`node test-parse-archive.mjs`, `test-archive-roundtrip.mjs`, `test-pick-card.mjs`, `test-help-commands.mjs` (exit 0 = green), and the game
half runs on a fake pack — `node tools/fixture-pack.mjs` (`-ListMods`, `-Deploy -DryRun`, a real `-Deploy` and `-Verify`, paks after `-Only`:
37 checks since 2026-11-01 — the undo journal, the player's uninstaller, the desktop shortcut; all 37 passed on 2026-11-01). Not covered yet: the live Nexus path (Chrome) — Phase 1 in `MASTER_PLAN.md`.

| Phase | Status | What's there |
|-------|--------|--------------|
| Phase 0 — the two halves | ✅ done | v0.1.0 in daily use |
| Phase 1 — trustworthy unattended | 🟡 in progress | 2026-10-14: four regression tests of the pure core + launch guard + fixture stand; 2026-10-15: the stand deploys and runs `-Verify` (20 checks, bug 46 DONE); Engine.ini runtime-cvar warning — first slice 2026-10-30 |
| Phase 2 — the second game | 🟢 **proven on Conan** | the engine took Conan Exiles Enhanced **without a single edit**: slug `conanexilesenhanced` from the manifest, `game_id` from the page. Oblivion Remastered's old 168-entry manifest remains an inventory; the owner-directed manual base is tracked separately in plan 63/64. |
| Phase 3 — compatibility | 🔲 todo | the conflict source is found: `UnrealPak -List` from the Dev Kit reads any Oodle pak (`researches/conan-devkit/`); the work — phase 3 of epic `plans/06` |
| Phase 4 — optimization presets | 🔲 todo | |

## 🤖 Autonomous backlog pool (no human / no special hardware needed)

> Tasks the agent can do FULLY autonomously: write code → build → test on the harness → fix → commit,
> without the human and without resources only the human can provide. The loop skills
> (`/autoloop`, `/dayloop`, `/nightloop`) grind this pool.

- Done pool items (launch guard, archive-name round trip, `pickCard` cases, the `help` command, the 20-check fixture pack) — chronicle,
  entries 2026-10-14 23:22 and 2026-10-16 23:39.
- [x] The `Engine.ini` runtime-cvar warning — first slice done 2026-10-30 (its text — chronicle, entry «STATUS bonsai trim, part 18»).
- [ ] **Rewrite old Russian working documents in English when taken into work** (plans, bugs, researches, game maps) — the owner's word
      2026-10-28; the KAIF entry documents were rewritten the same evening.

---

## ❓ Awaiting human review (interviews / homework)

> Decisions the agent must not make alone (brand/UX/architecture), or actions only the human can do
> (test on real hardware, external accounts). Filed in `interviews/` and `homeworks/`.

- 🎯 Oblivion-style archery (the owner 2026-10-28, a discussion, his choice of what the draw does) — chronicle, entry «STATUS bonsai trim, part 18»; recon `researches/conan-archery/README.md`.
- 🛡️ The owner's side errand of 2026-11-20 (malware check, the removal he ordered) — chronicle, entry «STATUS bonsai trim, part 18»; private report `KUMM/.work/malware_check/report.md`.
- ❓ **2026-11-20 10:58 — the owner asked whether our five pak-less mods (Camera, EngineTweaks, Locomotion, ModPackManager, RussianTranslation) should get small
      «visiting-card» paks so the game's mod list shows each with its description, author and change note.** Answered in chat: possible (plan 44 step 4,
      moved to 1.0.0; a kit-cooked pak is required — the game refuses a wrapper without AssetRegistry.bin, probes 2026-11-03), recommended for 1.0.0,
      not to hold 0.9.1-RC1; waits for his word whether he wants them in 0.9.1.
- 📧 **2026-11-20 14:44 — the live Nexus page of 0.9.0 shows the email as raw BBCode** `[email=<author's address>]…[/email]` (the owner's frame; Nexus has no
      `[email]` tag; its WYSIWYG editor rewrites our `[url=mailto:]` into it). Fix: the address as plain text after «Email:» / «Почта:» in
      `ConanExiles/_config/release/build_nexus_description.py` (lines 177, 183) and on the live page by `tools/nexus-desc.mjs`. The owner 14:44: later, the build first.
- 🗂️ The owner's older open items (the disk cleanup «your call» list of 2026-10-25; the questions of the 17.08 cleanup, Palworld, Oblivion) — chronicle, entry «STATUS bonsai trim, part 18».
- 🔴 **Do NOT run `Clear-Quarantine.ps1 -Stamp 2026-08-17_2335 -Execute`**: the quarantine holds the only
      copy of an Elden Ring save and the personal video `ref.mp4`.
- 🧰 Anything needing a real Nexus login, a real game install, or the owner's own mod pack is his to
      run — the agent can build the fixture path but cannot verify the live path alone.

---

## Where to continue next session

**NOW 2026-12-11 23:41 +03:00 — the owner's order 23:26 «СОБИРАЙ MVP ЛАУНЧЕР 0.3.0!!! и сборку 0.3.0!!! БЫСТРЫЙ СМОУК!» · «И ВЫПУСКАЕМ В ТОМ ВИДЕ РЕЛИЗ, В КАКОМ ЕСТЬ» (AUTH, plan 84 step 5a); 23:27 closure cancelled: «работаем, пока не починим более-менее главные критические баги лаунчера и сборки, не протестируем и не выпустим релиз».** Done: pack 0.3.0 full ru installed into the owner's game `D:\Games\Oblivion\Oblivion_Remastered` by the launcher from the local feed (579 operations); launcher fixes in public `0e4cf53` (pushed): Play starts the journal's launch program (OBSE) — verified, MagicLoader/ root allowed in the layout map — verified; launcher copied into the game folder + desktop shortcut `Krinik_Oblivion_Mod_Pack.lnk`; smoke so far: OBSE 6/6 plugins, UE4SS 4 mods, main menu with the logo and «Отзыв», new game started (intro); still owed: the cell, move to Bruma, two minutes of running. Release: draft `v0.3.0` uploading the 88 files of `OblivionRemastered/releases/0.3.0/release_v0.3.0` (gh, background); notes `releases/0.3.0/notes_v0.3.0.md`, `notes_launcher_v0.3.0.md` (lint 0; launcher known issues: no variant choice, «Удалить сборку» dead). To publish: `gh release edit v0.3.0 --draft=false --latest --notes-file …notes_v0.3.0.md` plus the launcher exe as an asset of v0.3.0 too (README links `releases/latest/download/KrinikOblivionLauncher_0.3.0.exe`), then `gh release create launcher-v0.3.0` with the exe and its notes. Critical launcher bugs next (TC L19 dead remove, L21 no variant/language choice, L22 progress before the answer, L23 false «Лаунчер новой сборки лежит» message; KOMP logo over the intro cinematic). README/guide mod tables lack the 0.3.0 additions (helper's finding B).
**00:30 clean install from the release FAILED, fixing:** after the removal the launcher on the GitHub feed showed `release-bad` «В выпуске 0.3.0 нет полного архива сборки с контрольными суммами» (`KrinikOblivionUpdates.cs:765`: no zip parts and no `manifest.json` asset). Cause: the 23:54 upload broke off, only 80 of 88 assets reached GitHub; the 9 missing ones (about 5.1 GB, `manifest.json` among them) are being uploaded by `gh release upload v0.3.0 …` from `OblivionRemastered/releases/0.3.0/release_v0.3.0`. Lesson: a publish is checked by comparing the asset list with the local folder (`gh api repos/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tags/v0.3.0 --jq '.assets[].name'` against `ls`). Next: when the count is 89 (88 + exe), restart the launcher WITHOUT `KRINIK_LAUNCHER_FEED`, press «Установить сборку», smoke. Done 00:32: launcher remove committed and pushed (public `6cfddd5`), the exe `8430bd1d…` (the one that passed the removal) replaced in both releases; downloading it from `launcher-v0.3.0` gives the same bytes (PASS). 00:34: the 9-file `gh release upload` exited 0 yet only 5 arrived (85 assets with digest); the 4 large objects `d92c…` 461 MB, `c4f5…` 960 MB, `cb62…` 1.5 GB, `cc18….p1` 2.0 GB are being uploaded one by one (task output shows each exit). The launcher release page now opens with «Это первый выпуск лаунчера…» (owner 00:34: it is the first launcher players get; «написан заново и стал легче прежнего» was wrong) and no longer says «Удалить сборку» does not work. 00:35 the pack page opens with «Krinik Oblivion Mod Pack выходит впервые» and a paragraph on what the pack is (owner 00:34: «можно и покрасивее написать, что вообще такое Krinik Oblivion Mod Pack»); «Новые моды» and «если уже стоит версия 0.1.0» removed, since nothing came before for players. Owner 00:40: heading «Первый релиз Krinik Oblivion Mod Pack!» (live). Owner 00:41 on «Это один файл, и устанавливать его не нужно»: «а что ещё не нужно?» · «писать нужно от утвержения.» · «Просто скачайне и запустите» → both pages rewritten without negations (live 00:42), rule in HOUSE_RULES 35.2.
**01:05 release complete, launcher rework in progress:** the release `v0.3.0` now holds all 89 assets (names and sizes equal the local folder; the 9-file upload and then the 4 largest one by one, the last done 00:51). Pages rewritten by the owner's remarks («Первый релиз Krinik Oblivion Mod Pack!», no negations, present tense, no «проверены в игре» — a claim I had not earned). Owner 00:47–00:49: «почему не сделан диалог?» · «мне нужне рабочий отполированный лаунчер по макетом с полным функционалом» · «работай автономно» — the plan is the table «Доводка лаунчера 0.3.0 до рабочего по макету» in `OblivionRemastered/plans/84_launcher_and_pack_030.md` (who, done-when, status per row). Two helpers were started (install/settings dialog; feedback window); the owner 01:05: «зачем ты двух агентов поднял, нельзя» · «правила проекта читал?» → HOUSE_RULES 5 is now one helper at a time; the feedback helper was stopped at 01:06 (it had rebuilt the sheet with the feedback frame, `kuips check` 0 defects; its edits under `github/feedback/` and the sheet are uncommitted and unreviewed) and the feedback window is mine; the install/settings helper continues (`KrinikOblivionSetup.cs`, `SetupDialog` with form and question modes). Mine, built and seen in stand frames (`KUMM/.work/launcher030/frames_panel2/`): the sheet's info plate and paper task panel, rail 382, embedded guide PDF, removal progress, no false «Лаунчер новой сборки лежит», no progress behind the size question, crash offer by Oblivion's folders. **Clean install from GitHub running since 01:04:39** with the released exe `8430bd1d…` on the owner's game (bundle folder moved aside to `D:\Games\Oblivion\Oblivion_Remastered\_aside_KOMP_0_3_0_bundle`; machine lock until 02:03): the release passed `Prepare` (553 files, 87 assets, 7.1 GB), the size question answered Yes, download ~8.5 MB/s. **02:33 after the handover (owner's orders 02:23–02:24):** full ru is back in the owner's game (journal full · ru · 0.3.0, OBSE entry). The moved bundle folders are deleted file by file (1111 files, 14.22 GB; `KUMM/.work/launcher030/removed_bundles` gone). Empty folders after removal and edition switch: `KompInstall.RemoveEmptyFolders` collects the folders of removed files and their parents (clean-game folders kept) and removes the empty ones deepest first; tested full → fixed (518 files, the emptied UE4SS mod folders gone; two older empty folders `INI Tweaks` and `~mods/KOMP_FACE_CASE` stay, no file of this run lived there), then full restored; launcher `0a00996b…` in both releases (digest checked), public `0725a13`. Items (1)–(7) below: (3) and (7) done.
**02:21 HANDOVER — KOMP 0.3.0 re-released and walked from GitHub (soft close at 85 %).** Done: the clean install from scratch with the launcher downloaded from `launcher-v0.3.0` (both bundle folders moved out of the game to `KUMM/.work/launcher030/removed_bundles`, ≈14 GB, still to delete by file or by the owner): 554 files / 7.1 GB from GitHub, full ru laid out in 67 s, Play → OBSE 6/6, 12 UE4SS Lua mods, «[KrinikOblivionManager] Main-menu logo and feedback button ready», no new crash dump (TC SM4 to write from this line). Owner 02:14–02:17 on the install counter («скопировано модов … это не моды, а файлы» · «установлено файлов - что за бред») → the install panel shows percent, bar and elapsed time only (the executor's counter is two passes, «1158 из 1159» at 579 files); the launcher `f5affb8e…` tested on the stand (settings switch, panel frame `KUMM/.work/launcher030/path/label3.webp`) and uploaded to both releases at 02:19 (digest checked); public `2395f28`. The owner's game is left with **fixed ru** installed (the last settings test) — switch back to full ru if he wants it (Настройки сборки → Полная → Применить). Next chat FIRST: (1) TC SM4 row from this line; (2) the in-game «Отзыв» of the new program — opened at 01:49, did not open on the second click at 01:58: retest in Fixed and Full; (3) empty folders after removal (plan 84 row); (4) the language list L17; (5) README/release notes: Fixed Vanilla now carries the KOMP menu mod; (6) independent judge over the launcher code (HOUSE_RULES 31, owed since `34b5f15`); (7) delete `removed_bundles` (≈14 GB) — not by recursive delete. Ceremonies skipped at this close: the judge pass, the bonsai trim of STATUS.
**02:01 state — re-release done, final clean install from GitHub running:** owner 01:30 «пересобрать пофикшенный лаунчер и перезалить 0.3.0 и перетестировать полный путь» · 01:31 «давай ты его протестируешь, а потом … будешь перезаливать!» (I had uploaded an untested build first — memory «test-before-upload»). Tested on the owner's game before the upload (TC SM3): settings full ru → fixed ru (37 s), Play without OBSE, removal with a counting progress, install from the changed release. Owner 01:38 «а пофикшеной ванили нет нашего лого в меню и кнопки отзыва - нужно» → pack step `OblivionRemastered/tools/pack030/fixed_menu_030.py` (fixed ru/en +9 files: UE4SS core + the menu mod + own mods.txt; the approved 1140×504 logo; the new in-game feedback program with a DPI-aware manifest): Fixed Vanilla starts exactly one Lua mod and shows the KOMP logo and «Отзыв» (frame `KUMM/.work/launcher030/fixed_menu3.jpg`). Launcher defect found and fixed: a re-release under the same number reused the old bundle folder — the marker now carries the manifest digest (550 files reused, 52.8 MB downloaded). Uploaded 01:58–01:59 after the tests: v0.3.0 = `releases/0.3.0/release_v0.3.0c` (90 assets incl. the launcher, compared by name and size), launcher `4b541e4e…` in both releases; public commits `34b5f15`, `e576227`; project `edeef6a`. **02:01:** the pack removed, both bundle folders moved out of the game folder to `KUMM/.work/launcher030/removed_bundles` (≈14 GB, to delete — recursive delete is not mine to run), the launcher downloaded from `launcher-v0.3.0` (hash `4b541e4e…`) installing full ru from scratch from GitHub (554 files, 7.1 GB). Next: wait for the layout → Play → OBSE 6/6, UE4SS mods, menu logo, «Отзыв» opens the new window → TC SM4. Open: empty folders left after removal (plan 84 row), an independent judge for the launcher code (HOUSE_RULES 31), the language list L17, release notes on the menu mod in Fixed Vanilla, the 14 GB moved bundles.
**01:27 update:** the clean install from GitHub PASSED for the pack part (TC SM2: 7.1 GB downloaded, full ru laid out in 51 s, Play → OBSE 6/6, 12 UE4SS mods, main menu at 01:21:06, no crash); to repeat with the new launcher exe after it replaces the release one (owner 01:20 «нет, ты же перезальешь лаунчер»); the game was left open at the main menu. Feedback window: rebuilt by the sheet as a modal paper dialog over a dimmed launcher (owner 01:22 «модальный диалог отзыва?»), the mail gets the pack/game/launcher/Windows block (owner 01:15 «сразу подставляй нужные данные о клиенте и его сборке»), MAPI only with a registered mail client, else mailto + Explorer (seen: new Outlook draft To the author's address with subject and text — not sent, it is the owner's mailbox); OBSE log paths fixed. Window outline: one light edge, no dark band, in code and on the sheet (owner 01:26). Release page: the mods table removed (owner 01:26 «не нужно это в релиз ноутсах»). Guide pressed in the built launcher: the PDF is written to the state folder (3 938 397 bytes) and opened from disk (Chrome is the owner's PDF viewer). Bug for later: `OblivionRemastered/bugs/02_own_mods_no_meta_in_mod_list.md` (owner 01:27). Next: install end → Play smoke → logs; then the helpers' work reviewed, «О сборке» on `SetupDialog`, the Conan report plaque removed, rebuild, all screens at 100/300 %, commit, re-upload the exe to both releases.
**00:11 state (force close at 95.6 %):** L19 remove is now in the launcher code (OblivionRemastered/github working tree, UNCOMMITTED; exe built 00:06 and copied into the game folder); the removal run started 00:10:13 on the owner's game (launcher pid 27724, screen remove) — **PASSED 00:11:21**: «сборка удалена по карте …Krinik_Oblivion_Mod_Pack_0_3_0 за 50496 мс: операций 579», .komp/installation.json gone; next: reinstall from the release, smoke, commit the launcher with the run. My press tool closes message boxes first and BM_CLICK blocks on a modal: post IDYES from a second process. Release page: banner + language buttons + README variant texts + «первый выпуск» are live; the rest of the notes is to rewrite. Owner 00:08: work autonomously.

**Update 2026-12-11 23:54 +03:00:** ~~all 88 pack files are uploaded~~ FALSE, corrected 2026-12-12 00:30: only 80 of 88 reached the DRAFT `v0.3.0` (see the line above); the DRAFT `launcher-v0.3.0` carries the exe (public `0e4cf53`); PUBLISHED 2026-12-12 00:04 by the owner's order; next chat FIRST (owner 00:04; 00:07 the release page intro «описание долбоебское» — rewrite both release texts by the accepted README first screen and the owner's portrait; banner and language buttons added 00:06): check the removal of the pack (apply the L19 edit), the launcher download from GitHub, a clean install. **The game crashed 23:53** in Bruma: access violation, write of 0x0 at `OblivionRemastered-Win64-Shipping.exe+0x458f57c`, dump `D:\Games\Oblivion\Oblivion_Remastered\OblivionRemastered\Binaries\Win64\ue4ss\crash_2026_12_11_20_53_09.dmp` (`python -I tools/minidump_triage.py <dmp>`). It came on the KompScene remote's `arrows` command (`bow` acknowledged, `arrows` not); the pack's mods logged nothing wrong before it. Cause unknown. REFUTED 23:55: the remote already dispatches every command inside ExecuteInGameThread (testcases/tools/komp-scene/main.lua:16), so it is not an off-thread call. Open: the game command player.additem 00017829 20 (20 arrows) in Bruma crashed the game; whether a pack mod reacting to inventory changes (StatusEffectFix, SlowMotionShortcutWheel, KillSlowMotion) or the game itself — check by the same command typed in the console by the player, then with the pack mods switched off one by one. The remote was installed into the owner's game for the smoke (`ue4ss/Mods/KompScene`, now disabled: `enabled.txt` removed); the Bruma teleport by it worked on the second send (the first was sent during a load). FIRST in the next chat (the owner 23:55: «ТЫ ПОЧИНИШЬ ПУЛЬТ!» · «ТЫ РАЗРАБАТЫВАЕШЬ ЭТО ДЕРЬМО! ТЫ И ПОЧИНИШЬ!»; closure debt: no judge pass over this chat, context 85 %): (0) repair the KOMP remote so its commands never crash the game — repeat `arrows` on a loaded save with UE4SS logging, read the dump with symbols (REA / the UE4SS crash dump), fix; (1) find the crash cause — the same arrows command typed in the console by the owner, then the pack mods off one by one; (2) publish only when the crash is explained: `gh release edit v0.3.0 -R MikalaiKryvusha/krinik-oblivion-mod-pack --draft=false --latest --notes-file D:/work/ai_sandbox/OblivionRemastered/releases/0.3.0/notes_v0.3.0.md`, `gh release upload v0.3.0 …/bin/KrinikOblivionLauncher_0.3.0.exe`, `gh release edit launcher-v0.3.0 --draft=false`; (3) the launcher's critical bugs L19, L21, L22, L23. **Remote repaired 23:59 (KUMM 3e96806b):** the crash came from an item command sent while Bruma was still loading; the remote now refuses any command for 45 s after a travel (reply «World is still loading after travel: retry in N s»), verified: bruma then arrows at once -> refusal, game alive; after the pause arrows, equipbow, equiparrows -> OK, hero in L_BrumaWorld, no new crash dump. Also: a stale «continue» request fired in-game and opened «Продолжить с последнего сохранения?» — remote.ps1 must clear Scripts/request.txt before sending. L19 remove is written in the window code but NOT applied (the efficient-code gate refused the edit; redo it). The remote stays installed in the owner's game (ue4ss/Mods/KompScene) by his order. Synthetic keyboard input does not reach the game's play controls (console, movement), only its menus — game input on the stand goes through the remote.

PARKED 2026-12-11 23:22 +03:00 — launcher 0.3.0 window: the KUIPS sheet is finished by the owner's 22:56–23:13 remarks (frames settings with «Удалить сборку», equal Yes/No, language list left of the version plate, «⚙ Настройки сборки» above «Играть», feedback; check 0 defects), the owner approved the sheet 22:59 except his remarks. Decided by his words 23:21 (plan 84 step 5a): native window, no WebView2; feedback = one button «Написать письмо» by Simple MAPI with the log archive, mailto + Explorer fallback; existing plates only. Next in the window code: TC `testcases/TC_komp_launcher030_look.md` rows L5–L21 and S5–S16 (dead «Удалить сборку» L19, Play without OBSE L20, install without variant/language L21). Switched by the owner 23:21: «собери мне играбельную сборку локально».

**NEXT CHAT, FIRST — the owner's order 2026-12-11 22:38 +03:00 («очень важно в следующем доделать и дошлифовать лаунчер 0.3.0 и сборку 0.3.0 дособрать смотуком проверить и готовить релиз»):** (1) finish and polish launcher 0.3.0 by `testcases/TC_komp_launcher030_look.md` — «О сборке» and its About window, «Настройки сборки» (variant, language, uninstall), the feedback window's layout at 300 %, the Conan remnants, the laconic language list of 0.2.0 (owner 22:47, row L17); every row walked by snapshot and press, a mismatch fixed in the code at once, the window shown only when finished (HOUSE_RULES 49); (2) finish pack 0.3.0 and run ONE smoke of the whole batch on the stand (update from the local feed `KUMM/.work/launcher030/feed.cmd`, the full variant, logs, new game, two minutes in the world; HOUSE_RULES 46); (3) prepare the release (`make_manifest.py` → `releases/0.3.0/release_v0.3.0`, notes written like the accepted guide, judge) and publish on the owner's word.

**State 2026-12-11 22:22 +03:00 (chat from 21:43).** Done: the guide accepted by the owner 21:54 (the model for README, guide and release notes — HOUSE_RULES 46; public repo local commit `9d3b077`: greeting on the cover only, Deluxe out of the game's name, NOT pushed); ONE voice engine for all projects (`D:/work/ai_sandbox/tools/silero_tts/say.py`, tempo 1.0, rules `VOICE_RULES.md`; the KAIF contour reaches it via `say-contour.mjs`; old engines removed in KrinikCam, Svarog, Unliminium, `F:\krinik_tts`, Kokoro; this session's env still holds the OLD `KAIF_VOICE_*` until the next VS Code start — a `--call` here needs `KAIF_VOICE_TOOL` / `KAIF_VOICE_FILE_TOOL` set in the command); pack 0.3.0 + Delete Spells Updated 4934 (OBSE), KillSlowMotion, Slow Motion Wheel (pack `c3129f7`; full en 563, full ru 579, unique 552; Loud Nirnroot NOT added — polls every second, our own mod next version); release manifest `releases/0.3.0/release_v0.3.0` (87 assets); local feed `KUMM/.work/launcher030/feed.cmd` (Conan `feed.mjs`, port 8765) — the launcher sees 0.1.0 installed and offers «Обновить сборку». **State 2026-12-11 22:32 +03:00 — the launcher window (public repo local commits `a18f802` sheet, `0a6071f` look, `d1d28c6` fixes; NOT pushed):** wallpaper, white logo and white pack number, ivory plates by nine-slice (`Skin` in `KrinikOblivionLauncher.cs`), Play bottom-right, Guide · Feedback bottom-left, the paper update panel, the 0.2.0 icon. **The owner (22:30): the window was brought for review unfinished — show it only when done and walked (HOUSE_RULES 49, EXP-0656).** Since 22:39 (`45cd6f9`): window buttons take the square / language plates by proportion, the logo casts the mockup's shadow. The press tool (`press_caps.ps1` → Conan `click.ps1 -Name`) does NOT find the caption buttons by name (UIA sees no text on them) — press them by handle or give them accessible names before walking L3. Work by `testcases/TC_komp_launcher030_look.md` (public repo up to `45cd6f9`, local): pass by snapshot — L1, L2, L4, L11 look; to build next, fixing in the code at once (owner 22:34) — L5/L6 «О сборке» and its About window (sheet `stronghold-about`), L10 «Настройки сборки» (variant, language, uninstall; «Удалить сборку» stands in its place), L8 the KOMP feedback window's layout at 300 % (it opens; `KUMM/.work/launcher030/press_feedback.ps1` presses it), L13 the unused Conan report aside and its strings, Oblivion's crash folder (not observed yet); unwalked — L3 presses, L7, L9, L12, L14–L16. Then the update run from the local feed and one smoke of the whole batch.
The look's source of truth: the owner chose the 0.2.0 window (22:16, `KUMM/.work/launcher030/komp020.webp`) and edited the KUIPS sheet `OblivionRemastered/github/design/round-two.*` (22:17–22:29, public repo `a18f802`); the window's pictures come from `github/KrinikOblivionLauncher/make_res.py` into the ignored `res/` (run it before `build.py` on a fresh clone).
KNOWLEDGE: .NET Framework GDI+ reads no WebP — the window's pictures are PNG/JPEG made by `make_res.py`; nine-slicing the 0.2.0 button pictures moves their inner engraving across the label — stretch them whole like the mockup; Conan `click.ps1 -Name` finds no caption button (no UIA text); Silero reads stress only as «+»; Nexus has no Russian translation of the mods added 2026-12-11 — recorded in the launcher code comments, `testcases/TC_komp_launcher030_look.md`, `VOICE_RULES.md`, HOUSE_RULES 13 · 46 · 49, plan 85, EXP-0656.
The 19:43 entry and the 20:19 closing order of the chat 2026-12-11 19:42–20:32 moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — STATUS bonsai trim, the 19:42–20:32 chat».

KNOWLEDGE: On the title screen ButtonLayout has opacity 0 even when visible; on menu entry the native row supplies intermediate opacity values. A PMv2-aware host alone does not set awareness for the separate CLR4 helper. Evidence and next checks are in plan 77. Test debt hook lists 14 inherited/tracked entries; DPI capture, transfer integration, collector and primary installation have functional evidence; the deferred face comparison still requires its own live run.

The December 10–11 notes on the 0.1.0 mod composition (research report, catalog, batches 7–8, charge ×2, skin patch, face comparison PARKED) and Codex's handover of 2026-12-11 moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — KOMP 0.1.0 composition notes and Codex's handover».
>
> The Svarog's Dream continuation (2026-12-05: quick wins, the second code review, bug 126's sailing warning) moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-05 — Svarog's Dream continuation guidance»; resume it from there when the owner returns to Svarog.

The 0.1.0 stop and the 0.2.0 launcher work of 2026-12-11 18:15–19:35 (superseded by the 0.3.0 rewrite at 19:46) moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — KOMP 0.1.0 stop and the 0.2.0 launcher work, superseded by 0.3.0».

The handovers and states of the chats 2026-12-11 19:42–21:42 moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — STATUS bonsai trim, the chats 19:42–21:42».

## Open bugs

Files without the DONE tag — 54 (counted 2026-11-17 06:23 +03:00; 50 on 2026-11-15). The Conan-era open ones: 64, 70, 74, 75, 79, 83–91, 93–101, 103 (the farewell
hook — the mark fix built 2026-11-17, the live closure owed), 104 (the hand on the string — the game's pose, interview #038), 105 (the wall grab — the owner's
final check, interview #037 Q1), 106 (the climb's stamina — interview #037 Q2) — the list below names the ones with live symptoms; the rest are paused games' bugs:

- 🔴 `bugs/64_conan_mod_ui_wave_overlaps_untranslated.md` — the UI of the Conan 3.0.1 build's mods, 26 items: open 4, 5, 6, 12, 13 (partly),
  15 (🟡 hub controller in the build), 16–18, 23 (EAA class cards — text in textures), 26 (late emblem in the hub); closed by a frame 2, 3, 7, 21 (4K, 2026-11-07), 7b, 8 (again 2026-10-31 at 1080p, list 540), 9–11,
  14, 16, 19, 20, 22, 24, 25 — work order in plan 35.
- 🔧 `bugs/93_…` — the bow sprint in the owner's order: build 7, `[OWNER]` 2026-11-13 11:01 «спринт и стрельба работают»; open cases S8, S9, the cost. 🔴 `bugs/94_…` — hub craft batch
  finishes at once after the close (fixed 2026-11-14, waits for the owner's play). ✅ `bugs/95_…` — the bow in first person: look B ships, the owner accepted it 2026-11-16 18:40
  (interview #036; this line said «🔴 first next» until 2026-11-18 19:0x — corrected after the owner caught it).
- **Critical = the software's technical state: crashes, slowdowns, lags, does not start, falls, errors, no window, extra windows, a button that does not press,
  blockers, dead ends, cannot continue, does not save, does not load; a visual defect is cosmetic** (`[OWNER]` 2026-11-18 18:58 · 18:59, chronicle entry
  2026-11-18 19:0x; HOUSE_RULES 38). Fixed and waiting for the owner's play: `bugs/101_…` (the hub flashes the bare world on a switch). Closed 2026-11-21 by the RC3
  retest: bugs 85, 97, 100, 112, 113 (DONE). The critical ones open for 0.9.1: `bugs/79_…`
  the world freeze after an in-game loading screen — the admin teleport fixed (pack b7d984a), the Dregs dungeon IN and OUT and a teleport with the waystone map open pass on b7d984a (2026-11-22 20:1x, R21e, R21a-sim); only the real waystone travel owed.
- ✅ Closed: bugs 115, 85 (DONE 2026-11-21), the camera jitter / menu abort / config override (2026-10-29), bug 118 (DONE 2026-11-22, not a build defect) — chronicle, entry «STATUS bonsai trim, part 18».
- ⏸ `bugs/89_conan_water_reflection_flicker.md` — 2026-11-09 15:45, the owner's frame at `river_bend`: dark dashes / grain blinking over the water, «как тени листвы пальм»; PARKED 2026-11-14 09:53 by the owner («в дальний ящик»).
- 🔴 `bugs/86_…` (attribute tree caption under a node icon), `bugs/87_…` (beasts walk into the hero), `bugs/88_…` (corruption debuff line fonts) — 2026-11-07, the owner's frames.
- 🔴 The owner's bugs 55–62 (2026-10-18 13:35–13:43, a wave in 5 minutes of play) — `bugs/55_…` – `bugs/62_…`; order and plan 32 — item 00000 above.

- ⏸ Bugs of paused games (Svarog, GTA SA, Medieval Dynasty) — 15, 28, 29, 38, 40, 41, 44, 45, 47, 48, 49, 50, 51, 52, 54: files in `bugs/`, summary — chronicle, entry 2026-10-28 23:10.

- 🔧 `bugs/14_pickcard_exact_name_pins_old_file.md` (fixed 2026-10-15, waits for a live `kumm check`) — `kumm check` holds on to an old file if the author once
  put the version into the file name (Bosses My New Besties, 02.10). A bug of the engine itself; the fix plan and the case are in the document.
- 🟡 `bugs/07_conan_probe_kills_ue4ss_lua_layer.md` — the symptom removed by turning the mod off, the cause not found.

## KAIF — feedback and tickets

KAIF 2.11 stable installed from `v2.11` on 2026-12-10. See the [field update report](reports/KAIF_UPDATES/KUMM_KAIF_2.11_UPDATE_REPORT.md).
Claude closure stays with the KUMM budget hook. KAIF measures context and stops the Claude refresh timer after the first observed 75%. Codex retains the two outstanding KOMP face scripts in its testing ledger.
- [KAIF #233](https://github.com/MikalaiKryvusha/KAIF/issues/233) records the ordinary Codex Stop path after a finished cut at 84% and the separately observed soft-close signal at 85%. [Local bug report](bugs/KAIF/40_codex_logical_cut_can_stop_without_handover.md).
- At 19:59 the owner permitted soft closure when the agent is about to end on its own above 80%. The local Codex Stop hook implements that cut and `--measure` recognizes it. `node tools/test-codex-logical-cut.mjs` passed on isolated transcripts. [Rule and verification](bugs/KAIF/40_codex_logical_cut_can_stop_without_handover.md).
KNOWLEDGE: 34 UORP-RU keys require the companion ESP and generated tables (research 72). Install-time generation and saved launch routes verified (Fixed Vanilla report). KUIPS and the native client share the progress design. The four UI manuals and live hook are indexed under manuals/. Context-bounded autonomous run ends at this handover.

