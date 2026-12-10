# KUMM — Current Status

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
> **2026-12-07 — owner-directed side phase:** prepare a playable Russian Oblivion Remastered base for later modding and a stock benchmark. Install manually with no mod manager; include loaders, script extensions, community patches, and Russian localization. Verify a new game reaches controllable gameplay. Gameplay/UI/visual mods, the performance fix and benchmark runs stay in later phases. Plan 63/64, recon 63, game maps: `games/OblivionRemastered/`.
> A first Shimon archive download was corrupt and failed 7-Zip verification; automatic review blocked deleting that file in the owner's download folder. It is not to be used. A clean copy is being downloaded under a separate name.
>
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

> A concrete checklist so the next session (empty context) can start immediately: which files, which
> commands, what to verify first.

> **NEXT — Krinik Oblivion Mod Pack, epic 65 (2026-12-10).** The [public repository](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack) has its README on main (`c58959c`). Start with [phase 1](plans/66_epic65_phase1_baseline_and_catalog.md):
> reconcile the corrected vanilla recipe, the private 2025/December inventories and [the owner's candidate lists](ideas/28_oblivion_krinik_additional_mod_candidates.md).
> House rule 46 governs every mod in both profiles. [Research 65](researches/65_krinik_oblivion_mod_pack.md) records Conan reuse, voice history and the Git LFS limits.
> **KOMP's selected KUIPS sheet** is `../KrinikOblivionModPack/design/flow-map-stronghold.html`. Nikolai asked to keep only «Слоновая кость» in KUIPS.
> Its launcher 1.0.0 artwork is `KOMP_Wallpaper_1_v1_digitalart_4K_3840x2160`.
> Follow the Conan placement: pack version below the title, launcher version upper right, About lower left, installation controls lower right.
> About opens a dialog with the author's public email and the two full HTTPS GitHub addresses.
> Nikolai chose ImageGen reference 02, Ivory. The first-install action opens the language and fixed-vanilla/full-pack choices. Pack setup appears after installation.
> The region under the heading is empty until a newer release is available. Pack and launcher notices follow Conan's ordering and eligibility.
> The Ivory window controls, close buttons and frames were refinished after close-up review. Use the paired 3× crops and the
> [visual review report](testcases/reports/2026-12-10_komp-kuips-ivory-frame-review.md) before further visual changes.
> [Plan 67](plans/67_epic65_phase1_komp_launcher_development_entry.md) now has a native read-only executable verified at 96 and 288 DPI. Automatic
> discovery reuses Conan's Steam parser; the Windows probe checks a catalog fingerprint and calculates install and removal plans. See the [run report](testcases/reports/2026-12-10_komp-native-readonly.md).
> [Baseline candidates](games/OblivionRemastered/PACK_BASELINE.md) are ready to discuss. Nikolai agreed on game-build detection and chose SynthVoiceRu as the Russian voice default.
> The four generated references are available at `../OblivionRemastered/_references/launcher-ui/komp-imagegen-round/INDEX.md`.
> Eight source screens and the contact sheet live locally at `../OblivionRemastered/_references/launcher-ui/INDEX.md`.
> The wallpaper series uses `KOMP_Wallpaper_<1–4>_v1_<digitalart|ultrasharp>` stems, with 1080p, 2K and 4K exports under `../OblivionRemastered/art/wallpapers/`.
> Read `design/references.md` for the art and asset prompts and the [round-two report](testcases/reports/2026-12-10_komp-kuips-round-two.md) for verification.
>
> **December 8 private installation evidence** — chronicle entry «2026-12-07/08 — Oblivion Remastered…»:
> - The game (owner-local root, see `games/OblivionRemastered/INSTALL_HISTORY.md` + `_ru`): Russian base (MagicLoader 2.9b, OBSE64 0.2.2, UE4SS 3.0.1.a, UORP 1.0.9 + Deluxe + RU, Segnetofaza text, SynthVoiceRu + All Original Voices — owner: «озвучка норм»), OblivionPerfFix 2.0.0, Krinik batches 1–6 (~40 mods). Shortcut → `launch_obse_hidden.vbs` → `obse64_loader.exe`, no console. Every installed file: `_rollback/2026-12-07_phase1/installed_files.txt`; `rollback.ps1` (dry run, `-Apply`).
> - Plugins.txt = the original minus the absent `AltarESPLocal.esp` + 21 plugins + `Bashed Patch, 0.esp` last (rebuilt 02:21, 1.98 MB; merges declined — UORP-RU must stay active for MagicLoader). Wrye Bash 315 portable: `D:/work/ai_sandbox/_tools/wrye-bash-315` (`-o <game root>`; driven by mouse, EXP-0634).
> - Owner verdicts: enemy health bars, third-person camera — OK; Alternative Sprint, Shimon voice, Rebalanced Movement — rejected; DeleteSpells removed 02:23 (OBSE: «incompatible with current version of the game»).
>
> **Carry into the candidate catalog:**
> 1. Verified 02:25 in the owner's launch: UE4SS started `AAA_EOBHookPad` first, then all 10 Lua mods from `mods.txt` (the `enabled.txt` pass alone starts none here); Mainspring: 6 started, 0 failed. Check OBSE `obse64.txt` for NLTagRemover, uncappers and FasterSleepWait.
> 2. Not active yet: Even Longer Arrow Duration (needs a Game Settings Loader, po3 OBSE plugin or UE4SS 833) and Respawning Varla's `SyncMap` ini (needs UE4SS TesSyncMapInjector 1272), both in the June 2025 list. For White Ayleid Ruins 3985 and GreenerGrass 2279, check `_downloads/batch6_qol2`. Account for the Bashed Patch in each plugin change on the stand.
> 3. Resource HUD 5804 stays off (its own check wants the Steam 19115871 exe): `[OWNER]` «мод нужно править, чтобы заработал у нас … но это потом» — a later task on the mod's DLL, never the exe.
> 4. doordom's Quick Loot Ledger (MSPR) is NOT installed (no link found; the owner sends it). Read Books is not wanted. Alchemy UI removed 02:26–02:27 at the owner's word («алхимию отключи»), all its files and rollback lines gone.
> 5. Open: the world-map side-by-side frames (Gold 1C vs Segnetofaza), the colour-grading A/B without ReShade (Lumen Remastered 1129 / Shadows Reworked 1962 / `ShowFlag.ColorGrading 0`), Spell Light Dynamic Shadows 5758, Russian translations per mod (Nexus Translations block), the rest of the June 2025 list (`_downloads/krinik_pack_2025/README.md`; balance mods need a conflict study), KUMM bug 119, the perf-fix author's answers on PR #69 / issue #70. Plan: `plans/63_EPIC_oblivion_russian_base_and_bench.md` (phase 5).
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

KAIF 2.10 stable since 2026-12-05. Claude Code and Codex hook registrations live in `.claude/settings.json` and `.codex/hooks.json`. See the [stable update report](reports/KAIF_UPDATES/KUMM_KAIF_2.10_UPDATE_REPORT.md).
The owner accepted the release's context thresholds on 2026-12-05 at 23:58. The active ladders are in `AGENT_GUIDE.md`. <!-- attribution-ok: verbatim in PROJECT_HISTORY.md, entry 2026-12-05 23:58 -->
Codex detected 18 project registrations with no errors and confirmed a live hook event. The two new `codex-context` registrations for `PreToolUse` and automatic `PreCompact` await review under Codex Settings → Hooks. See the [RC1 field report and follow-ups](https://github.com/MikalaiKryvusha/KAIF/issues/210).
KNOWLEDGE: Defender Controlled Folder Access silently blocked game writes to Documents (EXP-0632, memory) · UE4SS 3.0.1.a starts Lua mods only from mods.txt here, and Wrye Bash is driven by mouse (EXP-0634) · outward reports leak local paths (EXP-0633) · KUMM `update` picks wrong variants (bug 119) and needed a missing-library fix (PROJECT_STRUCTURE map) · AltarESPLocal.esp, MagicLoader output, OBSE log, the bench kit (games/OblivionRemastered maps) · SynthVoiceRu vs Shimon line timing (research 63) · Oblivion is no longer parked (MASTER_PLAN).
