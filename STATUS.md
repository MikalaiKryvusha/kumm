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

**Texts, state 2026-12-11 20:31 +03:00.** README of KOMP published on the owner's word (20:28): public `91a8bf3` (it also carried the launcher's local commits), `0fdc382` (five-mod dusk paragraph removed, 20:29), `c8c5527` (Fixed Vanilla: higher FPS, far fewer lags and freezes by a deep engine rework — his wording), `4e04865` (thanks to the OblivionPerfFix authors and all mod authors, 20:30); each read back on GitHub. Open for the owner: «Что даёт полная сборка» (six themes) — keep, cut or one whole description; three mods with caveats (Quickbar, Bow Undraw, Resource HUD). The «Скачать» button 404s until `launcher-v0.3.0` exists. **Guide:** the helper rewrote `github/docs/guide/chapters.json`, `mods.json`, `render.cjs` → ONE bilingual PDF `docs/guide/Krinik_Oblivion_Mod_Pack_0.3.0_guide.pdf` (28 pages, title links «Русский» → p.2, «English» → p.16, catalog tables p.11/p.24, lint 0), new images in `docs/guide/img/`; NOT committed; opened for the owner at 20:31 (whether it showed on his screen is not confirmed). Owed before committing the guide: walk the claims §10–§11 bans one by one against the PDF (EXP-0653), the clean-instance read §7B for README and guide, the helper's gaps (launcher frames are KUIPS mockups, button labels to check against the final EXE, KrinikOblivionManager is row 1 in README but prose in the guide). The owner's order: close this chat at 85 %; both helpers have finished.

