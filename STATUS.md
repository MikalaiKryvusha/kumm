# KUMM — Current Status

**17 December 2026 00:52 Minsk · [OWNER] Addition for tomorrow.** Try Accurate Reflections separately alongside the three planned bow videos. The forwarded recommendation names 1.3.0 View Distance and Fog. Verify the file, requirements and actual screen-space settings before testing. If hardware Lumen is required, use it only for this comparison and a matching control without the mod. Compare the bow trail, bridge reflections, FPS and frame times. The [Niben trial](../OblivionRemastered/plans/103_native_graphics.md) tested only the radius command at 40000 and 65000 with fog unchanged. Keep 40000 in the pack. No installation or launch tonight.

**17 December 2026 00:35 Minsk · [OWNER] Tomorrow only.** Set hardware aside. Compare software Lumen without screen reflections against the same software profile with screen reflections. Sweep distance with both screen traces, scene colour sampling and SSR off. Check actual visual reach and frame cost given the earlier ×8–×128 plateau. Record three matched first-person videos from the game process in the background. Use the same camera movement so the visible bow crosses the water in frame, then stops. Compare stock, software without screen reflections, software with screen reflections. Inspect the water behind the moving silhouette and after it passes, synchronise playback and report trail duration, FPS and frame times. Save under the project. No recording yet.

**17 December 2026 00:28 Minsk · [OWNER] Deferred until tomorrow.** Find attractive reflections without screen-space assistance or a large FPS loss. Software Lumen is the chosen research target. No numeric FPS threshold has been chosen. Keep stock as the fallback. Screen candidates at the bridge, then verify missing elements and motion in other views, compare FPS and frame times against stock under matching conditions. Use background process capture. Run 274 remains the last game launch. Research is paused.

**17 December 2026 00:26 Minsk · [OWNER] Water correction.** The goal is to replace screen-space reflections. Keep stock as the control and current fallback. Both candidates must work independently of screen-space reflections. Verify ScreenTraces, DistantScreenTraces, SSR and screen colour sampling individually. Run 274's 36-frame gallery is diagnostic only. The requested full comparison without screen assistance remains open. The bridge sweep isolated Lumen screen traces, but software retained SSR.Quality 3 and SampleSceneColorAtHit 1. Do not treat those shots as proof of full independence.

**17 December 2026 · Handover.** [Standalone HTML](../OblivionRemastered/releases/0.5.0/comparison/water/run274/KOMP-water.html) opened in Chrome from the project directory. Desktop duplicate removed. [OWNER] Keep deliverables in the project folders. Do not copy to the desktop unless requested. Chrome offline passed 36 gallery views, 15 bridge details, 36 timing rows, split and zoom. Rebuild and check from KUMM with Python scripts pack.py and checkpack.py all in .work/komp112/water274. Water work closed. Continue the existing 0.5.0 NPC queue. Inherited tracker entries remain separate, check their linked reports before retesting. Local main already ahead by 109 commits before handover. No bulk push.

KNOWLEDGE: Run 274 below records why increasing distance alone cannot restore the tested reflections and why health alone misses visible combat overlays.

**17 December 2026 · [Run 274](testcases/reports/2026-12-17_komp_water274.md).** Keep stock. The [bridge series](../OblivionRemastered/releases/0.5.0/comparison/water/run274/bridge.html) shows no meaningful improvement from ×8 through ×128 without screen traces. Enabling both screen traces restored arch outlines but left incorrect reflections. [Three-mode comparison](../OblivionRemastered/releases/0.5.0/comparison/water/run274/three.html) uses ×8 with screen traces for both candidates. Game and portable OBS closed, stock restored, 58 user files and 674 installed files verified.

**16 December 2026 23:54 Minsk · [OWNER] Reflection acceptance.** Start both experimental profiles at TraceDistanceScale 8 and increase separately until the reflected scene contains the same visible elements as stock without black gaps. Verify on the bridge, tower, city and ruins at 07:00, 12:00 and 18:00. A higher setting alone cannot pass. Keep stock in the pack.

**16 December 2026 23:49 Minsk · [OWNER] KOMP water.** Keep stock reflections. Nikolai prefers the hardware look but rejects the current profile because the water under the bridge turns nearly black. In [run 273](testcases/reports/2026-12-16_komp050_water.md), bridge at noon, stock reflects all three arches. At 23:51 Nikolai classified BOTH experimental profiles (hardware and software ×4) as broken. Both are excluded from release consideration until corrected and retested. Both experimental profiles disable Lumen screen traces. Cause unconfirmed. If revisiting, isolate screen traces on hardware at this camera, then check other views and frame times.

