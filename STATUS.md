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

**NEXT CHAT, FIRST — the owner's order 2026-12-11 22:38 +03:00 («очень важно в следующем доделать и дошлифовать лаунчер 0.3.0 и сборку 0.3.0 дособрать смотуком проверить и готовить релиз»):** (1) finish and polish launcher 0.3.0 by `testcases/TC_komp_launcher030_look.md` — «О сборке» and its About window, «Настройки сборки» (variant, language, uninstall), the feedback window's layout at 300 %, the Conan remnants; every row walked by snapshot and press, a mismatch fixed in the code at once, the window shown only when finished (HOUSE_RULES 49); (2) finish pack 0.3.0 and run ONE smoke of the whole batch on the stand (update from the local feed `KUMM/.work/launcher030/feed.cmd`, the full variant, logs, new game, two minutes in the world; HOUSE_RULES 46); (3) prepare the release (`make_manifest.py` → `releases/0.3.0/release_v0.3.0`, notes written like the accepted guide, judge) and publish on the owner's word.

**State 2026-12-11 22:22 +03:00 (chat from 21:43).** Done: the guide accepted by the owner 21:54 (the model for README, guide and release notes — HOUSE_RULES 46; public repo local commit `9d3b077`: greeting on the cover only, Deluxe out of the game's name, NOT pushed); ONE voice engine for all projects (`D:/work/ai_sandbox/tools/silero_tts/say.py`, tempo 1.0, rules `VOICE_RULES.md`; the KAIF contour reaches it via `say-contour.mjs`; old engines removed in KrinikCam, Svarog, Unliminium, `F:\krinik_tts`, Kokoro; this session's env still holds the OLD `KAIF_VOICE_*` until the next VS Code start — a `--call` here needs `KAIF_VOICE_TOOL` / `KAIF_VOICE_FILE_TOOL` set in the command); pack 0.3.0 + Delete Spells Updated 4934 (OBSE), KillSlowMotion, Slow Motion Wheel (pack `c3129f7`; full en 563, full ru 579, unique 552; Loud Nirnroot NOT added — polls every second, our own mod next version); release manifest `releases/0.3.0/release_v0.3.0` (87 assets); local feed `KUMM/.work/launcher030/feed.cmd` (Conan `feed.mjs`, port 8765) — the launcher sees 0.1.0 installed and offers «Обновить сборку». **State 2026-12-11 22:32 +03:00 — the launcher window (public repo local commits `a18f802` sheet, `0a6071f` look, `d1d28c6` fixes; NOT pushed):** wallpaper, white logo and white pack number, ivory plates by nine-slice (`Skin` in `KrinikOblivionLauncher.cs`), Play bottom-right, Guide · Feedback bottom-left, the paper update panel, the 0.2.0 icon. **The owner (22:30): the window was brought for review unfinished — show it only when done and walked (HOUSE_RULES 49, EXP-0656).** Since 22:39 (`45cd6f9`): window buttons take the square / language plates by proportion, the logo casts the mockup's shadow. The press tool (`press_caps.ps1` → Conan `click.ps1 -Name`) does NOT find the caption buttons by name (UIA sees no text on them) — press them by handle or give them accessible names before walking L3. Work by `testcases/TC_komp_launcher030_look.md` (public repo up to `45cd6f9`, local): pass by snapshot — L1, L2, L4, L11 look; to build next, fixing in the code at once (owner 22:34) — L5/L6 «О сборке» and its About window (sheet `stronghold-about`), L10 «Настройки сборки» (variant, language, uninstall; «Удалить сборку» stands in its place), L8 the KOMP feedback window's layout at 300 % (it opens; `KUMM/.work/launcher030/press_feedback.ps1` presses it), L13 the unused Conan report aside and its strings, Oblivion's crash folder (not observed yet); unwalked — L3 presses, L7, L9, L12, L14–L16. Then the update run from the local feed and one smoke of the whole batch.
**Earlier in this chat — the launcher's LOOK (plan 84 step 5а):** the owner rejected the Conan metal skin (22:14) and chose the 0.2.0 window (22:16 «вот это красиво», `KUMM/.work/launcher030/komp020.webp`); KUIPS sheet `github/design/round-two.*` edited: bottom-left row «О сборке» · «Руководство» · «Отзыв», «Лаунчер x.y.z» top-right under the window buttons, the RU button's browser frame removed, the version plate on the RU plate's picture (owner 22:17–22:21); re-shoot, show (F5 on his open tab), then the window: `make_res.py` already writes `res/` (wallpaper.jpg, logo-pack.png, plate-*.png), C# still draws the Conan metal — `MetalWindow.Relayout` / `LayoutTitle` / `MetalButton.OnPaint` (`KrinikOblivionLauncher.cs` 1576–2746) get the 0.2.0 layout from `round-two.css`. Then the update run on the stand, one smoke of the whole batch (owner 22:07: smoke by large slices).