**2026-12-11 20:19 +03:00 — the owner's closing order for this chat:** at 85 % context pause, wait for the two helpers (README; guide), then close the chat; continue in a new one. **Disk D: — the owner asked where ~140 GB went (230 → 90 GB free).** Measured 20:19: `KUMM\.work` holds 75.6 GB of Codex's 0.1.0 intermediates made today before this chat (`komp-publish-010` 45.3 GB 16:30, `komp-real-010` 13.6 GB 10:46, `komp-full-010` 6.2 GB 12:50, `komp-native` 2.6 GB 17:50, `komp_catalog` 1.8 GB and small ones); `OblivionRemastered` 28.4 GB (its `_work` and `releases/0.1.0`, the 0.3.0 builder's source). ~36 GB not located yet (the whole-disk scan of big recent files did not finish). **Cleanup done 20:21–20:22 on the owner's word «удаляй мусор временный» (HOUSE_RULES 15):** removed `komp-publish-010`, `komp-full-010`, `komp-native`, `komp-public-final`, `komp-single`, `komp-kuips-display` (59.5 GB) and the data folders and big files of `komp-real-010` after a hash audit against the 0.1.0 release (`KUMM/.work/tmp/work_audit.py`); kept in `komp-real-010` (154 MB): Codex's small build scripts and `stand-original-binaries/` (`OblivionRemastered-Win64-Shipping.exe` sha256 `b7be7e6e…` ≠ the stand's `bb14a12b…`, with `steam_api64.dll` — likely the stand's original binaries, maybe the only copy); kept `komp_catalog` (face-comparison debt). D: free 90 → 151 GB. Still owed: find the rest of the owner's «было 230» (≈ 79 GB; the builder's new 6.7 GB included). Note: `rm-tree.mjs` takes folders only — single files go by `rm -f` per name.

Launcher 0.3.0 (OblivionRemastered plan 84), state 2026-12-11 20:16 +03:00: steps 1, 2 (compiles), 3 (partly: found the stand copy, fingerprint, journal), 7/9 code (Conan's per-file assembly + the layout-map executor instead of install.ps1; builds 272 KB) — public repo LOCAL commits `6c46e9a`, `2b5eaf2`, `0e3903c`, `87515ab`. **Next, in order:** step 17 — the 0.3.0 pack builder `tools/pack030/build_pack.py` (full design in plan 84 step 17: rebuild the 0.1.0 folder from its manifest, every variant file into `payload/<sha256>`, the 16 files out of author archives at build time, MagicLoader cooking for fixed-ru/full-ru/full-en, new catalog 0.3.0, Conan's `make_manifest.py`, release mark `krinik-game: 1.512.105.0 sha256:bb14a12b…`); then step 18 — install each variant from a local feed on `D:\Games\Oblivion`; then 5 (window by the 0.2.0 look + the clean logo with its shadow) and 6 (install dialog). The owner (20:14): the launcher must not stand still while the texts are written. Parked for the owner's order of 20:07–20:08: README fully rewritten in simple, clean, native Russian with advertising/marketing language (not a technical list), and the user guide fully rewritten in simple, clear Russian — OblivionRemastered plan 82, taken now.

**2026-12-11 19:43 +03:00 — the owner opened a new Claude chat with `resume`; at 19:42 he described the third evening without a release, and at 19:43 asked to DISCUSS (no work ordered): why he is depressed by the process, where we are, how to get to where he is happy.** His stated aim (19:42): quickly assemble the first MVP of the Oblivion pack from the recorded Conan experience, publish it on GitHub, get first players' feedback, and start playing himself — launcher, pack, README, user manual and release notes in plain native Russian and English. Observed 19:43: the GitHub repo `krinik-oblivion-mod-pack` has NO releases and NO tags (the owner deleted both 0.1.0 releases and their tags himself — his word in chat at 19:47; plan 83's deletion step is done); `origin/main` is still `a987357`; the public repo commits `31d7981`…`18549a4` are local.
**2026-12-11 19:47 +03:00 — owner's decision (19:46): the KOMP launcher is REWRITTEN on the Conan launcher's base so the EXE weighs like Conan's (native .NET Framework 4.x via csc, 5.7 MB; KOMP 0.2.0 is .NET 10 self-contained + WebView2, 124 MB), and it LOOKS like the existing KOMP window (Ivory).** This supersedes the 19:31–19:32 "keep the KOMP base" rule (epic 78 §3 first row, §2 item 7). The MVP-boundary question of 19:44 is still unanswered. **19:48 — the rewritten launcher is version 0.3.0 and the per-file pack for it is 0.3.0** (supersedes 0.2.0; epic 78 §3). 19:51: download, update AND first install go per file by Conan's code (`KrinikConanDelta.cs`); the release carries the pack's own files, never the authors' multi-GB archives. **The work plan is [OblivionRemastered plan 84](../OblivionRemastered/plans/84_launcher_and_pack_030.md)** (20 steps, each with its Conan reference, player action, expected result, status); new code lives in `OblivionRemastered/github/KrinikOblivionLauncher/` (`python -I -X utf8 build.py`), step 1 passed 19:51; public repo local commit `6c46e9a` (Conan code copy + layout-map executor `KrinikOblivionInstall.cs`, compiles, functional run waits for the 0.3.0 pack). Owner 19:56: the pack and every update ship a layout map (`catalog.json`) the launcher only executes; 19:58–19:59: KUIPS is approximate — repeat the 0.2.0 look, correct the KUIPS sheet to it (step 4а: sheet re-shot 20:01 with 0.3.0 sample versions, 11 screens; `round-two.js` edit uncommitted). 20:01–20:04: one clean white logo — `OblivionRemastered/art/logos/KOMP_Logo_White_v1.png` (step 4б, EXP-0652), in-game `github/mods/KrinikOblivionManager/logo.png` 1140×504, uncommitted; shown to the owner in ImageGlass 20:04; open question to him: vector (potrace) now or after the launcher.

**Krinik Oblivion Mod Pack 0.1.0, остановка 11 декабря 2026 года по указанию владельца.** [Сводка претензий Криника и состояние на остановке](<../OblivionRemastered/Претензии владельца к состоянию проекта 0.1.0 на 18-00 11.12.2026.md>). Рабочая папка — D:\work\ai_sandbox\OblivionRemastered. OblivionUI включён в Full. Пофайловая поставка с артами собрана локально, обе редакции проверены на стенде. Публичный перевыпуск 0.1.0 и единый двуязычный PDF остаются открытыми. Исходники руководства изменены, готовность PDF не заявлена. Хук тестирования показывает 14 позиций. KNOWLEDGE: окончательные указания владельца и результаты записаны в сводке, плане и тест-кейсах проекта.

**2026-12-11 18:15 +03:00 — the owner resumed the work in a Claude chat with the claims document as the brief; at 18:17 he switched to a discussion ("обсуждаем") of why the previous executor failed.** No code changed yet. State observed at 18:20: 22 modified, uncommitted files in `OblivionRemastered/github` (last commit `a987357`); `plans/`, `testcases/` and the claims document in `OblivionRemastered` are outside git; on GitHub the launcher release `launcher-v0.1.0` is Latest (the old EXE with the owner's remarks) and `v0.1.0` of the pack is a Draft. **18:29 — the owner's order: fix everything and ship the fixed launcher and pack as 0.2.0 after multi-stage independent review; delete the 0.1.0 releases from GitHub; «работай автономно».** The plan is [epic 78](../OblivionRemastered/plans/78_EPIC_komp_010_recovery.md) in the private repo `OblivionRemastered` (branch `master`, pushed `757b57e`): research 78 (damage inventory), phases 0–4 (plans 79–83), [70 cases](../OblivionRemastered/testcases/TC_komp_010_recovery.md). Plan numbers 78–83 are taken by OblivionRemastered; KUMM plans continue from 84. Every earlier KOMP result is reopened (owner 18:25). Phase 0 closed 18:51: `_work` 43 → 13 GB on the owner's permission, stand snapshot, [parity table](../OblivionRemastered/testcases/conan_parity_inventory.md) 63 rows (19 yes · 29 partial · 13 no · 2 unclear), baseline: both 0.1.0 launchers stop at «Сборка ещё не опубликована». Phase 1 (plan 80) in progress under autonomous `/dayloop`: L26 done — `KOMP_DEV_FEED` loopback feed in normal mode (public repo commits stay LOCAL until the texts are accepted in phase 3; private repo pushed). Batch 1 done 18:58 (public `dab4f69`, local): window drag (L8 passed with a control run), minimize always, close during search, Play closes the launcher, own error dialog. Found [bug 01](../OblivionRemastered/bugs/01_launcher_older_install_dead_end.md) (S1): a journal of another pack version → «incomplete» → main button disabled, every 0.1.0 player stuck after 0.2.0 — fix first in batch 2, verify with case P9. Built `testcases/tools/komp_real_feed.cjs` (GitHub-shaped loopback feed serving the REAL objects, Range 206/416, request log, corrupt/cut faults; config `_work/feed/v010.json`); with `KOMP_DEV_FEED=http://127.0.0.1:47930/repos/MikalaiKryvusha/krinik-oblivion-mod-pack/releases` the normal launcher sees it. Releases need TWO tags (`launcher-vX.Y.Z` + `vX.Y.Z`, `ReleaseFeed.cs:24-81`); Latest goes explicitly to the launcher release. **FIRST TASK OF THE NEXT SESSION (owner 19:31, epic 78 §2 item 7): bring the launcher to the Conan launcher's functionality and behaviour.** Then 19:31–19:32 (adapt, do not port; nothing from scratch; the base stays and what exists is fixed): the KOMP launcher base STAYS; it is fixed to repeat the Conan launcher — for every function take Conan's solution from its code (`ConanExiles/_config/launcher/KrinikConan*.cs`, lines from the parity table) and adapt it into the KOMP code; nothing invented, nothing from scratch, no new base. KOMP keeps only what Conan lacks (Fixed/Full, pack language, OBSE launch, `.komp/` journal, per-file delivery, the Ivory look). Work row by row of `OblivionRemastered/testcases/conan_parity_inventory.md`: row → Conan code → adaptation → check on the real game. No question to the owner about anything Conan already does. Latest local fix 19:31: the number under the logo is the installed version (`18549a4`, stand check «Установленная сборка 0.1.0»).
**Done in the chat of 2026-12-11 18:15–19:35 (Claude):** epic 78 with research (damage inventory), plans 79–83, 77 cases, the Conan parity table (63 rows); phase 0 closed (Codex's state frozen in git, `_work` 43 → 13 GB, stand snapshot, baseline report); phase 1 started: loopback developer feed `KOMP_DEV_FEED` (L26), real-object feed stand `komp_real_feed.cjs`, window drag and no maximize (L8), minimize while busy, Play closes the launcher (L31), own error dialog, installed pack recognised from the feed and from the journal in the game folder (bug 01), plan window replaced by one question, page errors traced to the launcher log, version 0.2.0 (L1), the number under the logo is the installed version. Public repo commits `31d7981`…`18549a4` are local. Phase-1 judge rounds are NOT done yet — owed before the first push of the public repo.
KNOWLEDGE: the stand tools of the previous executor used synthetic games (EXP-0648); stand mode cannot install into the real game, the developer feed can (plan 79/80); KOMP updates were planned from a cache-only catalog — now from the journal in the game folder like Conan (bug 01); grep-absence claims need named constants (EXP-0647); the Conan reference decides, read it first (EXP-0649/0650, epic 78 §2 items 6–7); the owner's words go into documents as substance only (memory `substance-not-swearing-in-docs`).
**Handover 19:22 — earlier points.** Rule from the owner 19:21 (epic 78 §2 item 6): every launcher function and every defect — read Conan's code first, then bring KOMP to the same design; invent nothing. Public repo commits are LOCAL (`31d7981`…`d31f0ed`; the stand EXE is `ec8a8b2a`: double-click no longer maximizes, L8), pushed only after the texts are accepted. Next, in order: (1) bug 01 part 2 — the update path from an earlier install opens on batch 8 (`b834cd37`; page errors and main-button presses now go to `KOMP-logs/launcher.log`); the update itself runs in phase 2 case P9; check that the label now names the new version; (2) see the one-question removal dialog on screen; (3) decisions per partial/no row of `OblivionRemastered/testcases/conan_parity_inventory.md`, each by reading Conan first; (4) version 0.2.0 done 19:25 (public `696c07b`, L1 partly passed); the stand `D:\Games\Oblivion` now holds the game and `KrinikOblivion_0.2.0.exe` (dev build `b78b5348`), the desktop shortcut «Krinik Oblivion» starts it (checked 19:27), Codex's 0.1.0 EXE moved to `OblivionRemastered/_work/stand-previous/`; (5) phase-1 judge rounds before any push. Earlier, 19:16: bug 01 part 1 (recognise an install from the feed, public `1e0f9f5`) passed on the real game; L31 Play closes the launcher passed (`komp_play_probe.ps1`); part 2 (status `outdated` with removal, never a dead end) + the plan window removed in favour of Conan's one question (owner 19:13–19:16: the Conan reference decides, do not ask — memory `reference-decides-dont-ask`) + a «checking files» indicator for every plan are coded, built as `_work/phase1-batch5` (`94e6b136`), under test with `testcases/tools/komp_outdated_diag.ps1` (moves `%LOCALAPPDATA%\KOMP\Releases` aside and restores it; a plan hashes ≈ 6 GB, wait ≥ 90 s). Then: a decision per partial/no row of the parity table, then the code batch from the most dangerous rows (55 incomplete-install dead end, 6/10 window locked while busy, 5 drag, 57 self-update breaks the shortcut, 38 no size question, 30 protected copy, 56 Play keeps the launcher, 62 raw .NET error).

KNOWLEDGE: On the title screen ButtonLayout has opacity 0 even when visible; on menu entry the native row supplies intermediate opacity values. A PMv2-aware host alone does not set awareness for the separate CLR4 helper. Evidence and next checks are in plan 77. Test debt hook lists 14 inherited/tracked entries; DPI capture, transfer integration, collector and primary installation have functional evidence; the deferred face comparison still requires its own live run.

> The [Russian mod research report](reports/komp_mod_research_2026_12_10_ru.md) covers the earlier pack, all 49 owner suggestions, compatibility and 17 new candidates. The review window was opened 2026-12-10 16:36 +03:00. [Catalog](games/OblivionRemastered/PACK_CANDIDATES.md) has 179 unique Nexus IDs, exact refresh selections and December observations.
> 1. All 14 KOMP interview responses were recorded. [Applied decisions](games/OblivionRemastered/PACK_CANDIDATES.md#applied-owner-decisions-and-outstanding-comparisons) direct the work. The owner requested visual map and face comparisons, a loot feature matrix and a direct overview of living-world mods. The [approved 0.1.0 inventory](games/OblivionRemastered/PACK_BASELINE.md#approved-inventory-for-010) carries the current Russian and English profile choices.
>    **PARKED — face comparison.** [Cases](testcases/TC_oblivion_face_mod_comparison.md) · [partial run](testcases/reports/2026-12-10_komp_face_comparison_partial.md). Continue in the owner's primary Windows account and existing partial build. Three exact archives are extracted. The single real frame is a calibration and the live matrix and mod switching still need to run. The temporary Windows account was removed, and the original game was closed gracefully with the machine lock released. The C: stand was dismantled on 11 December. All 377 game files matched the primary installation by SHA-256 and were removed. The final 239-byte Plugins.txt and directory skeleton remain after automatic approval review blocked removal.
>    **Selected skin and faces.** The Realistic body-only patch and unchanged Young face container are installed in `~mods/KOMP_SKIN_PATCH`. The startup reached the main menu with both data files in use. The owner deferred the editor and will review changes in larger batches. Add compatible agreed mods from idea 28, including High Quality Underwear 1433. Discuss concrete effects and conflicts in chat. [Run report](testcases/reports/2026-12-10_komp_skin_patch.md) · [Current intake](plans/66_epic65_phase1_baseline_and_catalog.md#skin-and-face-compatibility-patch).
>    **Batch 7.** Nine additions are installed: underwear 1433, chains 5850, eyes 108, Dunmer head 673, confirm with E 1206, reduced leaning 2570, timescale 10 (258), No Hit Marker 18 and On Level Up rewards 567. The final set reached the title screen, both added plugins appeared in the runtime load order and the game closed. Fix Persistent Character Glow 3987 was already present and loaded. The slowdown pair still needs compatibility work. Ultra Plus, Goblin Wars and the male body replacer have archive assessments. [Batch evidence and conflicts](testcases/reports/2026-12-10_komp_batch7.md).
>    **Batch 8.** Installed Iron, Imperial Body 8K, Khajiit, Leather and Ebony texture packs, Climates Revised, Magic Skill Leveling Fixed with the Uncapper config and SLXPCI 4.0.0. The game reached the Russian main menu and the three plugins and magic Lua mod loaded. Leveling beyond 100 awaits the gameplay tests. Archive inspection confirms a shared Imperial Body 8K and Milk Drinkers normal map. The visual choice awaits an in-game comparison with the same mesh and lighting. Unchained high/max is a separate comparison. [Batch evidence](testcases/reports/2026-12-10_komp_batch8.md).
>    **Charge ×2.** `KOMP_ChargeX2.esp` doubles the currently effective charge, changing 998 out of 999 covered weapons without replacing UORP's other fields. MSPR read it after Bashed Patch at startup. [Run report](testcases/reports/2026-12-10_komp_charge_x2.md). [72 individual mod notes](ideas/oblivion/README.md) track owner proposals, conflicts, integration and defects. Physical Material Swapper and Wider Single Beds are selected for compatibility checks. The Fur Armor meshes are a distinct candidate for the HD textures.
>    **End-of-session state.** The game is closed and the machine lock is free. Codex test debt carries `.work/komp_catalog/face_variant.ps1`: run only the required control or selected variants during the deferred in-game appearance comparison. Use the same character mesh, pose, lighting and camera for each competing asset. The local context overrides in `.kaif/kaif.json` and the owner's untracked Svarog screenshot remain in the working copy.
>    [Distribution evidence](games/OblivionRemastered/PACK_DISTRIBUTION.md) lists acquisition constraints. Nikolai decides on each mod under house rule 46.
> 2. Run `dotnet build launcher/Komp.Launcher.csproj` in the KOMP checkout and `node testcases/tools/komp-native-stand.cjs` from KUMM for the synthetic path. For real installation and removal tests, use the primary game under house rule 47. The old D: game stand has been dismantled. The complete input archives remain in `.work/komp-real-010/offline-final/payload`, and the deliverable offline ZIP remains in `.work/komp-real-010/fixed-candidate`. Restore or remove through the launcher's journal. Source directories and game saves were never part of the deliverable.
>
> KOMP's sole KUIPS sheet is `../KrinikOblivionModPack/design/flow-map-stronghold.html` («Слоновая кость»). The approved launcher artwork is
> `KOMP_Wallpaper_1_v1_digitalart_4K_3840x2160`. Preserve the Conan-style notification area and close-up review. SynthVoiceRu is the Russian voice default.
> The voice catalog for 0.1.0 uses the authors' source pages. Hosting permissions and the second voice choice remain open. Local artwork exports and reference sources are indexed in the chronicle below.
>
> The previous handover and the open December observations moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-10 — KOMP launcher design and read-only Windows probe».
>
> The Svarog's Dream continuation (2026-12-05: quick wins, the second code review, bug 126's sailing warning) moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-05 — Svarog's Dream continuation guidance»; resume it from there when the owner returns to Svarog.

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

Handover 2026-12-11. The context-bounded run has ended. The compact public archive contains the unchanged AFK base archives and PerfFix with its notice. The 5.66 GB complete offline ZIP is local and is not the delivery form. Correction 2026-12-11: the owner rejected the release condition about checking third-party sources (claims document §3); every delivery file lives in the project's GitHub Releases and the launcher downloads it per file. The player runs verified per-profile launch settings, and ordinary mod switches are out of MVP. A stale background game process was closed only after the owner corrected his answer and explicitly allowed closing it. The isolated test has separate saves. Historic ledger entries for face_variant.ps1 (deferred appearance) and helper modules remain; helper integration evidence is in the Fixed Vanilla report. <!-- attribution-ok: the owner's rejection is verbatim in the claims document §3, OblivionRemastered commit aa33e82 -->