**16 December 2026 23:18 Minsk · Final handover.** [The three-mode gallery](../OblivionRemastered/releases/0.5.0/comparison/water/three.html) supersedes the earlier two-mode comparison below. Opened locally. [Run 273](testcases/reports/2026-12-16_komp050_water.md) verified 36 timed 4K screenshots and measurements, same game PID and 10 s per mode per scene, 40.19 / 40.86 / 36.68 FPS. No game setting or override left changed. Game closed normally, originals checked. The comparison and choice of settings are separate. No decision to ship a preset or in-game switch. Next compare the moving silhouette at the lake if requested, then continue the existing NPC queue in branch 0.5.0.

Expedited Codex context handover above 90%. Continue the approved autonomous KOMP queue with no deadline from the next session. KUMM core parse and four core tests passed. 55 paths reported in the inherited wrapper test tracker at closure entry. Use the actual linked reports. KUMM local commits were not pushed en masse due to the pre-existing unrelated work. No test waiver. No outstanding game cleanup. RemoteLLM was restored with standalone Codex CLI, local ticket 10 only. Preserve the staged scope when resuming.

## 16 December, 22:58 Minsk · KOMP 0.5.0 handover

The [0.4.0 release](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.0) and launcher are live. Game closed normally after the water shoot. Full RU 9e3e85f9a3cf is intact, all 674 files checked and 58 saved files restored. No permanent graphics or driver change. The prior 0.4.0 candidate and old beta queue below are history.

Continue the existing owner-authorized /autoloop, no deadline or watchdog, in branch 0.5.0 of both Oblivion repositories. Stop when the approved queue is exhausted or the owner stops it. Preserve unrelated edits in all three trees. Call Nikolai by voice and open an interview for vision choices. Foreground demo, announce before closing, he can play and you read the log.

1. Show [water comparison](../OblivionRemastered/releases/0.5.0/comparison/water/compare.html). 12 pairs checked in the browser. Confirm owner's choice before making anything permanent. To isolate moving-hero trails, repeat a matching pan with and without screen traces, then compare DLSS K/M independently. Do not equate DLL version with active override. [Evidence, saves and paths](testcases/reports/2026-12-16_komp050_water.md).
2. Resume [NPC and item work](../OblivionRemastered/plans/140_epic139_phase1_birth.md) on the [published-base catalogue](testcases/reports/2026-12-16_komp050_actor268.md), not the superseded files. Numeric inputs prepared 24/24 before construction, still passive. Next verify destruction after interrupted publication, actual equipment and creation in the engine. First read the notebook 132_instances, 132_birth_paths and REMOTE.md. Keep prototype code out of main.
3. Use .work/komp-saves/lake-reflections-20261216-223233 and .work/komp-saves/lindai-20261216-223705. The lake loaded successfully. The ruins slot still needs a cold-load check. The game used .work/komp112/water272/photo-start.ps1 with a fresh backup and the photo script. Never reuse spent guards. See [194](bugs/194_komp_lindai_lake_travel.md). Avoid deliberate crash reproduction. Teleportation remains authorized. New KOMP test runs keep the owner's Q binding and original files. The one-second kill duration is approved for the next build, not in the published 0.4.0. Preserve the [deferred health bar request](ideas/oblivion/npc-health-occlusion.md).

KNOWLEDGE: see the linked reports. KUMM tracker records 55 old and new paths, including ran-via-wrapper scripts. Do not waive. Read the actual command evidence before any retest. Check the reviewed KUMM commits locally before considering a public push, as the preceding queue includes unrelated work.

**22:31 Minsk.** [OWNER] «да, замедление суппер, нравится». Full 0.5.0 kill slow motion is approved at 0.1 for one second. [Player test](.work/komp112/kill271/weather.log) showed 0.987 s between samples. Preserve the player's Q binding for magic. [OWNER] «а почему бы тебе в разных местах мира не посохраняться? чтобы каждый раз не в тюрьме начинать с телепортами?» Use named developer slots per location and a separate pre-entry test save for first births. Wait for water and assets to render. Do not send the player to CreatureGrove, which is a crowded test world. Use ICPrisonSewerExit01 for the lake. For joint tests the owner plays and the agent reads logs.