**NEXT CHAT, FIRST (owner 21:27: «тогда нужно будет доделать перепискулаунчера», after I reported that launcher 0.3.0 compiles but no function passed a stand run):** finish launcher 0.3.0 by OblivionRemastered plan 84, steps 4–16. That covers the feed, the window in the 0.2.0 look with «Играть» at the bottom right, the install dialog with variant and language, per-file download by the Conan code, the layout executor, play, uninstall, update, self-update, `KrinikOblivionLauncher_<version>.exe`, and language. Each function gets a stand run. Then step 18: install every variant from a local feed on `D:\Games\Oblivion` and reach the game's main menu. On the full variant, run the minimal positive smoke of the 15 added mods (HOUSE_RULES 46, owner 21:29): read the logs for errors, warnings and mod loads, start a new game, move into the world and run 2 minutes. Judge pass 21:36: VERIFIED WITH CAVEATS on the 7 claims of this chat. Both caveats were fixed in HOUSE_RULES 46: an `[AI]` signature on the read-the-record rule, and the smoke rule trimmed to the owner's words. Outputs are in `KUMM/.work/judge/`. Then `make_manifest.py`, the release notes, the judge, and publication on the owner's word. **Plan 85 is lightweight for 0.3.0 (owner 21:39):** only copy-and-activate mods go in. Everything that needs editing and testing moves to the next version: the graphics comparison, `KrinikOblivionTweaks`, HUD numbers, spell deletion and the slow motions. 21:40–21:41: Glorious Holes of Oblivion stays (3.6.2 is the latest). ArmorSkillsx2 and block/sneak ×2 were added; the catalog now has full ru 570, full en 554 and unique 545 files. **Next chat:** install «Delete Spells - OBSE - ASI - Updated» 4934 (1.0.10, 2026-10-14; it replaces the stale 2440, owner 21:42), KillSlowMotion 3354 and Slow Motion Shortcut Wheel 1201 as they are, at their latest Nexus versions (owner 21:41: «поставил мод и забыл»; find versions via GraphQL `gameId` 7587 + `modId`). Smoke-check that OBSE loads Delete Spells. Then add the README and guide catalog rows for these 6 mods (3 skill, 3 spell/slow-motion). Two owner answers are owed (plan 84, the candidate check row of step 17). First, whether to keep Glorious Holes of Oblivion: I wrongly called it an Oblivion-gate visual mod, and it actually lets the player and enemies fight through bars. Second, Difficulty Slider Fixed: its Nexus page says it stopped working on Remastered 1.2+, so the smoke decides whether it stays. The catalog has 96 rows: 95 community mods in Russian, 88 in English, and Krinik's mods. Guide parity is 0/0 and the PDF has 25 pages. README and guide are local and not pushed.

