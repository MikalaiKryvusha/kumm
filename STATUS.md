# KUMM — Current Status

**13 December 23:42 Minsk, this thread only.** [OWNER] «работай автономно без вопросов, белай просто и красиво. До переполнения контекста работай. а затем закрывай чат. Много работы остается нам ещё по сборке 0.4.0 - продолжим завтра». Private local trials. No publication. No watchdog. No voice in this discussion. First priority is main-view portrait capture.

**13 December 2026 23:20 Minsk.** [OWNER] «макеты утвержены». [Character Saver KUIPS](../OblivionRemastered/_work/character-saver-kuips/design/flow-map.html) · [latest decisions](../OblivionRemastered/plans/104_after_review.md#утверждённый-макет-редактора). Text only in this discussion. Review 102 complete. Private 0.4.0, no publication. 40 000 reflections. Discuss partial Shaders Revised. [Leveling proof](testcases/reports/2026-12-13_komp_leveling106.md) · [hero editor](testcases/reports/2026-12-13_komp_character_saver.md). Mobs get one direct roll at birth from the hero and matching gear. No location level. Russian names are independent. RU Дек 13, 2026 · EN Dec 13, 2026. Preserve native scrolling. Approved portrait capture via the main window now built and tested. [Photo](.work/levels106/KrinikMain.png), [card](.work/levels106/primary-exported.png). Angle 15° from eyes, pose and controls restored. See the latest test report below. Do not retry crashes, especially developer-only preview re-registration.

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

**13 December 2026 14:18 Minsk. Context handover.** [OWNER] «работай в этом чате автономно до переполнения контекста». This run ends at handover. Read [decisions after 99](../OblivionRemastered/plans/104_after_review.md), [review 102](../OblivionRemastered/researches/102_komp_review_ru.md) and Nikolai's new comments first. The installed game is back on approved Full RU, 647/647 hashed. Closed; save guard and config restored, machine lock free. No publication or push. Do not stage unrelated work.

1. [Native comparisons](../OblivionRemastered/releases/0.4.0/comparison/native103/index.html) opened in Chrome. Six Color.Max, six Shaders Revised without blur and four reflection pairs verified via native103.cjs. Generated pages ignored by git. Preserve .work/npcmanager and .work/komp_research/quest_actions/captures/bench/20261213-140243-reflection103. Runtime settings only. LTSharpe FPS full 86.8/84.5 vs 86.7/85.6, HW Lumen without SSR 72.2/71.5 vs 71.9/66.8 (40k vs 65k). See [graphics plan](../OblivionRemastered/plans/103_native_graphics.md). A direct trip out of the Oblivion plane hung in the first attempt, stack log in .work/npcmanager. Do not try to reproduce. No ReShade. Do not modify the player's motion blur settings.
2. Latest private NPC build in _work/npc_shrine_lived was 685 RU / 649 EN. Includes ORWO, Crisis via the manager, Empire Heart and two patches, new animal reactions, Reopen 1.1 + UORP and 7-day cooldown. Smoke saw wolf and boar. Final prey and gate guards tested on rebuilt files only. New post-finale 30 cap / 10% chance (owner, 21:21) still to implement, including proper counter and MQ16 closure logic. Do not retain the 90 override after the finale. Separate wild Daedra 2% final. [NPC implementation](../OblivionRemastered/plans/100_npc_manager.md).
3. The current [private build](../OblivionRemastered/_work/review106/Krinik_Oblivion_Mod_Pack_0_4_0/catalog.json) uses python -B -I -X utf8 tools/pack040/build_plan96.py --npc-manager shrine --lived-in --review from OblivionRemastered. Test with testcases/tools/komp_leveling106.py and Review / EndReview in komp040_plan96_preview.ps1. Check the game receipt before use. Build pulls the 86 styles, adjustments for weights, books, loot inventories, MQ04, travel, the MG18 key, combat and goblin totems, and the new UI and spawn scripts. Remove neither older trial nor source locks. Scripts in .work/npcmanager/*draft.py superseded. No switching to this build for the campaign. Still queued: independent nine-position damage scales, post-finale gate chance 10% / cap 30, real soul capture, cross-race/sex preset transfer, broader level coverage, dungeon rewards, remaining plan 104 modules and long-play validation.
KNOWLEDGE: A single world clock, with an explicit 600 real second exception for loose arrows. Recheck the version of the MAIN file, not just the page label. The original Better Sneak archive 3.5 matches MAIN 12475. One real NPCManager stage change from 8 to 1 percent was seen on the first new game.

The private archive for 4428 is kept under .work/npcmanager because the repository identity guard would reject a word in the original description. Full descriptions have been kept separately from comment digests. The measured tests compare the radius, not the mod timer. The runtime light distance returned to 3 in the shader pass. During continuation check the actual git state of all three repos.

**13 December, 12:54 Minsk.** [AI] Decision summary from Nikolai’s review in plan 96 · [Full decisions and approved Animals plan](../OblivionRemastered/plans/96_mod_queue.md#как-объединяем-orwo-krinikoblivionnpcmanager-и-dynamic-ai-behavior--animals). ORWO owns baselines, KrinikOblivionNPCManager owns group choice and size, adapt V4 reactions only. No raw Animals or forced combat for fear. Approved 1/4/8/4/2% per nonempty terrestrial group and 12.5% new water. Gates capped at 90 with a new per-site 168 game-hour delay to implement. Exclude guards and bandits. Empire Heart, Bruma, Pell’s Gate, Wayshrines and Outer Suburbs selected. Elven Gardens only if the Market is untouched. Check every English string. [Ideas](ideas/oblivion/README.md) include source descriptions, partial comment reviews and risks. Read house rules 46a–c. Positive smoke only, do not attempt crash reproduction.

[AI] [NPCManager](../OblivionRemastered/plans/100_npc_manager.md) and [SmartSoulGems](../OblivionRemastered/plans/101_smart_soul_gems.md) are private. The game has been restored to the approved 647/647 Full RU. Build from the sibling with python -B -I -X utf8 tools/pack040/build_plan96.py --npc-manager shrine --lived-in. Use the NPC / EndNPC modes of testcases/tools/komp040_plan96_preview.ps1. Do not edit an active catalogue. Stage and session logs live under Win64 on the test stand. [Positive checks](testcases/TC_komp_npc_manager.md). The item ledger has per-instance identities, visual grouping for empty stones, exact charge and duplicate protection. Engine inventory/capture/altar and real save integration remain open. No campaign deployment or publication. [Discussion notes](../OblivionRemastered/researches/99_komp_choices_ru.md) reflect the earlier conversation, latest decisions are in the plans.
KNOWLEDGE: Reopen restores the cap even though MQ16Script zeroes it. Verify the finale and the counter. Animals V4 checks game hours and excludes deer. The 647-file receipt and the 670-file trial are distinct. See the discussion before acting on older options.

**13 December 05:34 Minsk, earlier handover.** [AI] Nikolai already read [the comparisons and choices](../OblivionRemastered/researches/97_plan96_choices.md), [results](../OblivionRemastered/researches/98_plan96_results.md) and [plan 96](../OblivionRemastered/plans/96_mod_queue.md). Six interactive before/after views of Lived In, four guards, three Sheep configurations and the magic comparison are local under releases/0.4.0/comparison/plan96. No public release or push. Preserve broad ORWO changes and adapt narrower mods. Hold new launcher features until the 0.4.0 quality work is accepted.

The actual game is back on approved Full RU, 647/647 hashed, no added trial plugins. Game closed and save guard restored. Updated launcher in the game and local releases/0.4.0 matches nested github 1bd65ac, SHA-256 starts 309f809b794ccd43. Original in .work/komp_research/launcher96/baseline.exe. Both versioned and legacy asset names staged under ../OblivionRemastered/_work/launcher-v0.4.0. The private candidate in _work/plan96 has Full RU 670, EN 636, Fixed RU 61, EN 45. The local manifest contains 654 files and 94 assets. Build with tools/pack040/build_plan96.py from the sibling repo. See [the final report](testcases/reports/2026-12-13_komp040_plan96.md) and [cases](testcases/TC_komp040_plan96.md) for reproduction.

Still open: [two isolated trial crashes](../OblivionRemastered/bugs/09_world96_stand_crashes.md), 11 lamp pairs, natural encounters, low-level trap and campfire damage, old saves and quest completion. C, D and E walked all 42 points with zero restarts. Confirm 218 new Russian keys plus 65 optional ones before moving any into approved.json. The Lived In, gate, crafting, animal and Sheep proposals are separate trials. The 14 pre-existing ledger names below remain tracked without waiver. The C# feedback stand actually passed 59 checks after its fixture was updated.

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

**2026-12-12 · 20:54 Minsk.** Nikolai requested autonomous KOMP work until the context handover threshold. No watchdog or publication. Finish the approved work below. No push of 0.4.0, its README or films. Never stage unrelated local work.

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

KAIF 2.11 stable installed from `v2.11` on 2026-12-10. See the [field update report](reports/KAIF_UPDATES/KUMM_KAIF_2.11_UPDATE_REPORT.md).
Claude closure stays with the KUMM budget hook. KAIF measures context and stops the Claude refresh timer after the first observed 75%. Codex retains the two outstanding KOMP face scripts in its testing ledger.
- [KAIF #233](https://github.com/MikalaiKryvusha/KAIF/issues/233) records the ordinary Codex Stop path after a finished cut at 84% and the separately observed soft-close signal at 85%. [Local bug report](bugs/KAIF/40_codex_logical_cut_can_stop_without_handover.md).
- At 19:59 the owner permitted soft closure when the agent is about to end on its own above 80%. The local Codex Stop hook implements that cut and `--measure` recognizes it. `node tools/test-codex-logical-cut.mjs` passed on isolated transcripts. [Rule and verification](bugs/KAIF/40_codex_logical_cut_can_stop_without_handover.md).
KNOWLEDGE: 34 UORP-RU keys require the companion ESP and generated tables (research 72). Install-time generation and saved launch routes verified (Fixed Vanilla report). KUIPS and the native client share the progress design. The four UI manuals and live hook are indexed under manuals/. Context-bounded autonomous run ends at this handover.