**22:17 Minsk.** [OWNER] «твои тесты в приоритете над моим баловством, я лишь чуть побегаю, но не хочу тебя отвлекать, если тебе нужно что-то тестить, предупреждай и закрывай игру». Warn by voice before taking back control or closing the game. A test of the 0.5.0 kill effect will halve its duration, preserving speed. [Next version](../OblivionRemastered/plans/139_EPIC_komp050.md). During the Lindai walk the native ammo indicator returned after equipping arrows again and showed 99+. No additional HUD mod installed.

**16 December 22:11 Minsk.** [OWNER] «можешь игру на передний план выодить. буду смотреть. что ты делаешь, интенесно)» · «если я там буду бегать - помешаю тебе?» Bring the game to foreground for demos. Tell Nikolai by voice when he can take control, leave his focus alone after the handoff, and warn before closing. Do not mix his walking session with a stationary benchmark.

**16 December 2026 21:55 Minsk · [Interrupted registrations](testcases/reports/2026-12-16_komp050_actor267.md).** 44 cases with a neighbor. Confirmed withdrawal is distinct from destruction. No claim of atomic registration or in-game delivery. The five LVLC roots of the previous trial lead to 46 creatures on the actual 0.4.0 base. Two nested lists omit LVLF. Next verify the release-derived input in both languages without restoring experimental plugins.

**16 December 2026 21:48 Minsk · 0.5.0 active.** [The revised release notes](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.0) and [player roadmap](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/blob/main/docs/releases/roadmap-0.5.0.ru.md) are live, commit 1f65abb, public assets unchanged. [Two inhabitants sharing the TES registries](testcases/reports/2026-12-16_komp050_actor266.md) have independent health in the isolated stand. Next establish safe interruption and refusal across both registrations. No combat or live birth claim.