**Chat of 2026-12-11 from 20:38 (Claude).** The owner accepted the README at 20:38 («ридми получился, отлично») and ordered the player guide rewritten by the CLASSES of his README remarks, with the launcher 0.3.0 and the pack 0.3.0 continuing in parallel. The classes К1–К12 and his row-by-row guide remarks (he reads the PDF live) are in [OblivionRemastered plan 82](../OblivionRemastered/plans/82_epic78_phase3_texts.md), «Классы замечаний» and «Замечания Николая при чтении руководства». The guide opens with the guard's line, RU «Ах, рад видеть тебя, гражданин!» (`LOC_RT_GREETING_0006fdc4_Oblivion_RESP1` in Segnetofaza's `Game.locres`) and EN «Ah, it's good to see you, citizen!». One helper rewrites `github/docs/guide/` (uncommitted); its result must be re-walked against every class before it is shown. README local edits are not pushed yet: armor rows 67–69 and step 1 with `KrinikOblivionLauncher_0.3.0.exe` and the game-folder advice. **Pack 0.3.0, plan 84 step 17а (owner 20:43):** every Rabbit's Real Lights mod goes into the full pack. Skingrad 5087, Wawnet Inn 4316 and West Weald Inn 4015 were downloaded to `_library/_downloads/batch9_rabbit_all_cities/`; all six RRL plugins have the single master `Oblivion.esm`. Step 17 part 2 is `tools/pack030/cook_and_catalog.py` with `additions_030.json`: the additions, the MagicLoader cooks for fixed ru, full en and full ru (scratch `KUMM/.work/pack030_scratch`, the stock pak copied once) and the new `catalog.json` 0.3.0.
**State 2026-12-11 21:02 +03:00.** Part 2 of the builder passed and is repeatable: two full runs gave the same `catalog.json` (`95904b55…`). The catalog has fixed en 36, fixed ru 52, full en 511 and full ru 527 files, 505 unique, 7.07 GB. The side files now live in `releases/0.3.0/Krinik_Oblivion_Mod_Pack_0_3_0.stage/`, because `make_manifest.py` ships everything in the build folder. The KUIPS «Как в Conan» screen now has «Играть» at the bottom right (owner 20:51–20:52), and the guide frame `docs/guide/img/launcher-ready.webp` was re-shot from it. The owner's mod-composition question was answered from `tools/pack030/mod_overlap.py` (plan 84, step 17в): five candidates have zero overlap. His choice of which to add, and of the multipliers, is open. **Next:** apply his choice, then `make_manifest.py`, then launcher steps 4–6 and the step 18 stand run. Verify the guide helper's report against classes К1–К13, then run a clean-instance read and show the guide.
**State 2026-12-11 21:18 +03:00 (context 72 %).** The guide is rewritten by the classes, and the helper's two passes are done: `github/docs/guide/` has 23 pages, catalog parity with the README is 0/0, and my sweep of the Russian part is clean. The PDF was opened for the owner at 21:09. His verdict and a clean-instance §7B read are owed. README local edits are not pushed. **The full pack (both languages) now also has:** RRL Skingrad, Wawnet Inn and West Weald Inn; Leveled Creature and Item Diversity; Difficulty Slider Fixed ×2.0; Valuable Clutter with `KOMP_ValuableClutter_UORP.esp` (`KUMM/tools/build-oblivion-clutter-patch.py`); Invisibility And Chameleon Visuals Fix; Passive Weapon Enchantment Recharging at 400 per day; Better Enchanting; Improved Alchemy 4X; Shades Repair ×5; White Ayleid Ruins 8k; Enhanced Tree Bark; GreenerGrass V4; Glorious Holes of Oblivion. The sources are `OblivionRemastered/_library/_patches/` and `tools/pack030/additions_030.json`. The catalog has full ru 567, full en 551 and unique 542 files, 7.62 GB. Fixed Vanilla is frozen (HOUSE_RULES 46). The intro movies are already blank 480-byte files, so Skip Intro Screens is not needed. **Open, plan 84:** step 17д, the owner's word on ArmorSkillsx2 and block/sneak ×2 and RainFPSFix (measure rain first); 17е, Resource HUD numbers on bars, rebuilt version-independent; 17ж, Delete Spells feature; 17з, the kill and wheel slow-motions reconciled; 17г, `KrinikOblivionTweaks` with Nirnroot chime ×4. The 17г reference sets `AkComponent.bOverrideAttenuationScalingFactor` and calls `SetAttenuationScalingFactor` on `BP_NirnrootPlant_C`. Make it event-driven, not `FindAllOf` every second; the class path is still to be found. 17и, graphics: the best combination of Lumen, Shaders Revised, View Distance and Fog, A Painted World, Shadows Reworked, Rabbit and Lumière, without the dull filter and with lighter fog. The owner's method (21:20): 5 scenes (panorama, forest, swamp, snowy mountains, city), each in its own weather, so five different weathers, at one time of day (owner 21:21: «5 сцен»), a 4K frame of each combination, and one HTML comparison page. The engine-settings table is done: `OblivionRemastered/researches/84i_graphics_cvars.md`, built by `tools/pack030/gfx_cvars.py`. Rabbit is the base. The axes are mid tone, eye adaptation, sky light and fog. The owner's decisions so far: no ReShade (A Painted World is out); Lumen's fog values go first (he dislikes the original's strong fog and dullness); the ray-tracing culling radius starts at 40000; FPS is measured for every combination. A helper is writing the catalog rows of the 15 new mods into both READMEs and syncing the guide; verify its report. Then run `make_manifest.py`, launcher steps 4–6 and the step 18 stand run.
KNOWLEDGE: Nexus API v2 GraphQL answers without a key; filtering by `modId` needs `gameId`, and Oblivion Remastered is 7587. The name filter is `mods(filter:{gameDomainName:[{value:"oblivionremastered"}], name:[{value:"X", op:WILDCARD}]})`.
KNOWLEDGE: MagicLoader 2.9b writes `MagicLoader_P.ucas/.utoc` differently on every cook, even with identical inputs, while `ML_LocRes_P.pak` and `MagicLoader_P.pak` are byte-stable (control cook 20:52, plan 84 step 17б). Oblivion Remastered's `Game.locres` sits in the legacy `OblivionRemastered-Windows.pak`, not in the IoStore container, so `repak list` finds it and `retoc list` does not. The text-language path is «Настройки → Интерфейс → Язык текста» / «Options → Interface → Text Language» (plan 82). Recorded in plans 82 and 84.

