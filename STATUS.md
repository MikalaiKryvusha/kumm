# KUMM — Current Status

**2026-12-14 19:54 Minsk · KOMP 0.4.0 private work.** [Migration evidence](testcases/reports/2026-12-14_komp040_transition119.md). World inventory control 0.3.0 Full to 1ff688af loaded, saved and restarted in both languages. EN target required a separate installation after a startup dialog. [Unresolved startup observation](bugs/169_komp_english_start.md). The exit, quests, gates, actors, travel and manual slots remain unknown. No general compatibility verdict. [Magic XP evidence](testcases/reports/2026-12-14_komp040_magic115.md) and [inventory, altar and difficulty](testcases/reports/2026-12-14_komp040_inventory116.md). Latest private catalogue 1ff688af (OblivionRemastered 30753d3). Full 768 RU / 732 EN, Fixed 61 RU / 45 EN unchanged. Game closed. Previous Full RU installation verified against all 647 digests plus 58 settings and save hashes. No publication or upload. No release candidate yet.

**2026-12-14 17:53 Minsk · Krinik Oblivion Mod Pack 0.4.0.** Earlier private build `../OblivionRemastered/_work/arcana113` (4172f62, catalogue ac418067), 767 RU / 731 EN, Fixed 61 RU / 45 EN unchanged. [Owner scope](../OblivionRemastered/plans/104_after_review.md) · [rings and limits](testcases/reports/2026-12-14_komp040_arcana113.md). Game closed. Previous Full RU restored and all 647 installed hashes plus 58 settings/save hashes verified. No publication or upload. Local test evidence in 83509f53. Queue checkpoint, no watchdog. Radius 40 000, no ReShade or blur, discuss partial Shaders Revised later. [Editor KUIPS](../OblivionRemastered/_work/character-saver-kuips/design/flow-map.html).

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

[OWNER] 2026-12-12 22:42 Minsk. **Krinik Oblivion Mod Pack is the sole active game.** All other games are paused. Resume only on Nikolai's direction. <!-- attribution-ok: 2026-12-12 22:42 instruction recorded in handover 70a1c81a -->

[ConanExiles](games/ConanExiles/STATUS.md) · [SvarogsDream](games/SvarogsDream/STATUS.md) · [Palworld](games/Palworld/STATUS.md) · [GTASanAndreas](games/GTASanAndreas/STATUS.md) · [MedievalDynasty](games/MedievalDynasty/STATUS.md) · [Mafia2](games/Mafia2/STATUS.md) · [Cyberpunk2077](games/Cyberpunk2077/STATUS.md) · [DungeonSiege2](games/DungeonSiege2/STATUS.md) · [FarCry3](games/FarCry3/STATUS.md) · [Vivisector](games/Vivisector/STATUS.md)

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

