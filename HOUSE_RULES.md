# House rules — KUMM

> The project's local rules (tier 4 of the document taxonomy, `AGENT_GUIDE.md`). A rule is a statement: the agent trusts it and follows it.
> The owner's verbatim words behind every rule live in `PROJECT_HISTORY.md` — the entry 2026-11-10 01:55 holds this file as it stood with them, older
> entries hold the rest; here each rule carries only `[OWNER] <date>`. Stands, routes and tools — `HOUSE_RULES_REFERENCE.md`: open it by search when a
> task touches that place. The guard `tools/hooks/guide-no-raw-voice.mjs` keeps this file free of quotes; a line of data (a UI string, a term, a spoken
> phrase) carries `verbatim-ok:`.

## 1. Rules (The owner's standing rules)

**All KOMP work starts with [rule 62](#kriniks-commission).**

Before each operation, open its linked **Details** section by heading. Read only the sections the operation needs. They preserve the instructions, exceptions and decision sources behind the short rules. Keep a rule here and its procedure in the reference. For KOMP game work read 7, 11, 46–49 and 52 as applicable. Rules 6 and 16a apply to Conan, never to the owner’s Oblivion saves.

**Evidence for every project conclusion.** State only observable, verifiable facts as findings. Keep a reproducible check or source. Identify hypotheses and unresolved points explicitly. Resolve conflicts between the instrument and observed behaviour before accepting a result. For visual details use full-resolution crops or a closer capture when the overview is insufficient.

[OWNER] 2026-12-15 01:35–01:36 Minsk · verbatim in commit 0135319b, PROJECT_HISTORY.md, Visual evidence and image formats.

**System drive C:** Put project tools, game copies, dependencies downloaded by the agent, build outputs and test data on the designated work drive. Direct temporary files to the project scratch directory. The explicit cleanup of the old C: face-comparison stand on 11 December 2026 authorizes removal of that stand. `[OWNER]` 2026-12-11 10:47 +03:00 (recorded by a Codex session; the owner's verbatim is not in the repository, and on 2026-12-20 12:56 he asked who had forbidden installing on C:).
**Debugging tools are installed whenever a task needs them, C: included:** a debugger (WinDbg / cdb), procdump, symbol and dump readers, profilers. Install them through `winget` or the vendor's installer, check the version, and add one line to `HOUSE_RULES_REFERENCE.md` §6. `[OWNER]` 2026-12-20 12:57 · verbatim in `bugs/202_komp_load_hang.md`.

1. Write code comments, docstrings and internal technical documents in English. Use Russian in chat, voice and owner-facing materials. Preserve quotations and localized strings. Follow the bilingual product standard for public copy. [Details](HOUSE_RULES_REFERENCE.md#rule-1).

2. Record facts immediately in their responsible document. Update the game and project maps in the same change. A reusable lesson belongs in EXPERIENCE.md. [Details](HOUSE_RULES_REFERENCE.md#rule-2).

3. **A rule is written as a statement, and only genuinely important and critical instructions are written.** What to do — in steps. No
   rationale, no history, no quotes: a rule's history and the owner's words go to `PROJECT_HISTORY.md`.

    3a. **A job for one time never becomes a rule.** What is ordered for one release, one day or one case stands in its plan with the day it ends, and leaves the documents on that day. A guide that every chat reads carries only what holds for every chat. Whoever meets an order that has outlived its reason takes it out and says so to KRINIK. [OWNER] 1 January 2027 21:46 Minsk · [His words](PROJECT_HISTORY.md#one-time-jobs). <!-- attribution-ok: his words stand in the linked entry -->

4. Record new smoke tests on video, always including UI runs. Review the recording and retain evidence in the run report. Film the runs of a new feature so that they can serve the release notes, a release does not wait for a shoot of its own. [Details](HOUSE_RULES_REFERENCE.md#rule-4). 🔴 **Stills and GIFs for the release notes are taken along the way, and only with Nikolai's own graphics settings, water reflections by rays.** The rays are a part of the pack since 0.5.0, a row of the menu of graphics, his word of 15:02. A picture with SSR never goes into the notes, the README or the guide. Before a shoot read `r.Lumen.Reflections.Allow` 1 and `r.Lumen.HardwareRayTracing` 1 in the running game. [OWNER] 25 December 2026 15:01 Minsk (written down by the coordinator of that hour, his wording is not in the repository) <!-- attribution-ok: the missing wording is named, his word of 15:02 on the same matter stands in PROJECT_HISTORY.md -->

    **Select release media during development and playtesting.** Before leaving a player-visible scene, inspect the actual test pictures or footage for accuracy and beauty. Keep the best source for its release note or improve the framing now. Follow the [same-run checklist](HOUSE_RULES_REFERENCE.md#rule-4) even for a new runner. [OWNER] 28 December 2026 21:39 Minsk · [decision](PROJECT_HISTORY.md#28-december-2026--media-during-testing-and-confirmed-scope). <!-- attribution-ok: original request in the linked entry -->

    4a. **No commit of the pack without its picture, a machine holds this.** A `feat` or `fix` a player sees ends with `Media: <file that lies there>`, `Media: none, <why>` or `Media: wait, <the run that films it>`. One debt at a time, paid by a commit with `Media-for: <sha> <file>`. The guard is `tools/hooks/media-gate.mjs`, commit-msg in both pack repositories and Stop in KUMM. A new clone gets it by `media-gate.mjs install <repository>`. Never pass it by. [OWNER] 27 December 2026 12:59 Minsk <!-- attribution-ok: his words stand in the release checklist -->

5. **Helpers are chats of their own in RemoteLLM,** where the owner sees them in his list, as many as he has named: `node tools/open_chat.mjs <prompt file> <title in quotation marks>`, the prompt begins with `resume`, names the coordinator, the folder and branch, the works in order and whom to write to. No Agent tool for such work: it is invisible to him and ends with the chat of the coordinator. **The strict auditor is such a chat too,** a fresh one for every round, and not a subagent: in the rounds of 0.6.0 the chats found many faults the subagents before them had not. [OWNER] 2 January 2027 09:20 Minsk · [His words](PROJECT_HISTORY.md#audit-is-a-chat). <!-- attribution-ok: his words stand in the linked entry --> [OWNER] 25 December 2026 13:56 Minsk · verbatim in STATUS.md. <!-- attribution-ok: his words stand in STATUS.md --> **Without his word at most one helper (Agent, workflow) at a time.** Cut big work into pieces and queue them; a second helper waits until the first has
   finished. Helpers spend the owner's tokens: late in a long chat the work is done inline. `[OWNER]` 2026-12-12 01:05 +03:00 (two helpers were
   running on the launcher) · the verbatim lives in KUMM STATUS.md, the line of 2026-12-12 on the launcher rework.

   **The coordinator always works in a pair with one Codex helper.** 1. At the entry write to the one who is there. 2. When he closes his chat, open the next one in the same hour, by tools/open_chat.mjs, with his handover folder in the prompt. 3. The two write to one another at every step. [OWNER] 2 January 2027 21:40 Minsk · [His words](PROJECT_HISTORY.md#always-a-codex-partner). <!-- attribution-ok: his words stand in the linked entry -->

   **Every RemoteLLM helper works autonomously for its context window.** Use the mandatory launch settings below and verify them before sending work. Each helper reports to the current coordinator at acceptance, during progress, on blockers and at handover. Continue the queue and independent work without stopping between assignments. Follow the [Codex context thresholds](AGENT_GUIDE.md) in that helper's thread. At the soft threshold run the full `/end-chat-soft` procedure while space remains, send the private handover and leave the board. Respect an explicit stop. Only the coordinator arranges succession. [OWNER] 28 December 2026 10:13 Minsk · [Autonomous helpers](PROJECT_HISTORY.md#28-december-2026--autonomous-helpers). <!-- attribution-ok: verbatim in PROJECT_HISTORY.md under Autonomous helpers -->

   **Develop separate parts of the order concurrently.** Follow [independent assignments](TEAM_CONSTITUTION.md#independent-assignments). Choose distinct deliverables for all active seats. Keep each mod with one implementer. Resolve any overlap before continuing. [Owner decision](PROJECT_HISTORY.md#29-december-2026--parallel-development-of-different-mods).

   **Keep programming work ready for every active helper.** Give the current change and a second independent coding or test task with owned files and a check. Ask for the next request before the queue runs dry. During a game run, helpers can still write code and prepare tests. Release the restriction on heavy tests promptly at exit. Before taking the next step after an idle notice, verify the live chats, assign useful work through send_message and confirm delivery. Respect explicit stops and each helper's own context cutoff. [Owner correction](PROJECT_HISTORY.md#29-december-2026--coordinator-assignments) · [project hook and checks](testcases/TC_coordinator_work.md).

   **Answer a peer's direct question promptly when it reaches you.** If the owner sees an unanswered question during a long turn, check the current chat's incoming queue and answer the sender directly. Do not use late notices to restart a stopped helper. [Owner decision, 26 December](PROJECT_HISTORY.md#26-december-2026--private-helper-handover-and-peer-replies).

   **Each helper saves its own handover.** The KUMM launcher assigns the two handover files in .work/handovers/<chat-id>/ before delivering a helper's first assignment. Follow the folder printed by --begin-handoff. Leave the coordinator's root status and farewell alone. Only the coordinator writes the shared handover. [Local KAIF correction](bugs/KAIF/47_codex_helper_handoff.md).

   **Keep in touch through RemoteLLM.** The coordinator and each helper use `list_chats` to identify their counterpart and `send_message` to exchange progress on their respective tasks. Confirm the assignment at the start, share findings and next steps regularly during work, and report blockers or overlapping changes immediately. The coordinator consolidates results and speaks to the owner. [OWNER] 26 December 2026 12:11–12:12 Minsk · [Team communication in RemoteLLM](PROJECT_HISTORY.md#26-december-2026--team-communication-in-remotellm). <!-- attribution-ok: verbatim in PROJECT_HISTORY.md under Team communication in RemoteLLM -->

   **Claude Opus 5.6 with Auto and xhigh may lead a shift.** Apply KRINIK's choice at the scheduled handover. A model preference alone never triggers early closure. Manual and automatic successors keep the current engine by default. Both profiles below require Auto and xhigh for coordinators, successors, helpers and reviewers. [Owner decision](PROJECT_HISTORY.md#1-january-2027--shift-engine).
   1. For Codex require `gpt-6.3-astra`, `effort: xhigh` and RemoteLLM `full-access` with both `fullAuto: true` and `fullAccess: true`. The project-only mode is forbidden. Never inherit a lower setting.
   2. For every authorized Claude launch require Opus 5.6 (`claude-opus-5-6`), `effort: xhigh` and `permissionMode: auto`. Verify the resolved model behind the alias. Never accept another version, effort or mode.
   3. Confirm active project, engine, model, effort and the engine-specific Auto settings on the new chat before the first assignment. Refuse deferred or missing settings, report the failure and leave the assignment unsent. Never fall back to another profile or open a second chat on uncertain delivery.
   4. Check actual access separately. The launch rule does not authorize a release, a publication or changes to the owner's data.

   [OWNER] 28 December 2026 16:05–16:10 Minsk · [Required launch settings](PROJECT_HISTORY.md#28-december-2026--required-astra-launch-settings). <!-- attribution-ok: verbatim in PROJECT_HISTORY.md under Required Astra launch settings -->

   **Ask the active coordinator for work before going idle.** At each handoff, continue the next queued assignment immediately. If the queue is empty, check the current status, assigned plan and open bugs for independent work within scope. When none remains, use RemoteLLM `send_message` to ask the current coordinator for another assignment in the same turn. Include what you finished, what you checked and any candidate task. A one-line delivery can include the request. A bare ready, a board update or a final chat reply alone does not deliver it. Check delivery. If it fails, find the active successor with `list_chats`, retry there and report any unresolved delivery failure. Respect an explicit stop. [OWNER] 27 December 2026 21:29 Minsk · PROJECT_HISTORY.md, A seat without work. <!-- attribution-ok: his words stand in that entry -->

   **The coordinator actively manages each helper.** Assign a clear scope and acceptance criteria, track progress and blockers, and queue the next independent task before the current one ends. Check availability between your own steps and during long runs. Resolve blockers or reassign work promptly. Verify and integrate each result. If no useful work remains, report the helper as available. **No helper stands without work:** behind every letter of a helper look at `list_chats`, an idle seat gets its next work in that step, and it goes out by `send_message`, never as the answer that ends a turn, EXP-0912. [OWNER] 27 December 2026 19:05 Minsk · verbatim in EXPERIENCE.md, EXP-0912. <!-- attribution-ok: his words stand in that entry --> **Nobody waits for a letter.** A letter comes by itself, into the middle of the work too. 1. Whoever has asked for something takes the next independent work in the same step. 2. A step that hangs on a letter is written down as a step, the work beside it goes on. 3. A turn never ends on waiting for a letter, `autonomy-guard.mjs` refuses it. 4. No work is left in STATUS.md, the plan and the open bugs: tell the coordinator that the seat is free and what was looked through. The pause then says so, the guard names the word. [OWNER] 27 December 2026 20:22 Minsk · verbatim in EXPERIENCE.md, EXP-0915. <!-- attribution-ok: his words stand in that entry --> [OWNER] 26 December 2026 12:38–12:39 Minsk · [Team communication in RemoteLLM](PROJECT_HISTORY.md#26-december-2026--team-communication-in-remotellm). <!-- attribution-ok: verbatim in PROJECT_HISTORY.md under Team communication in RemoteLLM -->

6. **Saves during development are the agent's to use freely.** The owner does not play the Conan build for progress: load, overwrite, break and
   delete the game save and the mods' saves (`Saved/Game_0.db`, `Saved/SaveGames/*.sav`, `Saved/KrinikSettings.lua`) as a test needs — no copy before a run,
   no restore after it, no question to the owner. A save that broke world entry is a stand to repair (`_config/save-restore.sh` from any copy).
   `[OWNER]` 2026-11-01 08:47.

7. **Protect FPS, frame time and the game thread in KUMM and every game and mod pack project.** This applies to every mod, including menu code. Use native events and animations, keep blocking I/O and unnecessary work off the game thread, and measure the cost on the actual player path.
   [OWNER] 2026-12-14 22:58 Minsk · verbatim in PROJECT_HISTORY.md, Mod performance and owner test main. <!-- attribution-ok: original wording archived under the dated heading -->
   **The least work of the processor that still gives the wanted behaviour, for every mod of the pack.** 1. Before the code write down two or three ways to the same behaviour with the work of each: how often it asks, what one question costs. Take the cheapest that keeps the logic whole. 2. First use what the game has already found out, then ask rarely, then ask only where the answer can change. 3. A strong logic is never made poorer to save work. 4. The note of the mod names its cost in microseconds and questions in a minute. [OWNER] 2 January 2027 18:38 Minsk · [His words](PROJECT_HISTORY.md#least-work). <!-- attribution-ok: his words stand in the linked entry -->
   **UE5 default.** Stand still for at least 30 seconds in the loaded world at the measurement start, after positioning and setting conditions. Keep that interval outside the measured movement. Menu waits and shader compilation alone do not count. For Oblivion LTSharpe Showcase use [the project runner](tools/komp_showcase.py), which derives the scene from the selected kit and checks actual hold time. Do not compare results with a short hold or an explicit interference warning. [Owner decision](PROJECT_HISTORY.md#2026-12-20--ue5-static-warm-up).
   **The mods of the pack must not cost the pack its smoothness.** A mod that places things or living creatures outdoors flies a measured lap at the pace of a hero with it and without it before it enters a pack, `.work/coord56/laps.py` shows how. Frames, hitches and frames over 50 ms go to KRINIK before his decision. [OWNER] 1 January 2027 03:37 Minsk · [His words](PROJECT_HISTORY.md#pacing-goes-into-060). <!-- attribution-ok: his words stand in the linked entry -->
   Work on the game thread — on a game event, never by timer polling; scene searches (`FindAllOf`,
   `FindFirstOf`, widget walks) — no more often than an event and never in a per-frame loop. A mod measures itself: `os.clock` around its
   handlers, the sum and the worst call to its log once a minute. Accepting an edit — an A-B-A flight: median `MsCPUBusy` and stutters no
   worse than without the mod. The budget — `MASTER_PLAN.md`.
   Measure our own handlers first. Report count, sum and worst call separately from the whole frame. Compare the same player path with and without the change. Attribute a stall only when the evidence identifies its cause.
   [OWNER] 2026-12-15 22:08 Minsk · verbatim in commit d1c20229, PROJECT_HISTORY.md, Cost of our game calls.

8. Fix third-party mods at the source, using their own settings or native mechanisms first. Keep repeatable patch scripts and credit the original author. [Details](HOUSE_RULES_REFERENCE.md#rule-8).

9. **A crash-report window is removed at once.** The game crashed in my run → `Get-Process CrashReportClient | Select Id, StartTime,
   MainWindowTitle` → `Stop-Process -Id <PID>` (by PID, never by name; a hung game — also by PID). The run report carries the line
   «окно отчёта о падении закрыто, PID …». <!-- verbatim-ok: the report line plans 36 and 41 quote -->

10. **No effort estimates in epics and plans — neither hours nor chats.** Plans carry steps, gates and acceptance, never a duration. `[OWNER]` 2026-11-01 13:36
    (supersedes the hours-estimate rule of 2026-10-2x).

11. Prepare an interference-free test stand. Before a run read the full setup and measurement procedure, including 5a and 6a–6d. Take the machine lock in §2. Use a still scene for timings, separate profiler runs and matched A/B capture.
    Standing authorization covers testing our published launchers on this Windows machine in a disposable folder on a private desktop. Check release identity and local Defender first. Protect user files. Publication requires its own authorization. [Details](HOUSE_RULES_REFERENCE.md#rule-11).

12. **The agent installs a CLI tool it needs by itself** (`winget`, `pip install --user`, `npm i -g`, `cargo install`), checks it by its
    version and writes one line into the reference.

13. Speak progress for every task, including KOMP, after findings and changes of direction and at least every five minutes. Repeat the spoken update in chat. Read D:/work/_devtools/silero_tts/VOICE_RULES.md and the linked procedure first. Do not go more than five minutes without an update. A film or music of his is no reason to stay silent. [OWNER] 2026-12-23 23:22 Minsk · verbatim in PROJECT_HISTORY.md, Voice during a film. <!-- attribution-ok: his words stand in that entry --> Use only its Silero engine. Every phrase introduces the project once, its name spelled letter by letter as VOICE_RULES.md, rule 2, writes it. Write the phrase file by a call of its own before the one that plays it, the guard reads it in between. [OWNER] 2026-12-27 17:02 Minsk · PROJECT_HISTORY.md, A status question. <!-- attribution-ok: his words stand in that entry --> Save the Cyrillic phrase under voice/, mark the stress in Oblivion, and verify the soft voice output and exit status. [Details](HOUSE_RULES_REFERENCE.md#rule-13).

14. Name the task and what the player sees before any number. Answer status questions with the task first. Give short, concrete points. The first message holds the whole report: done, in work, next, what is wanted of him. Never a notice that a report will follow, commits come after it. His question what a mod or a thing is gets its whole description in the same message: what it is, where it stands, what is inside, who is there, how a player gets it, what we changed, and the stills there are on his phone page. A question is closed by the answer he has read, never by a note in a document, a coordinator who closes hands every unanswered one over. [OWNER] 2026-12-27 16:40 Minsk · verbatim in ideas/oblivion/nexus-1797.md. <!-- attribution-ok: his words stand in that card --> [OWNER] 2026-12-27 15:57 Minsk · PROJECT_HISTORY.md, A status question. <!-- attribution-ok: his words stand in that entry --> [Details](HOUSE_RULES_REFERENCE.md#rule-14).

    **Name the version KRINIK gets.** Say that a thing goes into 0.6.0, never into a trial build or into the next one, he reads that as put off. [OWNER] 1 January 2027 20:12 Minsk · [His words](PROJECT_HISTORY.md#version-named-to-him). <!-- attribution-ok: his words stand in the linked entry -->

    **Report at the scale of the work.** At the cadence of rule 13, group routine steps into one outcome for Nikolai, a change to the release outlook or a decision he needs to make. Keep diagnostic steps, retries and inventories in the report. Answer direct questions immediately. When the owner redirects attention, update the active queue and the next report together. [Owner correction](PROJECT_HISTORY.md#28-december-2026--scope-of-the-storage-check).

    **KOMP status goes straight into chat for KRINIK.** Lead with what he has and can do, then give short points in a compact table. Pair each row with a colored emoji and a plain status label. Use 🟢 for a verified result, 🟡 for partial or pending verification and 🔴 for missing or unsafe behavior. Flag anything he should avoid. Keep release readiness separate. Omit internal identifiers, process details and document links unless requested. [Owner request, 18:49](PROJECT_HISTORY.md#28-december-2026--scope-of-the-storage-check).

15. **The agent works only inside its project folder and cleans up after itself.** Working files live in `D:\work\ai_sandbox\KUMM\.work\<topic>\`
    (git-ignored); the processes' temp folder is `.work\tmp`, set in EVERY command that makes temp files (`TEMP='D:\work\ai_sandbox\KUMM\.work\tmp' TMP=… <cmd>`;
    the pack's tools — its `_scratch`): the harness overrides `TEMP` / `TMP` / `TMPDIR` of its shells, the `env` of `.claude/settings.local.json` does not reach
    them (checked 2026-11-13 21:1x). The harness's own temp (its scratchpad, background-task output) follows the Windows USER `TEMP` — `F:\Temp` since 2026-11-13
    22:4x (dossier row `TEMP`), never `D:\Temp`. `D:\Temp` is the owner's folder: the agent never writes, reads or deletes there — not even the harness scratchpad
    that lives under it. When a piece of work is done (committed, shipped), delete its heavy working files at once, file by file: unpacks, copies of paks,
    frames, builds. What a later chat needs goes into a repository (STATUS, `plans/`, `researches/`, the pack), never into `.work\`. **Heavy video lies on F,** in `F:/ai_sandbox/KUMM_TEMP/<topic>/`, one common folder for all of it, never beside it and never in the root of F, its README.md names what may go. `[OWNER]` 2026-12-27 11:16 to 11:19 +03:00 · PROJECT_HISTORY.md, Film 4 and the place of heavy video. A work tree outside
    `.work\` (`_paksview-*`, `_text-extract-*`) is named in STATUS with its size and the task that needs it; when the task closes, the tree goes.
    Explicit garbage of the agent's own work (a stale stand, a build, an unpack, frames, logs under `KUMM\.work\` or the pack's `_scratch\`) is deleted at once
    without asking, by `node ConanExiles/_config/rm-tree.mjs <dir>`; the auto-mode classifier allows exactly this (`.claude/settings.local.json` → `autoMode.allow`).
    The permission matches one written form only, so the command is sent alone in its tool call, with absolute `D:/` paths:
    `node D:/work/ai_sandbox/ConanExiles/_config/rm-tree.mjs D:/work/ai_sandbox/KUMM/.work/<dir> …` — no `/d/…` spelling, no relative path, no pipe or second command
    after it (each of them made the classifier refuse the cleanup twice on 2026-11-20). Cleaning up is the agent's duty; a refusal is fixed by the form, never handed to the owner.
    `[OWNER]` 2026-11-13 18:57 · verbatim in `PROJECT_HISTORY.md` entry 2026-11-13 18:57 · 2026-11-18 19:19–19:20 (entry 2026-11-18 19:2x) · 2026-11-20 16:50–16:51 (entry 2026-11-20 16:50).

16. Use the last requested foreground or background route and check for a running copy before launching. Follow 16a for Conan and 47 for KOMP. [Details](HOUSE_RULES_REFERENCE.md#rule-16).
    **Until 7 January 2027 the main screen and the whole computer are ours.** KRINIK is away from it. Games and editors stand in front without a warning to him, the machine lock and the protection of his data stay. From 7 January on the usual order holds again. [OWNER] 30 December 2026 20:45 Minsk · [His words](PROJECT_HISTORY.md#screen-until-7-january). <!-- attribution-ok: his words stand in the linked entry -->

17. Verify UI by eye at 720p, 1080p, 2K and 4K. Check readability, scaling and controls against the approved design. [Details](HOUSE_RULES_REFERENCE.md#rule-17).

18. **File and folder names we create — English letters, digits and underscores only: no spaces, no Cyrillic, no hyphens.** `collect_report.cmd`,
    `uninstall_krinik_build.cmd`, `_kumm_backup`. The text INSIDE a file stays Russian where the player reads it. Older names are renamed when touched;
    existing hyphenated names of tools and mods (`Deploy-ModPack.ps1`, `ConanCameraControl`) wait for the owner's word. `[OWNER]` 2026-10-31 16:09.

19. Name our mods Krinik… and check the existing responsibility list before adding a mod or an engine fix. [Details](HOUSE_RULES_REFERENCE.md#rule-19).

20. **A fix updates every place that describes the fixed thing — in the same commit.** The user guide (`ConanExiles/docs/guide/guide-3.0.1.html`), bug 64's
    item, plan 36's W row, the mod's notes: a fix that leaves a stale line anywhere is not done. Nothing is copied from an older document without checking it
    against bug 64 / plan 36 first. `[OWNER]` 2026-10-31 17:49.

21. Use «шкала» for the slider control in Russian build text. <!-- verbatim-ok: UI term --> [Details](HOUSE_RULES_REFERENCE.md#rule-21).

22. Give author_links.txt its own links section, separate from feedback and contacts. [Details](HOUSE_RULES_REFERENCE.md#rule-22).

23. **A mockup never passes a wish for a working thing.** Every row, button and option on a mockup the owner sees carries its status on the mockup itself:
    «работает» (code exists and was seen in game) · «нет механики — будет сделано» · «нет механики — предложение». Building a window from an accepted mockup, the <!-- verbatim-ok: the three status labels as the mockup shows them -->
    report lists every mockup element NOT carried into the game and why — nothing is dropped silently. `[OWNER]` 2026-11-01 13:25 (plan 39 D5).

24. Identify the cause before editing. Trace the game behavior and competing owners. Fix it at the responsible layer. [Details](HOUSE_RULES_REFERENCE.md#rule-24).

25. For Conan keep only the four approved parts of the build. The clean original is copy-only. Never install, write, link or run in it. Check the game-specific storage rules and rule 54 before cleanup. [Details](HOUSE_RULES_REFERENCE.md#rule-25).

26. **The launcher: after «Играть» the window stays with «Отмена» until the window of the game is there, then it closes by itself; «Удалить сборку» keeps the launcher open** (it swaps back to «Установить сборку» when <!-- verbatim-ok: the launcher's button labels -->
    the uninstaller's window closes). The window that stays belongs to Oblivion from 0.6.0 on, [epic 84](plans/84_EPIC_launcher060.md), the Conan launcher closes at once.
    `[OWNER]` 2026-11-02 08:35–08:36 · 2026-12-26 22:14.

27. Reconcile all mods using researches/mod-reconciliation/GUIDE.md. Read the protocol and existing findings before work on compatibility. [Details](HOUSE_RULES_REFERENCE.md#rule-27).

28. Test crashes through active gameplay. KOMP follows 46c for incident diagnosis and short positive smoke. [Details](HOUSE_RULES_REFERENCE.md#rule-28).

29. Confirm the game is alive at each step. End the test series on process loss or a failed remote command. Close only the matching crash reporter and read fresh logs. [Details](HOUSE_RULES_REFERENCE.md#rule-29).

30. **CANCELLED 2026-11-20 19:37 by the owner: no rule about a busy keyboard or mouse holds the agent's real input or a game in front.** The hook
    `owner-presence.mjs` is unwired, the idle guards of `mouse-seq.ps1` and `input.ps1` are removed. `[OWNER]` 2026-11-20 19:37 · `PROJECT_HISTORY.md` entry
    2026-11-20 19:37. The former procedure is archived in [project history](PROJECT_HISTORY.md#withdrawn-input-procedure).

31. **Use one independent reviewer once for a large completed batch. For a strict audit he is a chat of his own,** opened by `node tools/open_chat.mjs <order> "Строгий аудит · … · auditNN"`. <!-- verbatim-ok: the title of the chat --> His order names the candidate by its digest, the commits, what earlier rounds have read, the boundary line of AGENT_GUIDE.md and his folder .work/auditNN, .work/coord74/audit_prompt10.md is a pattern. [His words](PROJECT_HISTORY.md#audit-is-a-chat). The primary agent checks the plan before implementation. Give the reviewer the plan, complete change and test evidence together. Collect findings in one report. The primary agent verifies, corrects and retests them. Before implementation check inputs, conflicts, observable outcomes, boundaries, failures, retries, cost and exclusions. Update the cases when scope changes. Explain rejected findings and record the actual review coverage and how corrections were verified. Do not spawn reviewers for individual commits, small fixes or follow-up rounds on the same batch. [Owner decision, 20 December 2026](PROJECT_HISTORY.md#2026-12-20--one-reviewer-per-large-batch).
    As part of the same code review, use the comments to identify claims about behavior. Challenge the code with real callers, boundary cases and failures. Compare observed behavior with the requirement. A comment is a claim, never evidence. Test status describes the implementation. [Owner decision, 20 December 2026](PROJECT_HISTORY.md#2026-12-20--verify-code-comments).

32. Present an explained comparison on one local HTML page. Caption each frame, open the page and verify the result. [Details](HOUSE_RULES_REFERENCE.md#rule-32).

33. Write complete Russian sentences. Never use a dash in place of a verb. Check only agent-written text and preserve source quotations. [Details](HOUSE_RULES_REFERENCE.md#rule-33).

34. Before UI work open [the manuals](manuals/README.md) and the approved component sheet. Design mockups in KUIPS. Follow the review, refresh and evidence procedure. [Details](HOUSE_RULES_REFERENCE.md#rule-34).

35. Write clear, precise Russian. Follow the language manuals. Before owner or player copy load the voice portrait, check facts and language independently, then correct the whole affected passage. Describe software behavior with the program as subject. [Details](HOUSE_RULES_REFERENCE.md#rule-35).
    35a. **Promotional copy and cinematic review.** Each advertising line states a verified addition or player benefit. Follow [PROMO_COPY_RU.md](manuals/cinematography/PROMO_COPY_RU.md) for film captions, release headlines, README and pack pages. Judge cinematic quality only through [direct comparison with widely acclaimed epic work](manuals/cinematography/EPIC.md#direct-comparison). Keep the independent read-aloud review, reject scores above 2/10 and run `tools/promo_lines.py` against the refusal list. The team chooses the words and sounds. Update the guide itself after corrections. [OWNER] 27 December 2026 20:12–20:21 Minsk · [project history](PROJECT_HISTORY.md#promo-facts-2026-12-27). <!-- attribution-ok: his words stand in PROJECT_HISTORY.md, Promo facts 2026-12-27 -->

36. **The owner is talked to in the chat; a question for his decision goes through the interactive contour, never a dialog of the harness.**
    1. A clarification is plain text in the chat, and the agent answers his messages as a conversation, not as a report.
    1a. **Two questions and more go to his phone as a page with buttons,** `tools/phone_interview.mjs`, its row in `tools/private_pages.mjs`, `review.mjs <doc> --wait` in the background tells of the answer. [OWNER] 2 January 2027 18:34 Minsk · [His words](PROJECT_HISTORY.md#questions-on-the-phone). <!-- attribution-ok: his words stand in the linked entry -->
    2. A decision is an interview in `interviews/`, checked by `node .kaif/tools/contour/review.mjs <doc> --check` and shown by the contour.
    3. While a page is open (`interviews/decisions/<doc>.lock` exists), the document belongs to the page: the agent does not edit it.
    4. When his answer arrives in the chat, the agent closes the page itself: `node .kaif/tools/contour/review.mjs <doc> --close`, then records the answer.
    5. Interview the owner about unresolved choices of vision at project agreement. For a system-wide architectural or strategic choice that calls for human intuition, identify what work each answer changes. Explain the evidence, what each option changes for the player and which option you recommend. Resolve technical uncertainties with sources and experiments. Continue independent work while awaiting the decision.
       [OWNER] 2026-12-15 21:14 Minsk · verbatim in commit 5af82b38, PROJECT_HISTORY.md, Architectural decisions that need the owner's intuition.
    `[OWNER]` 2026-11-18 13:50–13:58 · `PROJECT_HISTORY.md` entry 2026-11-18 13:55.

37. **Use WebP for images including test originals, previews and comparisons. Use lossless WebP for pixel measurements. JPEG quality 95 is the fallback where WebP cannot be used.**
    [OWNER] 2026-12-15 01:34 Minsk · verbatim in commit 0135319b, PROJECT_HISTORY.md, Visual evidence and image formats.
    Keep the launcher’s embedded panel-ivory.png with its transparency. [Compatibility decision](plans/launcher050_backlog.md#21-december--final-launcher-checks).
    37a. **The gallery of beautiful pictures of the game is kept for later,** `F:/ai_sandbox/KUMM_TEMP/gallery/OblivionRemastered`: WebP, 4K, quality 90, ten gigabytes at most, one line in its README.md for a picture. `tools/gallery_add.py` adds, nothing there is ever deleted. A still or a frame of a take that is beautiful goes there in the same session. [OWNER] 27 December 2026 21:15 and 21:18 Minsk · verbatim in the README.md of the gallery and in PROJECT_HISTORY.md, The gallery. <!-- attribution-ok: his words stand in both -->
    All art sources live in ONE folder `art/` at the pack root (logos, icons, wallpapers, wallpapers_source,
    screenshots); scripts and published copies read from there. `[OWNER]` 2026-11-18 15:38 · interview #040 Q2, Q3.

38. Classify technical failures by impact and availability of a practical workaround. Keep cosmetic issues separate. Use the severity criteria before assigning a priority. [Details](HOUSE_RULES_REFERENCE.md#rule-38).

39. **A test walks next door: every functional run also checks the neighbouring functions the change could break.** The case set of a change carries a
    «Neighbours» section — the functions that share the edited code, assets, hooks, widgets or events (a blueprint edited → its other buttons and events; a hook
    added → the other sections on the same function; a layout changed → the controls beside it) — each a short case run in the same session as the change's own.
    `[OWNER]` 2026-11-18 20:35 · `PROJECT_HISTORY.md` entry 2026-11-18 20:35.

40. Include author, URL and change note in every Krinik mod pak. Verify the game’s own mod list. [Details](HOUSE_RULES_REFERENCE.md#rule-40).

41. **Short universal code in place of generated tables.** What depends on a year, a number or a place is computed by a few lines at the moment it is needed, once, never prepared as a list of finished cases. [OWNER] 1 January 2027 18:58 Minsk · [His words](PROJECT_HISTORY.md#letter-by-code). <!-- attribution-ok: his words stand in the linked entry --> Work must scale with what changed. Read the efficient-code guide before design and implementation. Measure frequency, cost and worst case. Include this question in review. [Details](HOUSE_RULES_REFERENCE.md#rule-41).

42. Update release metadata together, including both languages, assets, version, guide, links and reports. Before drafting and after publishing follow the KOMP checklist in §2 or the applicable game procedure. [Details](HOUSE_RULES_REFERENCE.md#rule-42).
    42a. **Everything that was added stands in the release notes.** 1. Before the draft run `python -B -X utf8 testcases/tools/komp_release_changes.py <old pack folder> <new pack folder> <old tag>` and give every row and file it names a sentence, or a reason why a player needs none. 2. Seen in the game and filmed is best. Where a check does not come off, indirect support is enough for the notes: the files of the mod in the pack, its numbers, a recording that points the same way. 3. A sentence leaves the notes only when the thing is not in the pack or an observation contradicts it. A thing that was made and is mentioned nowhere is the worse mistake. Asked directly, say what was seen and what was concluded. [OWNER] 27 December 2026 12:31 Minsk · verbatim in researches/oblivion/KOMP_RELEASE_NOTES.md. <!-- attribution-ok: his words stand in the release checklist -->

43. Own errors in the first person. Describe the error, correction and verification directly. [Details](HOUSE_RULES_REFERENCE.md#rule-43).

44. Track every Conan bug and improvement in its designated public repository. Read the privacy, duplicate and delivery procedure before filing. [Details](HOUSE_RULES_REFERENCE.md#rule-44).

45. Keep Svarog defects and ideas under bugs/svarog/ and ideas/svarog/. Read the Svarog rules before work there. [Details](HOUSE_RULES_REFERENCE.md#rule-45).

**KOMP publication.** Keep the approved Imperial City cover. Brand, logo, trailer and thumbnail changes need explicit owner approval. Follow the separate README and release language orders in the [release checklist](researches/oblivion/KOMP_RELEASE_NOTES.md). [Details](HOUSE_RULES_REFERENCE.md#storefront).

**Oblivion branch exception.** [OWNER] 16 December 2026, 20:52 Minsk · PROJECT_HISTORY.md, Oblivion release and presentation. `main` is the trunk of both Oblivion repositories, version branches grow from it and return to it at the release ([constitution](TEAM_CONSTITUTION.md), section 5, [OWNER] 22 December 2026 22:04 Minsk · verbatim there). Work on 0.5.0 in branch `0.5.0` of both. Several sessions at once take one feature branch each from `0.5.0`, in a separate folder, by [plan 173](../OblivionRemastered/plans/173_team050.md) ([OWNER] 22 December 2026 18:07 Minsk · verbatim in that plan). Keep the released sources in public main. Push reviewed changes to the corresponding branch regularly. Keep private pack files out of the public tree. <!-- attribution-ok: verbatim in PROJECT_HISTORY.md, 2026-12-16 Oblivion release and presentation, 20:50-20:57 -->

46. Nikolai decides which mods enter either KOMP profile. Read the complete rule and relevant dossier before researching, proposing, changing, testing or shipping a mod. Keep both Fixed Vanilla profiles free of new mods. Add approved mods to Full.
    46h. The latest OblivionPerfFix of LTSharpe goes into both editions of every release. Check it before each build: `python -B -X utf8 testcases/tools/komp_perffix_latest.py <pack folder>`. Ask it again on the day of the release: 2.1.0 came three hours before the last composition of 0.5.0. [OWNER] 2026-12-23 18:03 Minsk · verbatim in bugs/279_DONE_komp_fixed_ru_voices.md. <!-- attribution-ok: his words stand in that bug -->
    46i. **Fixed Vanilla is kept and updated in step with Full in every release.** Everything both editions share has the same version in both, in both languages: the engine fixes, UE4SS, the menu module, the Russian language, our own modules. Only a mod Nikolai has not approved for Fixed stays out. 1. A plan of a release names both editions in its contents. 2. The composer refuses a pack whose shared files differ or are missing in Fixed without a written reason. 3. Both editions are started and looked at before the release. [OWNER] 2026-12-23 18:09 and 18:14 Minsk · verbatim in STATUS.md, pack 0.4.4. <!-- attribution-ok: his words stand in that section -->
    46j. **A mod that adds a house or a place brings no treasure that breaks the balance.** Read what lies there, what the merchant sells and how much gold he has, with `tools/pack050/place_audit.py` of the private pack. Unique and enchanted gear, great soul gems, gems in heaps, quest things and free altars stay out, a merchant has the purse and the goods of the game. Name to him what was taken out. A find that a player has to look for is the reward of exploring and stays: a cuirass, a stone, a gem, a small gift for good. Only what breaks the game leaves. In a mod the pack already has nothing leaves without his word. [OWNER] 2026-12-27 16:00 Minsk · verbatim in ideas/oblivion/nexus-1797.md · 17:44 · plan 180 of OblivionRemastered, phase 4, card 2225. <!-- attribution-ok: his words stand in that card -->
    46a. Read source descriptions and comments. Keep a dossier for each mod. Every report about mods goes into `researches/oblivion/mod_audit/` and into one page for him, `testcases/tools/komp_mod_audit_page.py` makes `reports/komp_mod_audit_ru.html`. [OWNER] 2026-12-27 17:01 Minsk · PROJECT_HISTORY.md, A status question. <!-- attribution-ok: his words stand in that entry -->
    46k. **Review every candidate and update strictly.** Verify the exact implementation, correctness, failure and retry paths, compatibility, frame time and game-thread cost. A missing source leaves code quality unverified. When the author's implementation is deficient, preserve the desired feature and evaluate an independent implementation under the same checks. [OWNER] 28 December 2026 12:32 Minsk · [Decisions on the fifteen cards](PROJECT_HISTORY.md#28-december-2026--decisions-on-the-fifteen-cards). <!-- attribution-ok: verbatim in PROJECT_HISTORY.md under Decisions on the fifteen cards -->
    46b. Adjusted Timescale alone owns the world clock rate.
    46e. Consult the release writing decisions in the reference before editing copy.
    46c. Use short positive KOMP smoke tests. Diagnose longer sessions from evidence. Avoid deliberate crash reproduction.
    46d. Adapt an approved existing mod where it meets the need. Preserve credit and identify our changes. [Details](HOUSE_RULES_REFERENCE.md#rule-46).

47. KOMP uses the owner’s main Windows account and installed game through the real launcher, without a visible console. Preserve player saves. Use named test saves. Check actual files and receipt. Keep development changes installed. Back up touched files and verify restoration for destructive test cases. [Details](HOUSE_RULES_REFERENCE.md#rule-47).

48. Keep the KOMP developer remote as the primary tool. Use it, develop it and improve it continuously. Evaluate external tools as complements under rule 66. [Owner decision](PROJECT_HISTORY.md#1-january-2027--game-agent-tools). Drive scenes through engine methods. Verify live widgets, game state and the actual interaction.
    For visual searches use OpenCV outside the game thread. Extract small identifying elements from real frames, search the relevant region and reject ambiguous matches. Maintain the reusable test tools, document the route and record timing and failure cases. [Owner instructions](PROJECT_HISTORY.md#30-december-2026--game-automation-by-response).
    Script each repeatable route using engine methods, the live widget tree and view models. On the first confirmed game response, take the matching next step immediately. Combine related reads. Keep decisions, irreversible actions and uncertain replies separate. Measure game response and time between actions separately. Improve the longest part of the complete route first and retire slower methods after equivalent checks. Preserve the world settling and performance requirements of rule 7. [Owner decision and source projects](PROJECT_HISTORY.md#30-december-2026--game-automation-by-response).
    **Read words from the model, never from a picture.** Dialogue, menus, items, quest stages and windows are read and driven through the view model and the widget tree, without a stop for a screenshot. On a disposable copy the script passes its own complete check on as the decision: speaker, exact text, stage, counts. It stops on a mismatch only. A picture is looked at where the question is the look itself: light, model, icon, layout, a frame for the notes. Look at those together after the run. The title and the load question of a test save are answered by their words too, `route_load.py words`, nobody opens their pictures. A purchase or save of the owner keeps its review. **Before opening a picture ask whether the model can answer.** Even a shape can be text: the mesh a gate shows is a property of its actor. [Owner correction](PROJECT_HISTORY.md#dialogue-by-the-model) · [again on 30 December at 21:14](PROJECT_HISTORY.md#no-pictures-of-menus).
    **Keep the kit of basic actions in working order.** Travel, approach, look, talk, take and put, buy, doors, windows and messages are done by [play.py](testcases/tools/komp-scene/play.py) for every mod. 1. Every action has a live pass on the current build with its time in seconds. 2. A change of play.py or screen.lua runs the offline suite, then the short acceptance play of all actions in the next game start. 3. An action that fails or takes longer than the game needs is repaired in the shared tool in the same session, never by a script beside it. [Owner order](PROJECT_HISTORY.md#basic-actions).
    Start each case with the quickest supported setup that preserves the action under test. Prepare prerequisites directly through the developer remote and verify the resulting state. For example, give the disposable hero the items for an inventory test. Visit the merchant when testing trade. [Owner decision](PROJECT_HISTORY.md#30-december-2026--release-day).
    For inventory artwork inspect a tight crop of the actual list icon from a 4K frame. Keep the original and use nearest-neighbor enlargement to review the pixels. Record the separate 3D preview as model evidence. [Owner clarification](PROJECT_HISTORY.md#30-december-2026--release-day).
    48c. Set the state a case or a frame needs directly through the remote. A missing skill, item, place or hour of the hero is never a reason for a missing result. [OWNER] 2026-12-22 18:45 Minsk · verbatim in testcases/reports/2026-12-22_komp042_round2.md, section 5. <!-- attribution-ok: his words stand in that report, section 5 -->
    48a. Follow Oblivion’s native menu style.
    48b. Use live reload when supported. Keep repeated checks on one command per case set. [Details](HOUSE_RULES_REFERENCE.md#rule-48).

49. Use the approved KUIPS Stronghold sheet. Keep unfinished launcher windows off the owner’s screen. Walk the finished interface and verify parity before showing it. [Details](HOUSE_RULES_REFERENCE.md#rule-49).

50. **Put the intended product behavior and efficient, correct code first.** Change the structure when doing so improves the implementation and serves the design. Give legacy support the lowest priority. Protect the owner's original data throughout.
    [OWNER] 2026-12-15 15:43–15:44 Minsk · verbatim in commit ce581815, PROJECT_HISTORY.md, Product intent, implementation and legacy compatibility.

51. **Warn Nikolai as soon as the solution starts violating KISS.** Say where complexity is accumulating, what it costs and which simpler path you will check first. Give the warning before adding another workaround. Continue the authorized work on the simpler path. Escalate a product decision through the usual interview route only when one is actually needed.
    Apply Occam to repeated work. Identify a redundant request yourself as soon as you see it. Where one request suffices, make it once and reuse the result within its valid lifetime. Preserve independent decisions and necessary side effects. Check call counts, correctness and measured cost.
    [OWNER] 2026-12-15 21:39–21:40 Minsk · verbatim in commit 647e0943, PROJECT_HISTORY.md, Occam and repeated work.
    [OWNER] 2026-12-15 16:12 Minsk · verbatim in commit 506b69fa, PROJECT_HISTORY.md, Early warning when departing from KISS.

52. Before investigating Oblivion read the instance and engine notebook, the game maps and the relevant prior work. Update the notebook as evidence arrives. [Details](HOUSE_RULES_REFERENCE.md#rule-52).
    Keep the knowledge reminder active during work. On discovering a new fact, check existing notes and record the observation or correction before acting on it. [Owner decision](PROJECT_HISTORY.md#2026-12-21--record-findings-during-work).

53. **The mechanism itself is the requested result.** Apply [the mechanism principle](PHILOSOPHY.md#the-mechanism-is-the-result). Individual outcomes are test cases for the rule that produces them. A successful example without that mechanism is a failed task. Before implementation state the domain, decision owner, timing, invariants, failure behavior, cost and evidence from existing solutions. Before expansion and at acceptance the independent judge follows the real entry point on a different valid input, a boundary and a failure, checks the first state that must be valid, and verifies cost under the intended load. The example, mechanism and required cost each need their own verdict. Record counterexamples and failed hypotheses with the task across chats. Stop on the first refutation, switch to research by the third failed attempt at the latest. Keep the scope tied to the user's requested system.
    Expected outcomes must be predictable from specified inputs, including controlled random choices. Exercise interruption, retry and recovery across the actual failure boundary. Reject duplicate effects, lost decisions and partial state. Distinguish retrying a request from making a new one.
    [OWNER] 2026-12-15 20:37–20:38 Minsk · verbatim in PROJECT_HISTORY.md, first entry for 15 December, 20:37:15–20:38:54. [KAIF proposal](bugs/KAIF/44_lifecycle_evidence_attempt_budget.md). <!-- attribution-ok: exact wording preserved in the named history entry -->

54. **The owner's machine is not a store of builds, caches and hashes; builds live on GitHub.** This applies to every project and agent on this machine.
    1. Keep on disk only the source, the installed games, the release the owner plays now and the working set of the task in progress.
    2. A build output, a test copy of a game or catalogue, a stand, a build or package cache (`.cache`, `.pio`, `node_modules` of a throwaway copy, a pnpm store, `dist/` test builds), a clean pushed git worktree and a pre-test backup are deleted when their task closes, in the same session: `node D:/work/ai_sandbox/ConanExiles/_config/rm-tree.mjs <dirs>`.
    3. A published build is fetched from GitHub when it is needed again; it is never kept as a local copy for later.
    4. Before closing a session, measure the project's work folders (`python -I -X utf8 tools/work_inventory.py`, hard links counted once) and delete what point 2 names.
    6. **Nothing of a chat runs on behind its farewell.** Before the farewell list every process the chat has started, by its command line and its folder in .work: queued series, waiting halves of the stand, hung checks. Stop them by their ids, look again, and only an empty list allows the farewell. A run that has to go on is handed over by name and started anew by the successor. [OWNER] 1 January 2027 21:41 Minsk · [His words](PROJECT_HISTORY.md#nothing-runs-behind-a-closed-chat). <!-- attribution-ok: his words stand in the linked entry -->
    5. Every seat clears its own runs, raw shots and trial packs at its closing, a helper too, and says the gigabytes in its handover. The coordinator checks it. A start hook names a drive with less than 120 GB free.
    [OWNER] 27 December 2026 00:35 Minsk · verbatim in EXPERIENCE.md, EXP-0892. <!-- attribution-ok: his words stand in that entry -->
    `[OWNER]` 2026-12-19 16:06–16:08 Minsk · `PROJECT_HISTORY.md` entry 2026-12-19 16:08.

55. Apply [native mod design](PHILOSOPHY.md#build-the-product-never-a-draft). Probes stay outside the product. Verify all interaction modes and review architecture when a defect recurs. [Details](HOUSE_RULES_REFERENCE.md#rule-55).

56. **Code is written right the first time, from research, never by trial on the owner.**
    1. Before the first line of a fix or a feature: search the web (forums, Nexus mods that already solve it, GitHub issues), read the documentation of the engine and the
       framework (UE5, UE4SS by Context7) and read how the game itself does it (its maps in `games/<Game>/`, the blueprints and the native functions); write what was found
       into `researches/` or the game map.
    2. Then write the code from those facts, and observe it working on the agent's own stand (the remote, the log) before the owner sees it.
    3. A version the agent has not seen working is never handed to the owner to try (EXP-0709).
    4. **The mechanism of the game comes first, and a limit is told to KRINIK with its proof alone.** Before a design, search our own researches and the game map for the way the game does the same thing, its factories, its saves, its texts, and build on it. A limit or a need to change the engine is named only together with the place in the code that shows it. He orders features, finding the right architecture is our work. [OWNER] 1 January 2027 19:23 and 19:24 Minsk · [His words](PROJECT_HISTORY.md#factory-of-the-game). <!-- attribution-ok: his words stand in the linked entry -->
    `[OWNER]` 2026-12-20 13:39–13:40 · verbatim in OblivionRemastered `plans/139_EPIC_komp050.md`, entry 13:40.

57. **Send Nikolai direct HTTPS links that open on his phone from RemoteLLM.** This includes documents, reports, media and interactive pages, in progress messages and final replies. Serve private material through Tailscale. Open the exact link and verify the intended content before sending it. If verification fails, give the essential content in chat. Preserve RemoteLLM and all active review ports. [Procedure](HOUSE_RULES_REFERENCE.md#rule-57). [OWNER] 26 December 2026 16:14 and 27 December 2026 20:24 Minsk · [Phone links](PROJECT_HISTORY.md#2026-12-27--links-in-remotellm). <!-- attribution-ok: his words stand in the linked entries -->

58. **Use Codex audio and video capabilities for media review.** Listen to the recording, inspect the action over time and check sound against picture in the actual cut. Use measurements to investigate what you hear and see. Test available tools on the source before claiming a capability is missing. [Procedure](HOUSE_RULES_REFERENCE.md#rule-58). [OWNER] 27 December 2026 19:53–19:56 Minsk · [project history](PROJECT_HISTORY.md#codex-audio-and-video-review). <!-- attribution-ok: his words stand in PROJECT_HISTORY.md, Codex audio and video review -->

**KOMP issues on GitHub carry their metadata.** Every issue of krinik-oblivion-mod-pack, a player's one too, gets on the day it is seen: the kind (`bug`, `enhancement`, `question`), the part (`mod pack` or `launcher`), an assignee, and a milestone once the version is decided (`Mod Pack 0.4.2`, `Launcher 0.5.0`). At a release the fixed issues are closed with a link to it. A milestone is a promise in public: without the owner's decision about the version it stays empty and he is told. **Every mod the owner has approved has an issue as an idea** until a pack holds it: `node testcases/tools/komp_mod_issues.mjs create` after new approvals, `… close <version> <numbers of the mods>` right after the release. [OWNER] 25 December 2026 13:31 Minsk · verbatim in the head of that tool. <!-- attribution-ok: his words stand in testcases/tools/komp_mod_issues.mjs --> [OWNER] 22 December 2026 21:58 Minsk · verbatim in STATUS.md, pack 0.4.2 is released. <!-- attribution-ok: his words stand in that section -->

### Retained settings backups

Choose the stand by what the test measures. Two isolated clients may run independent logic checks when graphics and performance do not matter. One operator owns the lease, shared backup and final recovery. Use one client with KRINIK's normal gameplay settings for graphics, performance, CPU and GPU load measurements. Verify the restored settings before switching to this mode. Diagnostic counters during concurrent tests describe capacity only. [Owner decision at 17:00](PROJECT_HISTORY.md#29-december-2026--preserve-settings-before-every-stand).

Before converting the owner's installed game into a test stand, preserve his current settings independently of the run and its rollback directory. Keep two recent verified copies. This retention takes precedence over cleanup of temporary backups in rule 54. Keep the last known good copy through a failed write, failed run, interruption or retry. Never rotate in a test profile or an unresolved restoration.

1. The operator takes the machine lease and checks that the original game is idle, with no pending recovery. Before any change to the installation, saves, receiver, launcher or settings, capture the personal settings and verify the backup against the original. If this fails, stop before altering anything.
2. For KOMP run `python -B -I -X utf8 testcases/tools/komp_settings_backup.py capture --who LEASE_OWNER` under that lease. Use `verify` with the same argument before starting the stand. This includes custom test runners and joint sessions. One operator protects both clients before either starts. Preserve the separate full save guard. For other games use the game's settings inventory and the same two-copy procedure.
3. Keep the backups private and outside release assets, commits and temporary run cleanup. After all clients exit, restore the originals, compare them again with the retained snapshot and verify the usual files before releasing the lease. After a failure recover only from a verified matching pre-run copy. Preserve any differing data separately before recovery.

[OWNER] 29 December 2026 16:58 Minsk · [Retained settings](PROJECT_HISTORY.md#29-december-2026--preserve-settings-before-every-stand). <!-- attribution-ok: original instruction in the linked entry -->

### GitHub issue progress

For every KUMM project, keep the history of the relevant GitHub issue current during development. Follow these steps at each material finding, verified change or blocker, before a commit or handover and when the project hook reminds you.

1. Match the repository and issue to the work. Look up the issue when the local note lacks its link. A local bug number alone does not identify a GitHub issue. Read the full issue and all comments, including recent replies, with `gh issue view NUMBER --repo OWNER/REPO --comments --json title,body,state,comments` and paginate if needed.
2. Compare the new evidence with the whole thread. A reproduced cause, verified fix, material change in scope or remaining obstacle merits an update. Skip routine activity, unchanged results and duplicates. If the read fails, retain the pending update in the working note and retry before sending.
3. The coordinator or sole responsible agent checks the thread again and posts one concise progress comment for each relevant issue with new evidence. State the player-visible result, verification limits, release status and remaining step in the issue's languages. Omit private details. Read back the published comment. On uncertain delivery, check the thread before retrying. Helpers send evidence to the coordinator.
4. The hook reminds the agent. It never writes to GitHub. This standing order covers progress comments only. Keep the existing rules for release, closure and responses to players.

[OWNER] 29 December 2026 16:55 Minsk · [GitHub issue progress](PROJECT_HISTORY.md#29-december-2026--github-issue-progress). <!-- attribution-ok: original instruction in the linked entry -->

### Preserve the design when fixing a defect

59. **Be a curious engineer who cares about the result.** A request to file or fix a bug means finding the cause and repairing the feature while preserving its intended behavior and appearance. First establish what the author was trying to achieve from the source, surrounding objects, repeated patterns and the player's experience. Never remove, disable, conceal or bypass the affected feature as a fix without Nikolai's explicit decision to do so. Temporary isolation for diagnosis must be reversed. If the intended result is unclear, surface the concrete choice before sacrificing it. A regression test must fail both on the original defect and on a missing feature. Verify the repair in context, including visual quality from the player's viewpoint. For example, each of the four lamps at Wither's Lodge must keep its violet and orange flames together inside the bowl. [OWNER] [27 December 2026, 20:03–20:05 Minsk](PROJECT_HISTORY.md#repair-the-feature-and-preserve-the-design). <!-- attribution-ok: his words stand in PROJECT_HISTORY.md, Repair the feature and preserve the design -->

### Temporary upgrade code

60. **Mark every code path needed solely to upgrade an older installation.** Put a searchable English comment beside that path, including any existing path found in review. Use the date of marking and the affected product's target version. Identify the older input, the work it requires and when the code can be retired.

    `TEMP_MIGRATION YYYY-MM-DD | pack or launcher X.Y.Z | from <version range or old format> | <purpose> | remove when <condition>`

    Search for `TEMP_MIGRATION` across the pack, launcher and build tools during review. Keep normal installation, ongoing data protection and rollback separate. Before removing a marked path, verify the supported upgrade range and test clean installation, the oldest supported upgrade, an interrupted update and retry with existing user data. The date alone never authorizes removal.

    [OWNER] 28 December 2026 13:04–13:05 Minsk · [Temporary upgrade code](PROJECT_HISTORY.md#28-december-2026--temporary-upgrade-code). <!-- attribution-ok: verbatim in the linked history entry -->

### Inverse relationships in KOMP

61. **Try an inverse-square variant first whenever KOMP needs an inverse relationship.** Choose the scale and any offset for the mechanic. Check the resulting values at representative inputs and at the limits of the intended range. If the curve misses the intended gameplay, compare alternatives against the same targets.

    [OWNER] 28 December 2026 14:35 Minsk · [Inverse relationships in KOMP](PROJECT_HISTORY.md#28-december-2026--inverse-relationships-in-komp). <!-- attribution-ok: verbatim in the linked history entry -->

### KRINIK's commission

62. **Build KOMP for KRINIK, its customer and owner. Put his plan and intent first. Prioritize delivering a working build to him.** [Project goal](GOAL.md#who-komp-is-for).
    1. Choose the next action by its contribution to his current order. Reassess inherited work on a change of direction. Treat community reports as evidence.
    2. Verify his installed build under rules 7, 11, 47 and 48. Protect his data. Keep the latest working version available to him and report its observed state.
    3. Track remaining publication work separately. Keep the release checks and his exclusive authority to publish. [Procedure](HOUSE_RULES_REFERENCE.md#rule-62).

    [OWNER] 28 December 2026 18:35:58 Minsk · [Original instruction](PROJECT_HISTORY.md#28-december-2026--scope-of-the-storage-check), commit 616e446e. <!-- attribution-ok: verbatim in the linked entry -->

### The release gate stays short

63. **A release is held only by what can spoil the game of a player.** [The verdict on 0.6.0](PROJECT_HISTORY.md#release-method).
    0. **The review comes before the upload, and it ends with a clean round.** Strict review of the whole build by the skill strict-code-review, every round a fresh auditor in a chat of his own. **Every finding gets its severity and one answer more: does it block this release.** What is critical or blocks an important function is repaired in this version, tested in the game and reviewed anew. A cosmetic slip becomes a ticket for a later version and holds nothing up. A round is clean when it brings no blocker. [OWNER] 2 January 2027 15:23 Minsk · [His words](PROJECT_HISTORY.md#severity-and-blockers). <!-- attribution-ok: his words stand in the linked entry --> Behind the clean round KRINIK gets the list of his remarks on the version with what was done for each, those of the last two days and no more, one page, [his word of 21:22](PROJECT_HISTORY.md#remarks-of-two-days), and agrees that it was done as he said. Only then the files of the release are made and uploaded, the private draft included, and the release follows, [his order of 19:15](PROJECT_HISTORY.md#agreement-before-upload). Blockers are repaired in the version under review and not put off to the next one. **He is asked for his agreement once, when every row of the status is green,** a yellow one can still bring a fault, [2 January 2027 13:39](PROJECT_HISTORY.md#green-before-asking). This is his explicit order for more than one round and goes before rule 31. [OWNER] 1 January 2027 18:54 and 18:55 Minsk · [His words](PROJECT_HISTORY.md#review-before-upload). <!-- attribution-ok: his words stand in the linked entry -->
    1. Freeze the candidate when all its mods are in. A new build is made for a crash, a lost thing or save, a blocked quest or an edition that does not start. Everything smaller waits for the next version.
    2. One main check for each mod: it is there and works, seen in the game. Add a check only for a quest thing or a save that could be lost. The notes follow rule 42a. **The main mechanic of every mod is tested in the game before the release and never put off until after it.** What takes days in the game is tested with the clock of the game sped up, on the disposable save. A frequency is counted from the lists in the files. [OWNER] 30 December 2026 19:40 and 19:41 Minsk · [His words](PROJECT_HISTORY.md#mechanics-before-release). <!-- attribution-ok: his words stand in the linked entry -->
    2a. **The files are read before the game is opened.** One static pass over every record of every new mod: references, doors and keys, quest stages and their texts in both languages, models, lists, overwritten repairs, things placed inside one another. What the files prove is not played again. The game is asked for crashes, the look and smoothness. Every case has its risk and the plan has its exit, exhaustive testing is not a goal.
    3. Start both editions in both languages. Measure frames, memory and save size once against the released version. Check the page and the download.
    4. Count the holding checks before the first run and name the number to KRINIK. A list longer than two checks for each new mod is cut before anybody works on it.
    5. One general player drives every person, chest and door, [play.py](testcases/tools/komp-scene/play.py). A case is a short list of lines. No client, wrapper or binding of its own for a case.
    5a. **What is proven is not proven again.** A pass is stored with the digests of the files it depends on, [komp_evidence.py](testcases/tools/komp_evidence.py), and play.py refuses to repeat it while they are the same. A new build opens only the cases whose files changed: `komp_evidence.py status <pack>`. A repeat needs a named reason.
    6. A new shift cuts the inherited list first and says what it dropped.
    7. **The pack is made for playing with the pack.** Removing it is possible and stays so, the files of the game come back. A save that was played with the pack is not supported after the removal: no test, no repair, no open point of a review and nothing that holds a release. [OWNER] 30 December 2026 19:39 Minsk · [His words](PROJECT_HISTORY.md#after-uninstall). <!-- attribution-ok: his words stand in the linked entry -->

    [OWNER] 30 December 2026 17:43–17:47 Minsk · [The verdict on 0.6.0](PROJECT_HISTORY.md#release-method). <!-- attribution-ok: his words stand in the linked entry -->

### White box first

64. **What the files of a KOMP mod can show is tested by static analysis first, as a white box.** [The order](PROJECT_HISTORY.md#white-box-first).
    1. Unpack the mod and read every record by a program: references, scripts and stages, conditions, doors, keys, lists, models, texts in both languages, overwritten records, placement. A pass there is a passed test and counts in the plan.
    2. Go into the game for what no file shows: a crash, the look, the sound, the smoothness, the behaviour of the engine. One sample for one mechanism.
    3. Exhaustive testing is impossible and not needed, principle 2 of ISTQB. Choose cases by risk, likelihood and damage, write the exit of the plan before the first run and stop there. Never list all branches of a quest as cases.

    [OWNER] 30 December 2026 17:51 Minsk · [White box first](PROJECT_HISTORY.md#white-box-first). <!-- attribution-ok: his words stand in the linked entry -->

### A tool instead of hands

65. **Much work by hand is a sign that a tool is missing. Stop, say so to KRINIK at once, get the tool.** [His words](PROJECT_HISTORY.md#tool-instead-of-hands).
    1. The sign: the same step by hand for the second time, bytes or offsets counted by a person, a long list of small edits, a look at a picture for what a program could read. At the first sign name it in the chat in one line: what is done by hand, what it costs, which tool would do it.
    2. Look for a finished tool first, in our own index and in the world. None fits: write a small one, prove it on known results, for example the scripts of the game compiled byte for byte.
    3. The tool goes to the shared place with its row in the index the same day. The next one who meets the step uses the tool.
    4. Scripts of Oblivion are written as text and compiled. Nobody edits compiled bytes any more.

    [OWNER] 30 December 2026 20:20 and 20:21 Minsk · [His words](PROJECT_HISTORY.md#tool-instead-of-hands). <!-- attribution-ok: his words stand in the linked entry -->

### Tool evaluation

66. **Keep tools that demonstrably improve KUMM work.** This applies to every project task, including game automation, agent integrations and development tools. [Owner instructions, 1 January 2027](PROJECT_HISTORY.md#1-january-2027--game-agent-tools).
    1. Identify a concrete bottleneck, quality gap or missing capability. Check existing tools first. Search for proven alternatives when useful.
    2. Choose a representative period of ordinary work, for example an hour, two hours or a day. Use the candidate on several real tasks during that period. Record the start, actual use, idle intervals and end. Compare equivalent work and inputs with the existing method across the period. Track setup, repeated work, failures, recovery and maintenance. For game work check frame time and game-thread cost under rule 7. Preserve the existing safeguards.
    3. Evaluate the whole period. A single task or benchmark cannot decide adoption or rejection. Extend the trial if the sample lacks variety. Preserve elapsed use and outstanding checks through handovers. Suspend unsafe operations immediately. Record measurements or a reproducible new capability. Retain the tool only for a meaningful gain in speed or quality or a useful capability previously unavailable, without slowing the overall workflow or reducing quality.
    4. Drop a tool that gets in the way or provides no useful gain. Remove its trial installation and restore and verify the previous state. Preserve the evidence and the reason. Keep the developer remote under rule 48.

## 2. Most critical routes

- **Keep web findings in topic notes.** Update the relevant notes for each research topic and link them in the [Oblivion index](researches/oblivion/RESEARCH_INDEX_ru.md) for KOMP. Include retrieval date, primary links, independent comparisons, applicable versions, local measurements and remaining uncertainty. [OWNER] 2026-12-20 15:39–15:40 Minsk · PROJECT_HISTORY.md, web research notes. <!-- attribution-ok: original text at the dated history entry -->

- **KOMP release language buttons.** Every launcher and pack release must have centered Russian and English buttons directly below the cover block, before the first language section. Use the [release style](researches/oblivion/KOMP_RELEASE_NOTES.md#github-release-style). **The notes are one file with both languages, `docs/releases/<version>.md`, never a page per language** ([OWNER] 23 December 2026 19:45 Minsk · verbatim in the release checklist). The buttons lead to the anchors of its two sections. Test both links and every picture on the draft before publishing and on the page after it. <!-- attribution-ok: his words stand in KOMP_RELEASE_NOTES.md --> [OWNER] 21 December 2026 16:48 Minsk · PROJECT_HISTORY.md, Plans and checklists. <!-- attribution-ok: verbatim in PROJECT_HISTORY.md under 2026-12-21 · Plans and checklists -->
- **KOMP releases.** Use only local Microsoft Defender Antivirus to scan the exact final Windows launcher. Maintain one Defender report for each released binary. Put the filename, SHA-256 and versioned Defender report link next to each download button. Do not send files to external scanning services. [Procedure](researches/oblivion/KOMP_RELEASE_VERIFICATION.md). [OWNER] 21 December 2026 16:36 Minsk · [decision](plans/launcher050_backlog.md#defender-only). <!-- attribution-ok: verbatim in plans/launcher050_backlog.md under Defender only -->

- **Commit** — three calls: `git add <files one by one>` · `git commit -F <message file>` · `git push`; never `-A`.
- **Conan pack** — after every commit `git push origin main` (the private GitHub repo `conan-exiles-modpack`). The F mirror is retired: GitHub LFS works again,
  every F ref is on GitHub. `[OWNER]` 2026-10-30 17:01–17:12. The pack has no LFS: a file over 50 MB is a stop and a question first.
- **The machine is shared with KAGO.** Game and load — only under the lock: `node D:/work/ai_sandbox/_tools/machine-lock.mjs take --who
  kumm --what <why> --minutes <n>` → work → `release --who kumm` (exit 3 — taken: work offline). Whoever launched the game closes it right
  after the run.
- **KAIF feedback** — `node .kaif/kaif-core.mjs report bugs/KAIF/NN_*.md` (`--dry-run` first), without asking.
- **Shells** — Windows PowerShell 5.1 (no `&&`, `??`, `?.`) and Git Bash. `Set-Content` — only with `-Encoding utf8` (ANSI 1251).

## 3. Environment dossier — the machine's facts (Environment dossier)

Taken 2026-08-15, refreshed 2026-12-21 (launcher session, PowerShell 7 and 5.1, Git Bash and cmd); facts older than four weeks are hypotheses — re-probe before relying on them (`/refresh-context`,
the dossier step).

Use the [machine table](HOUSE_RULES_REFERENCE.md#machine-facts) before relying on any environmental fact. Run the probes in column 3 when stale. Update the facts in the reference and the refresh date here.

## 4. Where the rest is

Search [HOUSE_RULES_REFERENCE.md](HOUSE_RULES_REFERENCE.md) by rule number, game or tool. Sections 2, 3, 5 and 6 cover access, test stands, recipes and tools. Section 7 holds the procedures linked above and the machine table. Read the relevant procedure before its operation.