**Handover of the chat 2026-12-11 19:42–20:32 (Claude), closed at 86 % on the owner's word.** Done: the owner's decisions 19:46–20:32 recorded (epic 78 §3, plans 80, 82, 84); launcher 0.3.0 rewritten on the Conan launcher code (plan 84: steps 1, 2, 3 partly, 7/9 code; builds 272 KB); the clean white logo accepted (20:06) and placed in the game mod; KUIPS sheet re-shot with 0.3.0 samples; pack builder part 1 passed (493 files by content, 6.71 GB); D: cleanup 90 → 151 GB free; README rewritten by a helper and published with the owner's live corrections (public `91a8bf3` … `9cf444a`; the launcher file is named `KrinikOblivionLauncher_<version>.exe` — owner 20:34, plan 84 step 12a, the code rename of `SelfUpdate.ASSET` is owed); the bilingual guide PDF built by a helper (uncommitted). **The next chat, first, in order:** (1) read README.md line by line for calques and ad-speak the owner keeps catching (20:29–20:32: a five-mod sampler, «надолго вернуться», «Русская сборка даёт», a drawback said like an ad) — walk the claims §8, §10, §11 bans, then a clean-instance read §7B, fix, publish; (2) the guide PDF: the same walk and read, then commit `github/docs/guide/`; (3) the owner's verdicts owed: «Что даёт полная сборка» section, the three mods with caveats; (4) plan 84 step 17 part 2 — MagicLoader cooking for fixed-ru/full-ru/full-en, catalog 0.3.0, `make_manifest.py`; then step 18 on the stand; (5) find the rest of D: (≈ 79 GB short of the owner's «было 230»). Judge pass over this chat's claims was NOT run (context) — owed.
KNOWLEDGE: the three Upscayl upscales share one alpha (EXP-0652); a clean lint does not check the owner's content bans (EXP-0653); `rm-tree.mjs` takes folders only; the Oblivion exe carries no version — the copy is known by its SHA-256 (plan 84 step 3) — all recorded in EXPERIENCE.md, plans 82/84 and this STATUS.

**Texts, state 2026-12-11 20:31 +03:00.** README of KOMP published on the owner's word (20:28): public `91a8bf3` (it also carried the launcher's local commits), `0fdc382` (five-mod dusk paragraph removed, 20:29), `c8c5527` (Fixed Vanilla: higher FPS, far fewer lags and freezes by a deep engine rework — his wording), `4e04865` (thanks to the OblivionPerfFix authors and all mod authors, 20:30); each read back on GitHub. Open for the owner: «Что даёт полная сборка» (six themes) — keep, cut or one whole description; three mods with caveats (Quickbar, Bow Undraw, Resource HUD). The «Скачать» button 404s until `launcher-v0.3.0` exists. **Guide:** the helper rewrote `github/docs/guide/chapters.json`, `mods.json`, `render.cjs` → ONE bilingual PDF `docs/guide/Krinik_Oblivion_Mod_Pack_0.3.0_guide.pdf` (28 pages, title links «Русский» → p.2, «English» → p.16, catalog tables p.11/p.24, lint 0), new images in `docs/guide/img/`; NOT committed; opened for the owner at 20:31 (whether it showed on his screen is not confirmed). Owed before committing the guide: walk the claims §10–§11 bans one by one against the PDF (EXP-0653), the clean-instance read §7B for README and guide, the helper's gaps (launcher frames are KUIPS mockups, button labels to check against the final EXE, KrinikOblivionManager is row 1 in README but prose in the guide). The owner's order: close this chat at 85 %; both helpers have finished.