**16 December 2026, 21:27 Minsk · [Krinik Oblivion Mod Pack 0.4.0](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.0) is Latest.** [Launcher](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.4.0) · [97 assets and both tags](testcases/reports/2026-12-16_komp040_rc1.md) · [English and Russian README](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack#english). Use the 0.5.0 branch in each Oblivion repository. [First handoff, isolated](testcases/reports/2026-12-16_komp050_actor265.md) landed in 361dc05. Next work covers two actors in the same native memory, the gap between registries and isolation of health and equipment. Do not mix the 263 catalogue from the private experiment with the released plugin order.

**16 December 2026 21:05–21:06 Minsk · /autoloop, queue mode.** [OWNER] «пусть оно грузится, ты посматривай, и параллельно работай над 0.5.0» · «работай автономно в аутолупе, компт в твоем распоряжении и игра тоже, всё для тестов и разработки» · «буду нужен, зови голосом, открывай интервью». No deadline, no watchdog. Run until the approved KOMP queue is empty, the owner stops it, or a context handover. Monitor the authorized pack upload while working on [first handoff](../OblivionRemastered/plans/140_epic139_phase1_birth.md), then the [0.5.0 queue](../OblivionRemastered/plans/139_EPIC_komp050.md). Use voice and the interview contour for owner decisions.

**16 December 2026, 20:50–20:57 Minsk.** [OWNER] «выпускаем релиз» authorizes 0.4.0 and its launcher. «давай верку 0.5.0 сделаем» · «и в ней продолжим то, над чем трудились - генератор NPC и дальше по твоему списку». Use branch `0.5.0` in both Oblivion repositories, starting with [NPC generation](../OblivionRemastered/plans/140_epic139_phase1_birth.md). Release source stays on public main. [Brand decisions](../OblivionRemastered/plans/86_EPIC_komp040.md). Launcher QA checks the embedded PDF against the current guide.

**16 December 2026, 20:18–20:19 Minsk · 0.4.0 scope frozen.** [OWNER] «Так и делаем» · «С дорожной картой и планами на 0.5.0». [Release cut](../OblivionRemastered/plans/86_EPIC_komp040.md) supersedes all earlier beta queues below. Ship completed changes only. Preserve experiments for 0.5.0, including the coupled leveling and NPC plugins. Update both GitHub READMEs, user manual and release notes following Conan 0.9.2. No publication authorized.

**Krinik Oblivion Mod Pack is the flagship.** Full RU 0.4.0 RC1 `9e3e85f9a3cf` is installed on the main machine, 674 files. [Candidate evidence](testcases/reports/2026-12-16_komp040_rc1.md) · [Player notes](../OblivionRemastered/github/docs/releases/0.4.0.ru.md) · [Next version](../OblivionRemastered/plans/139_EPIC_komp050.md). [Conan remains parked](games/ConanExiles/STATUS.md). Keep the 12 December export and ac7dd6c7c5c5 private trial as immutable build inputs. The earlier handovers below refer to the trial.

**16 December 2026, 01:26 Minsk · 0.4.0 autoloop handover.** [OWNER] «Продолжай делать сборку 0.4.0 к релизу» · «Работай автономно в автолупе». No deadline, no publication. Use the main installation. Game closed, current Full RU ac7dd6c7c5c5 installed. [262](testcases/reports/2026-12-16_komp040_actor262.md) prepared 25/31 members on real queries at hero 300 before the factory, with controlled draws and no property assignment. [263](testcases/reports/2026-12-16_komp040_actor263.md) adds archers, 26/31 offline only. Of the 59 reachable records 49 are supported inputs plus two separate wolf controls. Ten remain excluded. No release candidate. Keep experiments out of delivery. [Crew reload](bugs/193_komp_crew_reload.md) remains open.

**[OWNER] 16 December, 01:16–01:23.** [Four fifths](../OblivionRemastered/plans/132_EPIC_actor_levels.md#как-должна-ощущаться-встреча). Derive 80/20 directly from the notation, never estimate it from small encounters. «И это число 80 мы привяжем к нашему одному слайдеру сложности» · «Потом». Defer that task. Keep divisor 80 and existing difficulty settings. [264](testcases/reports/2026-12-16_komp040_actor264.md) checks code conformance only.

KNOWLEDGE: [EXP-0684 through 0686](EXPERIENCE.md) · [actor research](../OblivionRemastered/researches/132_birth_paths.md) · [chronicle](PROJECT_HISTORY.md#2026-12-16--private-creature-preparation-and-registry-isolation). Both registries can return an unfinished object. [247](testcases/reports/2026-12-15_komp040_actor247.md) demonstrates duplicate process membership. [257](testcases/reports/2026-12-16_komp040_actor257.md) checked 420 personal numeric inputs through real routines on emulated state. A private base must own its mutable spell list. Do not waive the shared testing ledger. It misses native tests launched through the compiler, scripts run by other scripts and loaded DLLs. Evidence and commands are in the individual test reports.

**15 December, 22:04 Minsk.** [OWNER] «Игра и комп в твоем рампоряжении» · «Можешь ставить в игру твои наработки и тестировать, я это приветствую и одобряю». Continue private 0.4.0 development directly in the owner's main installation, using protected test saves, normal Play and the developer remote under rules 47–48. No public release.

## Previous private beta work, now background for 0.5.0

**Save hazard.** In 239 FF000829 appeared on 30 distinct provisional allocations during load and then on the first new imp. Always require a qualified request and verified save identity. Do not bind a permanent UID to the first AllForms ID. The global code-test ledger includes previous scripts and the new native test sources. The C++ replay and observer were actually built and run (reports 238/239). The ledger does not infer a DLL run from desktop Play. Never waive unrelated items.

[OWNER] 15 December, 21:29 Minsk. «Продолжаем по 0.4.0 работать». Continue the approved autonomous 0.4.0 queue until exhausted, no time limit. Do not publish or push the private build. Use strict-code-review. One gpt-6.3-astra medium subagent at a time. Preserve existing source work in all three trees. Session milestones and earlier findings moved to [the chronicle](PROJECT_HISTORY.md#2026-12-15--actor-research-before-the-first-live-decisions).

**[OWNER] 20:10 Minsk.** «В ините параметры прописываются до создания экземпляра((». [Creation contract](../OblivionRemastered/plans/134_birth_contract.md). All initialization data including actual contents, stats and UID must exist before invoking the constructor. An observer getting an existing reference cannot be the generator. Record the earliest counterexample before doing any more downstream work. The previous trial was incorrectly expanded after its own evidence refuted the intended lifecycle.

**[OWNER] 15 December 19:35 Minsk.** «Хорошо, в 0.4.0 не трогаем их». Leave vanilla quest and story NPCs untouched in beta 0.4.0. [Scope and precedence](../OblivionRemastered/plans/132_EPIC_actor_levels.md). Ordinary mobs in quest locations remain eligible. The discussion of recording the level at quest acceptance did not authorize a change in this beta.

**Start here for NPCs and objects.** [Permanent Gamebryo / Unreal / Mainspring notebook](../OblivionRemastered/researches/132_instances.md) and [operating procedure](testcases/tools/komp-scene/REMOTE.md). [OWNER] 17:00 Minsk. The billion example was illustrative. Signed 16-bit levels suffice. Preserve the ordinary interface for mods where possible. [OWNER] 17:07. Keep verified internals, source, limitations and failed approaches in the notebook. Use the private rendered .html page, not a relative Markdown link. [Reader procedure](testcases/reports/2026-12-15_komp040_actor216.md#reader).

[OWNER] 15 December 14:03 Minsk. «ну тогда сразу делаем универсально» · «не ограничиваемся 255». [Universal growth](../OblivionRemastered/plans/132_EPIC_actor_levels.md) remains first. No temporary L255 limit for mobs. Check 255 → 256 and hero 300 / face 99 → creature 372 through a reload and the consumers. This is a decision, not a deployed fix.

[OWNER] 15:43 Minsk. «срать на совместимость! мы еще блять ничего толком не выпустили». No backward-compatibility requirement for 0.4.0 saves or generated records. The generator can drop the old layout and start a fresh campaign. Preserve actual user files. Verify a new save and reload within the candidate. See the [decision in the actor epic](../OblivionRemastered/plans/132_EPIC_actor_levels.md).

**KNOWLEDGE:** [House rule 34a](HOUSE_RULES.md) and [the agent's KUIPS approval register](plans/ui_approvals.md) cover every new UI change. Seven screens and five components are ready for review, not approved. Current run only, «Без вопросов в чате, без озвучки, только в чат текстом пиши». [Update](testcases/reports/2026-12-15_komp040_update198.md) on b917cbe9742a passed local 0.3.0 → 0.4.0 in all four profiles, old saves unknown. [Full EN/RU game](testcases/reports/2026-12-15_komp040_english199.md), [storm](testcases/reports/2026-12-15_komp040_storm189.md), [cast XP](testcases/reports/2026-12-15_komp040_magic190.md), [Frostcrag](testcases/reports/2026-12-15_komp040_tower192.md), [six round trips](testcases/reports/2026-12-15_komp040_cellars193.md), [flock](testcases/reports/2026-12-15_komp040_sheep194.md), [investment and Arkay](testcases/reports/2026-12-15_komp040_balance196.md). World conflicts and home purchases, fencing progression, long-distance meadow return and final release checks remain. No direct teleport to exterior ladder. [Earlier handovers](PROJECT_HISTORY.md).

**Other deliverables.** Disk snapshot and CSVs saved in `D:\REVISIONS` on 14 December. No further cleanup authorized there. No MIT added to KOMP. Conan license change pushed to public fe42f43 and private 650afbb. The public direct push reported bypass of a PR rule. Use a pull request in future. Earlier releases and third-party notices preserved.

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

- Read [188](bugs/188_komp_creature_stats.md), [contract 134](../OblivionRemastered/plans/134_birth_contract.md) and [design 135](../OblivionRemastered/plans/135_birth_design.md). Run `python -B -I -X utf8 testcases/tools/komp-scene/actor233/replay262.py` and the [263 build](testcases/reports/2026-12-16_komp040_actor263.md). The last live run is .work/komp112/actor262. Use a fresh directory for each guarded run. [260](testcases/reports/2026-12-16_komp040_actor260.md) tests manager memory and lifetimes. Extend the sanitizer suite to the latest catalogue.
- Next priority is first publication and rollback. Prove a single owner of both registrations despite an interrupted add, repeated response, recycled RefID and a populated low process list. Prove private mutable stats, spell and inventory ownership with the same UID through cold reload before switching on delivery. Require fresh independent review. Neither a late mutation nor a hidden actor meets 134.
- Resolve the remaining inputs (including NPCs, lich, script-specific roles, competing gear), eligibility, direct ACRE and ACHR, summons and resets. The additional SummonSkeleton3Hero in 262 has its own initiator. Production RNG and cold recovery are still missing. Keep quest and story NPCs untouched. The old 124 selector is still installed.
- Check every remaining path in [132](../OblivionRemastered/plans/132_EPIC_actor_levels.md), including high levels, skills, spells, equipment, drops, true combat, death, respawn, persistence and compatibility. Use vanilla simulation only. [136](../OblivionRemastered/plans/136_encounter_level.md) and [235](testcases/reports/2026-12-15_komp040_actor235.md) document why neither simple skip is approved. Measure our own handlers and run clean A–B–A. The original frame spike has no assigned cause.
- The private article is a static .html snapshot. Use node tools/komp-instances-reader.cjs --private-reader after editing the notebook or rebuilding the frontend. The original relative .md link was served as the RemoteLLM shell.

1. Continue [generation work](../OblivionRemastered/plans/140_epic139_phase1_birth.md) separately for 0.5.0. Repeat feature tests only after a material change or a regression. The 12 December export is a build input, not a release.

After beta, resume [plan 78](plans/78_komp_kiss.md) on the installed Full RU. [The first pass](testcases/reports/komp040_kiss78.md) used an older catalogue. Start with KrinikOblivionNPCManager.event. Compare repeated events with real phase changes and loads before moving a guard ahead of update. Then inspect KrinikOblivionManager.sync / syncMods and split the StatusEffectFix settle cost. Account for all our mods and integration changes, including the new code, record exclusions, compare accepted, rejected and repeated paths and verify frame cost under rule 7. The three earlier fixes do not close this review.

[Interview 055](interviews/interview_055_komp_visuals.md) Q1 has an owner answer. Q2 about the date fallback was shown and remains open. [Chameleon 227](testcases/reports/2026-12-15_komp040_chameleon227.md) measured ten settings. Retain the 100% candidate, seek slightly stronger body transmission without grain or excess distortion and preserve full stealth. [Enemy Threat dwell](ideas/oblivion/nexus-5805.md) is a 0.5.0 idea. Other open beta tasks include nine actual damage pairs, world, homes, trade, quests, balance, regressions, RU/EN Full and unchanged Fixed, final build, install and update. The owner reserves release approval.

2. [Gate weather](testcases/reports/2026-12-15_komp040_storm189.md) now uses the existing weather event. Run `python -B -I -X utf8 testcases/tools/komp040_storm189.py`. No forced gate closure. A rare overlap between two gates or a quest using the same preset remains untested.

3. Read [decisions](../OblivionRemastered/plans/104_after_review.md), [pack instructions](../OblivionRemastered/README.md) and [KISS findings](testcases/reports/komp040_kiss78.md). Run `python -B -I -X utf8 testcases/tools/komp040_main131.py` before touching the current receipt. The build needs both --full-runtime and --ring-sdk as shown in the pack README. Do not use the historical plan96 Preview/Restore, EndMenu, run120 or run121 wrappers on the active game. Use the launcher planner for the actual source and destination recipe. Put the Visual Studio Installer directory on the process PATH for vswhere.
4. [Extra slots](bugs/175_komp_empty_quickkey.md), [icons](bugs/179_komp_extra_slot_icon.md), [camera](testcases/reports/2026-12-15_komp040_camera_perf.md), [Russian names](bugs/185_komp_cyrillic_space.md) and [header](bugs/182_komp_inventory_header.md) passed targeted Full RU tests. Recheck the latest catalogue with `python -B -I -X utf8 testcases/tools/komp040_kiss78.py ../OblivionRemastered/_work/menu125-70336665c9c7/Krinik_Oblivion_Mod_Pack_0_4_0/catalog.json --lupa .work/komp112/prequip130/lua-test --optimized`. Controller and EN checks remain open. Old iconless assignments require reassignment. [Date](bugs/181_komp_clock_widget.md) remains in its original ~mods folder pending the interview.
5. [Magic XP](testcases/reports/2026-12-15_komp040_magic187.md) requires one award per completed cast, hit or miss. At 105 equal mana charges gave a tenfold difference in XP. [Cast award deployed](testcases/reports/2026-12-15_komp040_magic190.md). Use OpenStatsMenu. Never retry the invalid native observer in magic187a. [Difficulty](testcases/reports/2026-12-14_komp040_inventory116.md) needs nine true damage pairs per the table in research 102. One row first, two only if necessary. Test retirement of a pre-existing gate, reopening after seven days, remaining world and quest cases, both languages, packaging and stability.
6. Guarding tests. Always make a new backup. Treat the launch scripts under .work/komp112 as spent snapshots. [187](bugs/187_komp_benchmark_startup.md) requires the fresh manager ready line and a responsive window before the first probe. [180](bugs/180_komp_inventory_probe_hang.md) rules out unbounded reflected array walks. Use F9 with a guard instead of [direct quickload](bugs/186_komp_direct_quickload.md). Do not reproduce the crash probes in sibling bugs 09–13. Private work lives locally in the public KUMM tree. Do not push this branch before release authorization.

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

