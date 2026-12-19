# KUMM — Current Status

**19 December 2026 21:11 · [OWNER] Hotfix 0.4.1 next.** Branch 0.4.1 from v0.4.0 in both Oblivion repositories; release the recent work as hotfix 0.4.1 ([plan 139](../OblivionRemastered/plans/139_EPIC_komp050.md#хотфикс-041--решение-19-декабря-2111)). Next chat, in order: fix the «Облики» editor ([bug 199](bugs/199_komp_character_import.md), section «Состояние на 21:10»), a quick FPS counter mod (0.5 s average, number only, right-aligned with a margin), spell light and hair shadows on the face only if quick.

**19 December 2026 20:59 · Hero import works, E key in final test ([bug 199](bugs/199_komp_character_import.md), section «Состояние на 20:59»).** Import no longer hangs (synchronous `LoadAsset` inside the click hook was the cause, now a later game-thread pass), switches race and sex through the editor's own handlers, opens «Обзор». E turns pages through a keyboard layer while the editor is open. Owner's 0.5.0 requests recorded in plan 139: FPS counter averaged over 0.5 s, hair shadows on the face, spell light.

**19 December 2026 20:08 · [OWNER] Hero import fix in progress ([bug 199](bugs/199_komp_character_import.md)).** Import in «Облики» refuses a file of another race or sex (reproduced). The fix: call the editor's own race and sex selection under the hood, then apply the face; after import open «Раса», after export stay on «Облики». View model setters crash the game when called from Lua. The bug holds the next step, probes and save backup. Accurate Reflections rejected by the owner; the ×8 water defect comes from the sixth global distance field clipmap ([mod report](../OblivionRemastered/researches/92_mod_report.md)). 0.5.0 so far: one-second kill slowdown, main-menu logo, LTSharpe 2.0.2 ([plan 139](../OblivionRemastered/plans/139_EPIC_komp050.md)).

**19 December 2026 19:30 · [OWNER] One-second kill slowdown.** The owner's Full RU 0.4.0-rc1 now carries Kill Slow Motion at one second, installed from the 0.5.0 step [kill_slow_motion.py](../OblivionRemastered/tools/pack050/kill_slow_motion.py), so the owner and 0.5.0 get the same file. Launcher shows «Играть», all 674 receipt files match ([report](testcases/reports/2026-12-19_komp_kill050_install.md)). The 0.5.0 builder does not exist yet; it must call this step for both Full languages ([plan 139](../OblivionRemastered/plans/139_EPIC_komp050.md)). [OWNER] 19:32: every fix and improvement made now belongs to 0.5.0; anything installed into the owner's build must also land in the 0.5.0 contents, and the published 0.4.0 stays unchanged.

**19 December 2026 16:30 · [OWNER] Logo, launcher and disk.** The desktop launcher 0.4.0 opens with «Играть» on Full RU 0.4.0-rc1 + LTSharpe 2.0.2; that install has 31 more files than the published 0.4.0 Full RU ([map](games/OblivionRemastered/GAME_STRUCTURE_EXTERNAL_MAP.md)). The owner keeps it as it is; only the [new main-menu logo behaviour](testcases/reports/2026-12-19_komp_logo050.md) was added (logo on «Нажмите любую кнопку», version and «Отзыв» with the buttons); KUIPS sheet still owed. Drive D cleaned from 39.9 to 171.6 GiB free ([revision](../../../REVISIONS/РЕВИЗИЯ_D_2026-12-19.md) in `D:\REVISIONS`); new [HOUSE_RULES rule 54](HOUSE_RULES.md): builds, caches and test copies are deleted when their task closes, published builds come from GitHub. Deleted: old `_work/menu125-*` (except 70336665c9c7), beta, plan96 and review106 catalogues, local release copies of 0.3.0 and 0.4.0. `F:\_devtools` (renamed from `F:\ai_sandbox` by the owner's word at 16:48) is the tool and asset library of Unliminium (music models, sample libraries, 3D packs, Blender MCP, Mixamo profile) and KCCP (`msys64`); living paths in both projects, the WER dump folder in the registry and the blender-mcp launcher now point there, history files keep the old path. Its old builds and unpacked archives were removed.

**19 December 2026 · [OWNER] [Film 3 for YouTube](../OblivionRemastered/plans/94_trailer_3_shots.md).** RU and EN orchestral edits saved locally. Both preserve v7 shot ranges and use separate playback rates. The complete logo, version and URL fade together after the island. Full decode and timing checks passed for 1986 frames and identical audio in each export. No upload.

**19 December 2026 · [OWNER] [Film 3 v7 in English](../OblivionRemastered/plans/94_trailer_3_shots.md).** Two local 4K exports through Kvatch (59.417 s) and through the island (70 s). The island is still pending. [Software Lumen tests](testcases/reports/2026-12-19_komp_reflections_isolated.md) isolated the six-clipmap change on Rumare. Keep stock as the reference. [KrinikOblivionSSRFix](../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) remains planned.

**19 December 2026 · [OWNER] [LTSharpe 2.0.2 installed and benchmarked](testcases/reports/2026-12-19_komp_perf202.md).** Full RU 0.4.0-rc1 restored with only version.dll and OblivionPerfFix.ini updated. Local launcher catalog updated. All 674 installed files verified. [Upstream #110](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/110) posted and read back. Benchmark flights used the 0.4.0 release catalog, cloud clips used the original working RC1 profile. CloudEmptyLayerFix=1. Published releases and shared pack sources unchanged.

**19 December 2026 · [OWNER] [Bow and software reflections](testcases/reports/2026-12-19_komp_bow19.md).** Four videos, 25 stills and FPS measurements on Rumare and the open sea. Software distance sweep through ×128 complete. Keep the existing profile. [Character mask](bugs/196_komp_bow_reflections.md) covers the player and equipped items. [Ground instability](bugs/197_komp_rumare_ground.md) persisted without LTSharpe. Cause open. Original 2.0.1 restored. [Hardware trial](testcases/reports/2026-12-19_komp_ar1842.md) remains separate. Nikolai flagged the grey patch beneath the bridge and cloud flicker.

**17 December 2026 01:14 Minsk · Handover.** TrueColor preview approved in concept. No implementation or game launch tonight. Verify the [probe plan](../OblivionRemastered/plans/142_truecolor_probe.md) when play resumes. Interview 057 is closed without a decision on overlapping scenes. The separate water comparison remains queued.

KNOWLEDGE: [TrueColor evidence](../OblivionRemastered/researches/141_truecolor.md) records weather tracks. Their exact bindings remain unverified. [Offline gallery](../OblivionRemastered/releases/0.5.0/comparison/water/run274/KOMP-water.html) is diagnostic only. [Earlier handovers](PROJECT_HISTORY.md#2026-12-17--komp-graphics-and-beta-handovers) retain the original notes and checks.

**17 December 2026 01:04 Minsk · [OWNER] [KrinikOblivionTrueColor](../OblivionRemastered/plans/141_EPIC_truecolor.md)** — in-game colour grading and post-processing with smooth scene profiles. Automatic mode reads weather. [OWNER] 01:12. The editor must temporarily activate the selected atmosphere in place so the player can tune Fog in a clear forest. [OWNER] 01:10. Group fog appearance and related effects under Atmosphere. The game controls weather changes. [Overlap decision](interviews/interview_057_truecolor.md) pending. [First probe](../OblivionRemastered/plans/142_truecolor_probe.md) after game work resumes. Preserve the reflection tests.

## 16 December, 22:58 Minsk · KOMP 0.5.0 handover

The [0.4.0 release](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.0) and launcher are live. Game closed normally after the water shoot. Full RU 9e3e85f9a3cf is intact, all 674 files checked and 58 saved files restored. No permanent graphics or driver change. The prior 0.4.0 candidate and old beta queue below are history.

Continue the existing owner-authorized /autoloop, no deadline or watchdog, in branch 0.5.0 of both Oblivion repositories. Stop when the approved queue is exhausted or the owner stops it. Preserve unrelated edits in all three trees. Call Nikolai by voice and open an interview for vision choices. Foreground demo, announce before closing, he can play and you read the log.

1. Resume [NPC and item work](../OblivionRemastered/plans/140_epic139_phase1_birth.md) on the [published-base catalogue](testcases/reports/2026-12-16_komp050_actor268.md), not the superseded files. Numeric inputs prepared 24/24 before construction, still passive. Next verify destruction after interrupted publication, actual equipment and creation in the engine. First read the notebook 132_instances, 132_birth_paths and REMOTE.md. Keep prototype code out of main.
2. Use .work/komp-saves/lake-reflections-20261216-223233 and .work/komp-saves/lindai-20261216-223705. The lake loaded successfully. The ruins slot still needs a cold-load check. The game used .work/komp112/water272/photo-start.ps1 with a fresh backup and the photo script. Never reuse spent guards. See [194](bugs/194_komp_lindai_lake_travel.md). Avoid deliberate crash reproduction. Teleportation remains authorized. New KOMP test runs keep the owner's Q binding and original files. The one-second kill duration ships in 0.5.0 and is installed in the owner's build since 19 December; the published 0.4.0 keeps two seconds. Preserve the [deferred health bar request](ideas/oblivion/npc-health-occlusion.md).

## Previous private beta work, now background for 0.5.0

**Save hazard.** In 239 FF000829 appeared on 30 distinct provisional allocations during load and then on the first new imp. Always require a qualified request and verified save identity. Do not bind a permanent UID to the first AllForms ID. The global code-test ledger includes previous scripts and the new native test sources. The C++ replay and observer were actually built and run (reports 238/239). The ledger does not infer a DLL run from desktop Play. Never waive unrelated items.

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

[Krinik Oblivion · active](games/OblivionRemastered/GAME_STRUCTURE_EXTERNAL_MAP.md) · [Conan · parked](games/ConanExiles/STATUS.md) · [SvarogsDream](games/SvarogsDream/STATUS.md) · [Palworld](games/Palworld/STATUS.md) · [GTASanAndreas](games/GTASanAndreas/STATUS.md) · [MedievalDynasty](games/MedievalDynasty/STATUS.md) · [Mafia2](games/Mafia2/STATUS.md) · [Cyberpunk2077](games/Cyberpunk2077/STATUS.md) · [DungeonSiege2](games/DungeonSiege2/STATUS.md) · [FarCry3](games/FarCry3/STATUS.md) · [Vivisector](games/Vivisector/STATUS.md)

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

- [x] [Chameleon comparisons](testcases/reports/komp040_chameleon79.md). Keep [the revised visual target](../OblivionRemastered/plans/104_after_review.md) open.

- [ ] [OWNER] KOMP 0.4.0 · [Проверить сборку по принципу KISS](plans/78_komp_kiss.md). После текущей проверки найти другие места, где дешёвая проверка до действия избавит от лишней работы или отката. Пример — пятое кольцо, баг 166.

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

- [Interview 055](interviews/interview_055_komp_visuals.md) · Chameleon decision recorded. Date fallback shown and pending.
- [Full 0.4.0 release scope](interviews/interview_054_komp_040_scope.md) · All seven answers preserved in 6843d345 and applied to the plans in OblivionRemastered 89dfe7f. [Decisions](../OblivionRemastered/plans/104_after_review.md) · [save compatibility epic](../OblivionRemastered/plans/109_EPIC_save_transitions.md). Keep the pack private. [Codex VS Code wake request](https://github.com/MikalaiKryvusha/KAIF/issues/238) upstream only per owner 15:28. No local fix.

> Decisions the agent must not make alone (brand/UX/architecture), or actions only the human can do
> (test on real hardware, external accounts). Filed in `interviews/` and `homeworks/`.

- 🛡️ The owner's side errand of 2026-11-20 (malware check, the removal he ordered) — chronicle, entry «STATUS bonsai trim, part 18»; private report `KUMM/.work/malware_check/report.md`.
- 🗂️ The owner's older open items (the disk cleanup «your call» list of 2026-10-25; the questions of the 17.08 cleanup, Palworld, Oblivion) — chronicle, entry «STATUS bonsai trim, part 18».
- 🔴 **Do NOT run `Clear-Quarantine.ps1 -Stamp 2026-08-17_2335 -Execute`**: the quarantine holds the only
      copy of an Elden Ring save and the personal video `ref.mp4`.
- KOMP player-path tests are authorized under rules 47 and 48. A live Nexus account remains separate.


---

## Where to continue next session

- **Handover of 2026-12-19 17:18 +03:00 (logo, disk, F:\_devtools).** The installed Full RU keeps its composition by the owner's word; only the main-menu script changed. Owed: the KUIPS sheet for the new logo behaviour ([register](plans/ui_approvals.md)); case L4 «Отзыв» under the exit dialog not clicked ([TC](testcases/TC_komp_logo050.md)). To reinstall or roll back the manager script: `python -I -X utf8 testcases/tools/komp_logo_install.py [--restore]` (backups in `.work/logo050/backup`). The one-second kill slow-motion of plan 139 is NOT installed. KCCP `HOUSE_RULES.md` holds the F:\_devtools path fix uncommitted together with another session's new owner rule; that session commits it. Before closing any session, measure work folders with `python -I -X utf8 tools/tree_sizes.py <folder>` (HOUSE_RULES rule 54).
  Closing debt: `node .kaif/tools/kaif-attribution-lint.mjs check` shows 15 new findings — the 19 December STATUS entries on Film 3 v7, LTSharpe and the bow, PROJECT_HISTORY entries of 16–17 December on water and «Ролик 3», bugs 196 and 197, and the three 17 December entries moved verbatim in trim part 26. The sessions that wrote them did not record the owner's verbatim words; find them in those chats, or sign the line [AI].
  KNOWLEDGE: rule 54 and the tool-roots dossier row in HOUSE_RULES.md; main-menu widget structure in games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md; installed receipt and catalogue location in GAME_STRUCTURE_EXTERNAL_MAP.md; EXP-0689 (a timed-out search is not absence); three tools in HOUSE_RULES_REFERENCE §6.

- Read [188](bugs/188_komp_creature_stats.md), [contract 134](../OblivionRemastered/plans/134_birth_contract.md) and [design 135](../OblivionRemastered/plans/135_birth_design.md). Run `python -B -I -X utf8 testcases/tools/komp-scene/actor233/replay262.py` and the [263 build](testcases/reports/2026-12-16_komp040_actor263.md). The last live run is .work/komp112/actor262. Use a fresh directory for each guarded run. [260](testcases/reports/2026-12-16_komp040_actor260.md) tests manager memory and lifetimes. Extend the sanitizer suite to the latest catalogue.
- Next priority is first publication and rollback. Prove a single owner of both registrations despite an interrupted add, repeated response, recycled RefID and a populated low process list. Prove private mutable stats, spell and inventory ownership with the same UID through cold reload before switching on delivery. Require fresh independent review. Neither a late mutation nor a hidden actor meets 134.
- Resolve the remaining inputs (including NPCs, lich, script-specific roles, competing gear), eligibility, direct ACRE and ACHR, summons and resets. The additional SummonSkeleton3Hero in 262 has its own initiator. Production RNG and cold recovery are still missing. Keep quest and story NPCs untouched. The old 124 selector is still installed.
- Check every remaining path in [132](../OblivionRemastered/plans/132_EPIC_actor_levels.md), including high levels, skills, spells, equipment, drops, true combat, death, respawn, persistence and compatibility. Use vanilla simulation only. [136](../OblivionRemastered/plans/136_encounter_level.md) and [235](testcases/reports/2026-12-15_komp040_actor235.md) document why neither simple skip is approved. Measure our own handlers and run clean A–B–A. The original frame spike has no assigned cause.
- The private article is a static .html snapshot. Use node tools/komp-instances-reader.cjs --private-reader after editing the notebook or rebuilding the frontend. The original relative .md link was served as the RemoteLLM shell.

1. Continue [generation work](../OblivionRemastered/plans/140_epic139_phase1_birth.md) separately for 0.5.0. Repeat feature tests only after a material change or a regression. The 12 December export is a build input, not a release.

After beta, resume [plan 78](plans/78_komp_kiss.md) on the installed Full RU. [The first pass](testcases/reports/komp040_kiss78.md) used an older catalogue. Start with KrinikOblivionNPCManager.event. Compare repeated events with real phase changes and loads before moving a guard ahead of update. Then inspect KrinikOblivionManager.sync / syncMods and split the StatusEffectFix settle cost. Account for all our mods and integration changes, including the new code, record exclusions, compare accepted, rejected and repeated paths and verify frame cost under rule 7. The three earlier fixes do not close this review.

[Interview 055](interviews/interview_055_komp_visuals.md) Q1 has an owner answer. Q2 about the date fallback was shown and remains open. [Chameleon 227](testcases/reports/2026-12-15_komp040_chameleon227.md) measured ten settings. Retain the 100% candidate, seek slightly stronger body transmission without grain or excess distortion and preserve full stealth. [Enemy Threat dwell](ideas/oblivion/nexus-5805.md) is a 0.5.0 idea. Other open beta tasks include nine actual damage pairs, world, homes, trade, quests, balance, regressions, RU/EN Full and unchanged Fixed, final build, install and update. The owner reserves release approval.

2. [Gate weather](testcases/reports/2026-12-15_komp040_storm189.md) now uses the existing weather event. Run `python -B -I -X utf8 testcases/tools/komp040_storm189.py`. No forced gate closure. A rare overlap between two gates or a quest using the same preset remains untested.

3. Read [decisions](../OblivionRemastered/plans/104_after_review.md), [pack instructions](../OblivionRemastered/README.md) and [KISS findings](testcases/reports/komp040_kiss78.md). Before touching the installed receipt run `python -I -X utf8 testcases/tools/komp_compare_install.py`; `komp040_main131.py` reads only `_work/menu125-<pin>` receipts and does not cover the current one (recipe defdc15a4c40, the RC1 catalogue next to the game). The build needs both --full-runtime and --ring-sdk as shown in the pack README. Do not use the historical plan96 Preview/Restore, EndMenu, run120 or run121 wrappers on the active game. Use the launcher planner for the actual source and destination recipe. Put the Visual Studio Installer directory on the process PATH for vswhere.
4. [Extra slots](bugs/175_komp_empty_quickkey.md), [icons](bugs/179_komp_extra_slot_icon.md), [camera](testcases/reports/2026-12-15_komp040_camera_perf.md), [Russian names](bugs/185_komp_cyrillic_space.md) and [header](bugs/182_komp_inventory_header.md) passed targeted Full RU tests. Recheck the latest catalogue with `python -B -I -X utf8 testcases/tools/komp040_kiss78.py ../OblivionRemastered/_work/menu125-70336665c9c7/Krinik_Oblivion_Mod_Pack_0_4_0/catalog.json --lupa .work/komp112/prequip130/lua-test --optimized`. Controller and EN checks remain open. Old iconless assignments require reassignment. [Date](bugs/181_komp_clock_widget.md) remains in its original ~mods folder pending the interview.
5. [Magic XP](testcases/reports/2026-12-15_komp040_magic187.md) requires one award per completed cast, hit or miss. At 105 equal mana charges gave a tenfold difference in XP. [Cast award deployed](testcases/reports/2026-12-15_komp040_magic190.md). Use OpenStatsMenu. Never retry the invalid native observer in magic187a. [Difficulty](testcases/reports/2026-12-14_komp040_inventory116.md) needs nine true damage pairs per the table in research 102. One row first, two only if necessary. Test retirement of a pre-existing gate, reopening after seven days, remaining world and quest cases, both languages, packaging and stability.
6. Guarding tests. Always make a new backup. Treat the launch scripts under .work/komp112 as spent snapshots. [187](bugs/187_komp_benchmark_startup.md) requires the fresh manager ready line and a responsive window before the first probe. [180](bugs/180_komp_inventory_probe_hang.md) rules out unbounded reflected array walks. Use F9 with a guard instead of [direct quickload](bugs/186_komp_direct_quickload.md). Do not reproduce the crash probes in sibling bugs 09–13. KUMM main was pushed on 2026-12-19 17:17 after the owner's «комиты, пуши» (17:16); keep private pack files out of this public tree.

### Earlier build routes and remaining world checks

2. Towns and settlements. [Report](testcases/reports/2026-12-14_komp040_balance111.md). Verify the real Bruma door, meadow approach and merchant interactions. The earlier preview routes were archived in PROJECT_HISTORY.md. Do not apply old recipes.
3. [Character Saver and Russian Names](testcases/reports/2026-12-13_komp_character_saver.md). Current main-window capture was selected after the earlier secondary camera tests. [Actual JSON portrait](.work/levels106/KrinikMain.png), [card](.work/levels106/primary-exported.png). RU Дек 13, 2026 · EN Dec 13, 2026. Preserve scrolling, separate card, torn paper edge, delete on card, and eye-based 15° angle. Check other races and input devices, English in-game and loading across race/sex. Names supported separately. No unrelated changes to saves.
4. [Leveling proof](testcases/reports/2026-12-13_komp_leveling106.md). No site roll. New mobs roll directly from the hero and retain levels and gear. 112 source roles in 72 lists, hero tiers 1–100. Verify additional outdoor and gate actors, gear and respawn in game. Extend coverage and test balance. Remaining 0.4.0 work includes one shared nine-position damage slider first (two if necessary), intelligence-based crafting and enchantment limits (individual charge and overflow deferred to 0.5.0) and other items in plan 104. Keep main and test bundle separate. No trial acceptance inferred for a long campaign.

KNOWLEDGE: The approved editor uses a temporary main camera, a worker tied to the game's own window, and restores pose, input and view before PNG encoding. See the [editor report](testcases/reports/2026-12-13_komp_character_saver.md). The finale quest itself awards an achievement, so the positive gate stand redirects only stage references. See [gate report](testcases/reports/2026-12-14_komp_gates108.md). Prior snapshots moved to PROJECT_HISTORY.md under 2026-12-14.
Inherited test ledger also includes .work/npcmanager/read.cpp, testcases/tools/komp-scene/native103.html and .work/npcmanager/returning_draft.py and loot_draft.py. Check the existing read-only evidence and generated gallery. Drafts are superseded by tools/pack040/review106.py and loot106.py, now exercised in both real Full builds. Do not silently waive old entries.

**Film 3 paused.** [v7, 4K SDR 24 fps](../OblivionRemastered/releases/0.4.0/film/third/Krinik_Oblivion_040_Through_Island_v7_4K_RU.mp4) accepted through Kvatch (frames 0–1425). Resume at Sheogorath's island frame 1426. [Scene manifest](../OblivionRemastered/plans/95_trailer_3_scenes.json), [owner directions](../OblivionRemastered/plans/94_trailer_3_shots.md), local cut17.py in .work/komp_research/film3/pace. PotPlayer first, one scene per approval. Final target 4K60. Keep the approved footage. Older notes below are historical.

KNOWLEDGE: EXP-0664 and EXP-0665. Use the actual walk completion event, not the runner exit. Test the launcher on two copies and a pre-existing update directory. Report and commands are in [the plan 96 tests](testcases/TC_komp040_plan96.md). The trial's seven interiors loaded, though the old loadscreen flag stayed at 1 on six direct jumps. Check the actual menu tree, visible loading widget and screenshot before interpreting the flag.

> The December 7 Russian-base preparation and Shimon download incident are in [PROJECT_HISTORY.md](PROJECT_HISTORY.md#2026-12-10--status-bonsai-trim-russian-base-preparation).

Previous forced close follow-up, 2026-12-13. Reviewed the native launcher independently, trimmed superseded notes into PROJECT_HISTORY.md, corrected the private project README and checked local review pages. No public page change. Publication copy about eliminated stutter is still pending.
Неподтверждённое утверждение в строке 10б листа 93 — полное устранение зависаний. Замер показал 77 → 1. Сохранить согласованный текст для монтажа, сверить перед публикацией.
Inherited test ledger, no waiver. Next checks by file group:
- .work/komp_catalog/face_variant.ps1, testcases/tools/komp-capture.cjs, .work/komp-menu-010/check-dpi.ps1 — recapture faces and UI at target DPI. tools/hooks/ui-manual.mjs — exercise first UI reminder.
- testcases/tools/komp-select-folder.cjs, testcases/tools/komp-transfer-cases.cjs, testcases/tools/komp-fixed-offline.cjs, testcases/tools/komp-self-update.cjs — retest selection, transfer, offline setup and self-update.
- .work/komp-full-010/gameplay.cjs, .work/komp-full-010/primary_ui.cjs, .work/komp-full-010/manager_upgrade.cjs — retest play, UI and upgrade.
- .work/tmp/komp-storefront/remote.ps1, .work/tmp/komp-storefront/feedback-ui.ps1 — retest remote and feedback UI. testcases/tools/komp-feedback-report.cs passed 59 checks, archived at .work/komp_research/launcher96/feedback-result.log. The legacy ledger still lists it.

1. [Owner decision log and mod report](../OblivionRemastered/researches/92_mod_report.md). [List 90](../OblivionRemastered/researches/90_quests_infinitum.md) reviewed. [List 91](../OblivionRemastered/researches/91_living_cyrodiil.md) opened. Prefer Nikolai's own played list and all-time Nexus unique downloads. He asked about Arena Alive, a separate spectator system. Hold for explicit inclusion. The Guard and Vampire Hunting are also separate. Knights of the Nine is required by 5478. Full has all five standalone ColdTyrant lines, both radiant dungeons, County Bounties, Simple Bounty System, Little Locations and its RU edition, Blackwood, both robe mods, saddle, Sutch, attack cancelling, shield outline and Alchemy Overhaul. Quest NPC compatibility patch in tools/pack040/npc_patch.py. Full RU 647/647 verified, EN 619. Launcher 6540bc57, catalog 5aa37f57. [Report and commands](testcases/reports/2026-12-12_komp040_evening.md). Feedback is now one Windows program, available offline even without the pack. Play closes the launcher. Local user guide, feedback frame and desktop ZIP fixed. GitHub Issues alongside mail was a question.
2. [KrinikOblivionRussianLocalisation](../OblivionRemastered/researches/KrinikOblivionRussianLocalisation/README.md) approved locally at 21:35. Full RU includes 16,355 translations. Keep original strings and draft pairs in Markdown for further review. The optional module is conditional per active plugin at cook time. KOMP_LOCALISATION=off builds the no-layer control under _work/without_localisation. KOMP_PREVIEW_RU=1 builds separate review files under _work/preview_ru. The English edition and Fixed Vanilla exclude it. Translation data under tools/pack040/KrinikOblivionRussianLocalisation, code under github/mods/KrinikOblivionRussianLocalisation. Read the report before editing, regenerate on composition changes.
3. [Film two](../OblivionRemastered/plans/88_epic86_trailer.md) completed locally. Clean 4K master, RU and EN versions in releases/0.4.0/film/second. No publication. [Captions](../OblivionRemastered/plans/88_epic86_captions.md). Render with testcases/tools/komp-scene/render_second.py, keep the 30 takes and source kit in .work/komp_research/takes. First film intact. Kvatch alternative instead of Arena combat, no staged skeleton in the hall. Await review before release.
4. [Before/After](testcases/tools/komp-scene/COMPARE.md). [OWNER] 2026-12-12 19:53 «Берем одназначно!» · Dynamic Fog Control 1.0.4, Balanced, Rabbit 0.50, radius 40000, SDR for both Full variants and film two. Read time directly from ATMSubsystem, never change the game clock. [OWNER] 20:16 «часы главнее, туман слушается». [Research](../OblivionRemastered/researches/89_graphics.md). Preserve the two-stage film workflow and keep film one. [Earlier launch crash](../OblivionRemastered/bugs/03_benchmark_ue4ss_bruma.md) remains unexplained. No general stability claim.
5. Если понадобится пересборка, запустить tools/pack030/update_perffix.py с архивом 2.0.1 только на старой базе. Текущая source уже обновлена. build_pack.py выдаёт первую стадию. В ../OblivionRemastered вызвать python -I -X utf8 tools/pack040/build_base.py ../KUMM/.work/perf201/Krinik_Oblivion_Mod_Pack_0_3_0 ../KUMM/.work/komp_research/manager_final. Новые архивы в source. Старый выпуск нужен для подготовленных переводов. Дальше github/pack/make_manifest.py, PDF и launcher build.py. История 0.3.0 перенесена в PROJECT_HISTORY.md.

6. The choices from list 91 are recorded in report 92. Read any new feedback on film 3. [Test evidence](../OblivionRemastered/releases/0.4.0/comparison/quests/index.html). Use .work/komp_research/newcontracts.ps1 and stoptest.ps1 from KUMM, quest_actions kit with quest_ui.lua, disposable character. Check turn-in, reward, repeat and save/reload. Both contracts were really accepted in one game. No live Arena Alive test or inclusion decision yet. The receipt and main launcher are current, game closed.
KNOWLEDGE: Bind fog to ATMSubsystem:GetTime(), condition each translation in MagicLoader, and verify cooked Game.locres, the UMG strings and actual window fit. See EXP-0662, testcases/reports/2026-12-12_komp040_evening.md. All approval and launcher work is local. The context-bounded loop ends at handover.

KNOWLEDGE: EXP-0672 and EXP-0673. A flag, a successful command and a frame are separate observations. Keep both owner-facing galleries in .work/komp112. The inherited ledger still lists 24 entries including interview054/check111.ps1, run_towns.ps1, player113.cpp, run_arcana.ps1, check_rings.py and altar113.cpp. Compare their existing evidence or retest using the current guard. Do not replay old setup scripts on the installed game.

The December 10–11 notes on the 0.1.0 mod composition (research report, catalog, batches 7–8, charge ×2, skin patch, face comparison PARKED) and Codex's handover of 2026-12-11 moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — KOMP 0.1.0 composition notes and Codex's handover».

The 0.1.0 stop and the 0.2.0 launcher work of 2026-12-11 18:15–19:35 (superseded by the 0.3.0 rewrite at 19:46) moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — KOMP 0.1.0 stop and the 0.2.0 launcher work, superseded by 0.3.0».

The handovers and states of the chats 2026-12-11 19:42–21:42 moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — STATUS bonsai trim, the chats 19:42–21:42».

## Open bugs

- [Actual damage scale](bugs/191_komp_damage_scale.md) · Full beta blocker. [Waterfront developer transfer](bugs/189_komp_waterfront_transfer.md) and [meadow after teleport](bugs/190_komp_meadow_return.md) are open with ordinary paths checked separately.

- [Creature generator](bugs/188_komp_creature_stats.md) · flat HP fixed in the finite build, per-instance SDK proof passed separately. The complete natural encounter path still blocks Full. [Failed developer-only modifier](bugs/192_komp_modifier_trial.md) excluded.


- 🔧 `bugs/14_pickcard_exact_name_pins_old_file.md` (fixed 2026-10-15, waits for a live `kumm check`) — `kumm check` holds on to an old file if the author once
  put the version into the file name (Bosses My New Besties, 02.10). A bug of the engine itself; the fix plan and the case are in the document.

## KAIF — feedback and tickets

- [KAIF #237](https://github.com/MikalaiKryvusha/KAIF/issues/237) · [Local guidance](.kaif/INTERACTIVE_CONTOUR_SPEC.md#what-a-decision-card-must-explain). Interview 054 revision 2 uses the current behaviour and the outcome of each option. Reconcile the guide and skill copies when upstream ships the change.

KAIF 2.11 stable installed from `v2.11` on 2026-12-10. See the [field update report](reports/KAIF_UPDATES/KUMM_KAIF_2.11_UPDATE_REPORT.md).
Claude closure stays with the KUMM budget hook. KAIF measures context and stops the Claude refresh timer after the first observed 75%. Codex retains the two outstanding KOMP face scripts in its testing ledger.
- [KAIF #233](https://github.com/MikalaiKryvusha/KAIF/issues/233) records the ordinary Codex Stop path after a finished cut at 84% and the separately observed soft-close signal at 85%. [Local bug report](bugs/KAIF/40_codex_logical_cut_can_stop_without_handover.md).
- At 19:59 the owner permitted soft closure when the agent is about to end on its own above 80%. The local Codex Stop hook implements that cut and `--measure` recognizes it. `node tools/test-codex-logical-cut.mjs` passed on isolated transcripts. [Rule and verification](bugs/KAIF/40_codex_logical_cut_can_stop_without_handover.md).
KNOWLEDGE: 34 UORP-RU keys require the companion ESP and generated tables (research 72). Install-time generation and saved launch routes verified (Fixed Vanilla report). KUIPS and the native client share the progress design. The four UI manuals and live hook are indexed under manuals/. Context-bounded autonomous run ends at this handover.