The 19:43 entry and the 20:19 closing order of the chat 2026-12-11 19:42–20:32 moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — STATUS bonsai trim, the 19:42–20:32 chat».
Launcher 0.3.0 (OblivionRemastered plan 84), state 2026-12-11 20:16 +03:00: steps 1, 2 (compiles), 3 (partly: found the stand copy, fingerprint, journal), 7/9 code (Conan's per-file assembly + the layout-map executor instead of install.ps1; builds 272 KB) — public repo LOCAL commits `6c46e9a`, `2b5eaf2`, `0e3903c`, `87515ab`. **Next, in order:** step 17 — the 0.3.0 pack builder `tools/pack030/build_pack.py` (full design in plan 84 step 17: rebuild the 0.1.0 folder from its manifest, every variant file into `payload/<sha256>`, the 16 files out of author archives at build time, MagicLoader cooking for fixed-ru/full-ru/full-en, new catalog 0.3.0, Conan's `make_manifest.py`, release mark `krinik-game: 1.512.105.0 sha256:bb14a12b…`); then step 18 — install each variant from a local feed on `D:\Games\Oblivion`; then 5 (window by the 0.2.0 look + the clean logo with its shadow) and 6 (install dialog). The owner (20:14): the launcher must not stand still while the texts are written. Parked for the owner's order of 20:07–20:08: README fully rewritten in simple, clean, native Russian with advertising/marketing language (not a technical list), and the user guide fully rewritten in simple, clear Russian — OblivionRemastered plan 82, taken now.

**2026-12-11 19:47 +03:00 — owner's decision (19:46): the KOMP launcher is REWRITTEN on the Conan launcher's base so the EXE weighs like Conan's (native .NET Framework 4.x via csc, 5.7 MB; KOMP 0.2.0 is .NET 10 self-contained + WebView2, 124 MB), and it LOOKS like the existing KOMP window (Ivory).** This supersedes the 19:31–19:32 "keep the KOMP base" rule (epic 78 §3 first row, §2 item 7). The MVP-boundary question of 19:44 is still unanswered. **19:48 — the rewritten launcher is version 0.3.0 and the per-file pack for it is 0.3.0** (supersedes 0.2.0; epic 78 §3). 19:51: download, update AND first install go per file by Conan's code (`KrinikConanDelta.cs`); the release carries the pack's own files, never the authors' multi-GB archives. **The work plan is [OblivionRemastered plan 84](../OblivionRemastered/plans/84_launcher_and_pack_030.md)** (20 steps, each with its Conan reference, player action, expected result, status); new code lives in `OblivionRemastered/github/KrinikOblivionLauncher/` (`python -I -X utf8 build.py`), step 1 passed 19:51; public repo local commit `6c46e9a` (Conan code copy + layout-map executor `KrinikOblivionInstall.cs`, compiles, functional run waits for the 0.3.0 pack). Owner 19:56: the pack and every update ship a layout map (`catalog.json`) the launcher only executes; 19:58–19:59: KUIPS is approximate — repeat the 0.2.0 look, correct the KUIPS sheet to it (step 4а: sheet re-shot 20:01 with 0.3.0 sample versions, 11 screens; `round-two.js` edit uncommitted). 20:01–20:04: one clean white logo — `OblivionRemastered/art/logos/KOMP_Logo_White_v1.png` (step 4б, EXP-0652), in-game `github/mods/KrinikOblivionManager/logo.png` 1140×504, uncommitted; shown to the owner in ImageGlass 20:04; open question to him: vector (potrace) now or after the launcher.



KNOWLEDGE: On the title screen ButtonLayout has opacity 0 even when visible; on menu entry the native row supplies intermediate opacity values. A PMv2-aware host alone does not set awareness for the separate CLR4 helper. Evidence and next checks are in plan 77. Test debt hook lists 14 inherited/tracked entries; DPI capture, transfer integration, collector and primary installation have functional evidence; the deferred face comparison still requires its own live run.

The December 10–11 notes on the 0.1.0 mod composition (research report, catalog, batches 7–8, charge ×2, skin patch, face comparison PARKED) and Codex's handover of 2026-12-11 moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — KOMP 0.1.0 composition notes and Codex's handover».
>
> The Svarog's Dream continuation (2026-12-05: quick wins, the second code review, bug 126's sailing warning) moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-05 — Svarog's Dream continuation guidance»; resume it from there when the owner returns to Svarog.

The 0.1.0 stop and the 0.2.0 launcher work of 2026-12-11 18:15–19:35 (superseded by the 0.3.0 rewrite at 19:46) moved verbatim to `PROJECT_HISTORY.md`, entry «2026-12-11 — KOMP 0.1.0 stop and the 0.2.0 launcher work, superseded by 0.3.0».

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