- [Full 0.4.0 release scope](interviews/interview_054_komp_040_scope.md) · All seven answers preserved in 6843d345 and applied to the plans in OblivionRemastered 89dfe7f. [Decisions](../OblivionRemastered/plans/104_after_review.md) · [save compatibility epic](../OblivionRemastered/plans/109_EPIC_save_transitions.md). Keep the pack private. [Codex VS Code wake request](https://github.com/MikalaiKryvusha/KAIF/issues/238) upstream only per owner 15:28. No local fix.

> Decisions the agent must not make alone (brand/UX/architecture), or actions only the human can do
> (test on real hardware, external accounts). Filed in `interviews/` and `homeworks/`.

- 🛡️ The owner's side errand of 2026-11-20 (malware check, the removal he ordered) — chronicle, entry «STATUS bonsai trim, part 18»; private report `KUMM/.work/malware_check/report.md`.
- 🗂️ The owner's older open items (the disk cleanup «your call» list of 2026-10-25; the questions of the 17.08 cleanup, Palworld, Oblivion) — chronicle, entry «STATUS bonsai trim, part 18».
- 🔴 **Do NOT run `Clear-Quarantine.ps1 -Stamp 2026-08-17_2335 -Execute`**: the quarantine holds the only
      copy of an Elden Ring save and the personal video `ref.mp4`.
- 🧰 Anything needing a real Nexus login, a real game install, or the owner's own mod pack is his to
      run — the agent can build the fixture path but cannot verify the live path alone.

---

## Where to continue next session

**Current route.** Append `--arcana --inventory` to the settlements112 command. Use Inventory / EndInventory in testcases/tools/komp040_plan96_preview.ps1. The latest guarded template is .work/komp112/run118.ps1. Run via powershell.exe. Always give a fresh label and check the active hashes and flags in that file. Check the actual close result and the hashes again. [The fifth-ring defect](bugs/166_komp_ring_slots.md) improved on ordinary and fast close paths. Do not lose the delay and hotkey caveats. [Experimental Chameleon](bugs/168_komp_chameleon.md) stays outside the catalogue.

**KNOWLEDGE.** The developer remote now checks the live screen before altar actions. Never dispatch an event on a closed model. A stand retry can skip mod deployment. Reject that run. Quick saves beyond the two-minute grace window may be left behind. Verify the before and after snapshots. Do not overwrite any owner changes. A negative SKIL value did not undo an extra award. A fixed multiplier adjustment underpays expensive spells. [The nine-step prototype](testcases/tools/komp-scene/scale118.lua) belongs only on a fresh stand. Runtime GMST changes alone did not change spell damage. All seven owner decisions remain in plan 104. Continue autonomously toward a private candidate.

**2026-12-14 17:53 Minsk · handover.** KOMP is the only active queue. Continue work toward private 0.4.0 with the existing decisions, no timed deadline, no watchdog. The current context reached the logical cut. No need to ask the seven questions again. The release archive on disk still points at 5aa37f57, not the private trial, and publishing requires a separate owner decision.

1. Read [the actual magic XP observations](testcases/reports/2026-12-14_komp040_magic114.md). Full RU, current trial, no extra flat XP mod. Restoration progression 0.195 → 0.244 → 0.293 on two heals at full health, unchanged during the no-cast control. Verify a miss against a valid hit and the other schools, including above 100. Do not blindly add the flat reward or claim miss coverage from healing.
2. Launch on a new guarded stand only. A working template is .work/komp112/run_xp114.ps1. Give each run a fresh label, fresh capture path and new completion marker. Check game idle, receipt and save guard first. Read the actual BENCH-RESULT and the runner exit. Read skills via VStatsMenuViewModel:GetSkillItemProperties().UpdateableProperties.CurrentProgression after opening the character menu, and observe magicka expenditure with the stand's god mode temporarily off. Restore the initial mode and exit through the stand. The legacy player counters stayed constant and cannot be used for this verdict.
3. Remaining work includes the shared nine-position slider with two as fallback, Chameleon, storm decay and the [save compatibility epic](../OblivionRemastered/plans/109_EPIC_save_transitions.md). Keep [world integration checks](testcases/reports/2026-12-14_komp040_settlements112.md) and prior gate checks open. Preserve the existing KUIPS route before any UI edits. Keep the VS Code wake improvement upstream only.
4. KNOWLEDGE: use the actual menu event for equip tests (EXP-0668). The command and UI can give different results. Ring, altar and restoration observations are in the two reports. No change to the XP system has been shipped. The test hook also lists stand scripts for 111–113 that were exercised via wrappers. Reports document the actual runs. No waiver.

**2026-12-14 15:04 +03:00 · local catalogue comparison only.** The installed Full RU receipt and the catalogue entry in `../OblivionRemastered/releases/0.4.0/release_v0.4.0/manifest.json` both identify 5aa37f57 (647 RU / 619 EN). Private `_work/review106` identifies 4095511b (740 RU / 704 EN). Both Full orders add 27 plugin entries. Both Fixed catalogues retain identical file paths and digests. The old manifest cannot distribute the review build. No scope or publication decision.

Earlier transient captures are superseded by the protected 17:51 restoration. The gate and world defects below remain open.

1. Read [decisions](../OblivionRemastered/plans/104_after_review.md), [review](../OblivionRemastered/researches/102_komp_review_ru.md) and [post-victory gate evidence](testcases/reports/2026-12-14_komp_gates108.md). Verify pre-finale 90 via the actual minute timer with the clock running. Verify an opening, closing, seven days and reopening without touching campaign saves or triggering real MQ16 stage 100. Current compiled scripts passed both locale matrices. In game the two substitute quests reached 100, both real quests remained at 0. The game read cap 30, chance 10, reopen 1 and reflected the seeded count 30. No actual random opening observed. The site clock is seven game days. Wild Daedra rates 1/4/8/4/2 remain independent. Before repeating the isolated fixture, use a fresh unique snapshot under .work and inspect the guard. Prior evidence is in .work/levels106, including observed.log, gate.cpp and gate108-ue.log.
2. Towns / EndTowns use _work/settlements112 (6589aab). Add --settlements to the balance command. Test with testcases/tools/komp040_settlements112.py. Verify the actual door in Bruma, first meadow approach and interactions with the merchants. Read the report for the six sheep and delayed sublevel name. Previous batch follows.
   Private batch in sibling _work/balance111. Rebuild with python -B -I -X utf8 tools/pack040/build_plan96.py --npc-manager shrine --lived-in --review --balance. Run python -B -I -X utf8 testcases/tools/komp040_balance111.py from KUMM. Use Balance / EndBalance with the preview script, or -Trial balance111 on the isolated launcher fixture. [Report](testcases/reports/2026-12-14_komp040_balance111.md). Earlier reference build follows.
   Previous private bundle in sibling _work/review106, 740 RU / 704 EN, Fixed 61 RU / 45 EN. From sibling run python -B -I -X utf8 tools/pack040/build_plan96.py --npc-manager shrine --lived-in --review. From KUMM run python -B -I -X utf8 testcases/tools/komp_leveling106.py and testcases/tools/komp_gates108.py. For reversible Full installation use testcases/tools/komp040_plan96_preview.ps1 -Mode Review or EndReview with -Apply, only with the game closed. Use protected new-game scenes and the live developer remote. Never recreate the crash probes in sibling bugs 09–13. Check the game receipt and remaining saves on exit.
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

KNOWLEDGE: On the title screen ButtonLayout has opacity 0 even when visible; on menu entry the native row supplies intermediate opacity values. A PMv2-aware host alone does not set awareness for the separate CLR4 helper. Evidence and next checks are in plan 77. Test debt hook lists 14 inherited/tracked entries; DPI capture, transfer integration, collector and primary installation have functional evidence; the deferred face comparison still requires its own live run.

The December 10–11 notes on the 0.1.0 mod composition (research report, catalog, batches 7–8, charge ×2, skin patch, face comparison PARKED) and Codex's handover of 2026-12-11 moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — KOMP 0.1.0 composition notes and Codex's handover».

The 0.1.0 stop and the 0.2.0 launcher work of 2026-12-11 18:15–19:35 (superseded by the 0.3.0 rewrite at 19:46) moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — KOMP 0.1.0 stop and the 0.2.0 launcher work, superseded by 0.3.0».

The handovers and states of the chats 2026-12-11 19:42–21:42 moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — STATUS bonsai trim, the chats 19:42–21:42».

## Open bugs


- 🔧 `bugs/14_pickcard_exact_name_pins_old_file.md` (fixed 2026-10-15, waits for a live `kumm check`) — `kumm check` holds on to an old file if the author once
  put the version into the file name (Bosses My New Besties, 02.10). A bug of the engine itself; the fix plan and the case are in the document.

## KAIF — feedback and tickets

- [KAIF #237](https://github.com/MikalaiKryvusha/KAIF/issues/237) · [Local guidance](.kaif/INTERACTIVE_CONTOUR_SPEC.md#what-a-decision-card-must-explain). Interview 054 revision 2 uses the current behaviour and the outcome of each option. Reconcile the guide and skill copies when upstream ships the change.

KAIF 2.11 stable installed from `v2.11` on 2026-12-10. See the [field update report](reports/KAIF_UPDATES/KUMM_KAIF_2.11_UPDATE_REPORT.md).
Claude closure stays with the KUMM budget hook. KAIF measures context and stops the Claude refresh timer after the first observed 75%. Codex retains the two outstanding KOMP face scripts in its testing ledger.
- [KAIF #233](https://github.com/MikalaiKryvusha/KAIF/issues/233) records the ordinary Codex Stop path after a finished cut at 84% and the separately observed soft-close signal at 85%. [Local bug report](bugs/KAIF/40_codex_logical_cut_can_stop_without_handover.md).
- At 19:59 the owner permitted soft closure when the agent is about to end on its own above 80%. The local Codex Stop hook implements that cut and `--measure` recognizes it. `node tools/test-codex-logical-cut.mjs` passed on isolated transcripts. [Rule and verification](bugs/KAIF/40_codex_logical_cut_can_stop_without_handover.md).
KNOWLEDGE: 34 UORP-RU keys require the companion ESP and generated tables (research 72). Install-time generation and saved launch routes verified (Fixed Vanilla report). KUIPS and the native client share the progress design. The four UI manuals and live hook are indexed under manuals/. Context-bounded autonomous run ends at this handover.

