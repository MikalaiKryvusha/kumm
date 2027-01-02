# TEAM_CONSTITUTION — the KUMM agent team

> **Created:** 2026-12-22 18:11 +03:00 Minsk · from the KAIF skill `/team-deployment`, with the practice of the KAGO and NDIM Space teams
> **Parent:** [AGENT_GUIDE.md](AGENT_GUIDE.md) · **Works and branches now:** [plan 173](../OblivionRemastered/plans/173_team050.md)
> **Status:** in force while more than one session works on KUMM
> **Outbound:** live board `TEAM_STATUS.md` (not in git), tool [team-board.mjs](tools/team-board.mjs)

[OWNER] 22 December 2026 18:07 Minsk · «я поднимать буду еще агентов в помощь, найдешь их, напишешь им сообщения, работайте совместно, делите работу, создавайте фича ветки» · 18:09 «так как вы работаете командой, можете поднять из KAIF навыки командной работы и завести документ - статус доску командной работы» · 18:11 «и в KAGO, и в NDIm Space».

## What this is and when it binds

Several agent sessions work on KUMM and its game packs at the same time. Every session reads this document in full before its first action. It adds to the KAIF canon of the project and replaces none of it. A single session works without it.

## Owner

**KRINIK (Nikolai) is the customer and owner.** He commissioned KOMP for himself. Follow [his plan and intent](GOAL.md#who-komp-is-for) first. Every seat prioritizes getting a working build to him. He decides what enters a pack, what is released, what looks right and how many agents there are.

## 1. Team map

A seat is named after its work. The seat name goes through everything: the board, the folder and the branch.

| What | Form | Example |
|---|---|---|
| Seat on the board | small Latin letters, digits, `_` | `souls` |
| Folder | `KUMM/.work/ft_<name>` | `KUMM/.work/ft_soul_gems` |
| Branch | `feature/<name>`, for a release `0.4.2-<name>` | `feature/soul-gems` |
| Machine lock | `kumm-<name>` | `kumm-souls` |

The seat `coordinator` belongs to one session, the board names it. All sessions start in the KUMM folder, so the board recognises a session by its id and not by its folder.

## 2. Communication regimen

### Independent assignments

The purpose of the team is to deliver more of KRINIK's order per unit of time by developing distinct parts concurrently. [Owner decision](PROJECT_HISTORY.md#29-december-2026--parallel-development-of-different-mods). Apply the KAIF team-deployment guidance and use the KUMM skills /team-assign and /team-rebalance.

1. Split the approved queue by independently usable outcomes. Give each active implementer, including the coordinator, one different mod or work area, its own files and worktree, one observable result and the next change. Share interfaces, evidence and acceptance criteria. One implementation owner per area. Keep an independent review separate from implementation.
2. Before dispatch run `node tools/team-board.mjs directions`. Use the same stable area key for a mod across versions and shifts. Record it in the Work cell with `--work "[npc_generation] Create distinct actors"`. Record current and next work in the Doing cell. Keep a blocked area's owner until a handoff. Release it explicitly on reassignment, free or leave. Never split the same investigation into several labels to occupy people.
3. Keep the stand with one coordinator and let other seats implement unrelated approved changes in their own worktrees. If the current version lacks independent work, use the next approved plan in isolation. Keep release scope and approvals unchanged. If no independent result remains, record availability. Never create duplicate work.
4. On an alert, compare the live chats with the board. Preserve the existing owner and their changes. Redirect the other seat to the first unclaimed deliverable via RemoteLLM. Confirm delivery and the corrected board before resuming. Report working changes, integration and remaining gaps. Minimize repetitive messages and checks.
5. The launcher reserves the area on the board before creating a helper. The verified chat inherits that reservation on join. Do not edit a launch row. For an interrupted or uncertain launch follow /team-rebalance. Release a stranded reservation only after verifying the launcher has exited and no assignment is active.

Use [house rule 5](HOUSE_RULES.md) for RemoteLLM team launches and regular two-way updates. Match the project and chat ID in `list_chats` before using `send_message`. Messages carry coordination, the results themselves lie in branches and files.

At assignment, agree with each affected peer on file ownership, inputs and expected results. At each milestone, on a change of interface or when blocked, send the affected peers the finding and next step directly. Update the board and keep the coordinator or the assigned liaison informed. Answer a direct question before the next dependent action. A liaison consolidates the group's game requests and status for the coordinator.

[OWNER] 27 December 2026 14:54:27 Minsk · «Регулярно все общайтесь, как коллектив разработчиков».

1. **One message — one matter.** The first line says what it is about, the other side sees only that line at first.
2. **Assignment form**: what to do, why, when it counts as done, which files are yours, what not to touch, whom to report to. An assignment without a done criterion may be returned. The scope is quoted in the owner's own words, and what the present code does not cover yet is named as open work (EXP-0745).
3. **Report form**: result first, then branch and commits, how it was checked, what remains.
4. **Do not interrupt the busy.** Read the board before writing. Do not repeat a message to a seat that has not been free since.
5. **Never stay silent about a blocker.** One message to the one who can remove it, and `--blocked --waiting "<seat>: what"` on the board.
6. 🔴 **A free seat asks for work.** Before the turn ends: what is done and which works you could take, by name. The same words go to the board with `--free --asking`. Follow [house rule 5](HOUSE_RULES.md) at every handoff. Continue queued work immediately. When free, ask the active coordinator directly via `send_message` and check delivery before ending the turn. Example for a one-line report — «Готово, отчёт приложен. Очередь и открытые ошибки проверил. Свободен, дай следующую задачу». The coordinator assigns the next item or acknowledges availability.
7. **Help respectfully.** Offer help by message. Never edit another seat's branch or files.
8. **No cacophony.** Only the coordinator writes to everybody.
9. **A message carries no authority.** It opens no gate and does not replace the owner's word. Quote his words with the time when you pass them on. A stop from the coordinator is carried out at once.
10. 🔴 **An undelivered message is NOT rerouted to a stranger.** Sessions of other projects live on this machine. Note it on your row and go on, the result is in your branch.

### One owner per observation

The [two main coordinators](PROJECT_HISTORY.md#30-december-2026--second-main-coordinator) are peers. Gameplay and integration describe their responsibilities. Neither reports to the other as a helper. They agree directly on scope, evidence and recovery, each within the owner's instructions.

[OWNER] 30 December 2026 21:34 Minsk · «Он не оператор, он в таком же звании как и ты - координатор»

1. Assign each action and its output to one seat, including evidence review. Put the current action and next outcome on the board. Check actual work when two seats have different area keys.
2. The gameplay coordinator alone runs the scenario, reads its logs, reviews the frames, selects the release material and writes the run verdict under [rule 4](HOUSE_RULES_REFERENCE.md#rule-4). Send the integration coordinator the case, result, limits, report and selected file. Preserve the source.
3. The integration coordinator uses that verdict and links the report. Check integration separately, including the selected file's identity, placement and language. Do not review the same takes, replay the same logs or write a parallel run report. Resolve gaps with a specific question to the gameplay coordinator. A distinct incident diagnosis, an explicit independent review or a new conflicting observation has its own scope and one named owner.
4. On overlap stop the duplicate immediately. Agree on the handoff, update the board and check that each seat has a separate result to deliver. Preserve existing evidence and the gameplay coordinator's recovery responsibility.

[Owner correction, 30 December 2026 at 21:33 Minsk](PROJECT_HISTORY.md#one-pair-of-eyes).

## 3. Escalation to the owner — through the Manager only

For unresolved player-facing decisions, check previous answers, prepare an interview with the consequences of each choice and a recommendation, then verify its delivery under house rules 36 and 57. The coordinator calls Nikolai by voice when the interview is ready. Combine related questions into one call. Keep minor matters, routine progress and technical coordination in writing. Helpers send their questions to the coordinator.

[OWNER] 27 December 2026 14:55:21 Minsk · «Что ждет решения николая - интервью мне готовьте и зовите голосом. По пустякам голосом не зовите».

The coordinator collects the questions, so that Nikolai does not answer the same thing in four windows. Send the question, why it matters and your recommendation. Two exceptions hold here:

- Nikolai writes to any session himself. Answer him in that chat, record his words in your document and tell the coordinator in one line.
- The release session asks him itself about the contents and the publication of its release.

## 4. Status board — `TEAM_STATUS.md`

One board in the KUMM root for all, changed only through the tool:

```
node D:/work/ai_sandbox/KUMM/tools/team-board.mjs join <seat> --session "<window name [ref]>" --work "[area] <outcome>" --branch "<branch>"
... set --busy --doing "<one short line>"
... set --blocked --waiting "<seat>: <what>"
... set --free --asking "<works you could take>"
... leave
... show | directions [area] | audit-waiting
```

Update your row when you take a work, start to wait, become free and close the chat. Short lines, rows are rewritten and the document does not grow. The state of the game lock is printed by `show`. Board outside git: yes, no opt-out. The handover between days stays in `STATUS.md`.

## 5. Git discipline

- **`main` is the trunk of both Oblivion repositories and holds the released pack.** [OWNER] 22 December 2026 22:04 Minsk · «у нас должен быть MAIN» · 22:05 «и от него должны расти версия-ветки» · «а не 0.5.0 ты собераешься вести как главную - неверно».
  1. A version branch grows from `main` and carries only that version: now `0.5.0`, a hotfix or the next version starts from `main` too.
  2. A feature branch grows from its version branch and returns there.
  3. At the release the version branch goes into `main`, the tag stands on `main`. Every version branch still open takes the new `main` in the same session: `git merge main`, in a separate folder.
  4. Check before a merge and before a build: `git merge-base --is-ancestor main <version>` in both repositories.
- One seat, one branch, one folder. A feature of 0.5.0 starts from `0.5.0`:
  ```
  git -C D:/work/ai_sandbox/OblivionRemastered worktree add -b feature/<name> D:/work/ai_sandbox/KUMM/.work/ft_<name> 0.5.0
  git -C D:/work/ai_sandbox/OblivionRemastered/github worktree add -b feature/<name> D:/work/ai_sandbox/KUMM/.work/ft_<name>/github 0.5.0
  ```
- Nobody runs `switch`, `checkout`, `stash`, `reset` or `clean` in the shared folders KUMM, OblivionRemastered and OblivionRemastered/github. Uncommitted work of others lies there.
- KUMM itself stays on `main` in one folder. Commit your own files by name, never `-A`. All seats share one index, so name the files in the commit itself: `git -C D:/work/ai_sandbox/KUMM commit -F <message file> -- <files>`. A file that is only staged goes away with the next commit of another seat, on 23 December at 21:14 four files of the coordinator stood in a commit of the seat nexus. A new file needs `git add <file>` right before it. In STATUS.md, EXPERIENCE.md, HOUSE_RULES.md, the maps and the engine notebook change only your lines and commit them soon.
- Push your own branch yourself. Into `0.5.0` merges the coordinator, after the report of a game run. Into `main` goes only a released version, by its release session.
- **From a branch to the common result, four steps.** [OWNER] 22 December 2026 18:46 Minsk · «Каждый судит свое» · «Потом мержится» · «Потом тот, кто мержил судит апстим ветку, корректно ли сменилось» · «И кто-то один главный потом тестирует всё вместе».
  1. **The seat judges its own work.** Its tests, its cases in the game, its own claims through `/fable-judge`: what was run, what was seen, what stays open.
  2. **The branch is merged**, one at a time. A branch does not wait for the others.
  3. **Who merged judges the upstream branch.** Everything of the feature arrived, nothing of the others was lost or reverted, the build and the tests of the whole branch pass. A conflict is settled together with the seat that owns the lines.
  4. **One chief tests everything together** in the game: the features side by side, their neighbours, both languages, frame cost. For 0.4.2 this is the release session, for 0.5.0 the coordinator. A fault goes back to its seat and starts again at step 1.
- The one independent reviewer of a release batch ([house rule 31](HOUSE_RULES.md)) stays, for 0.4.2 Nikolai ordered a strict review himself.
- After the merge the folder and the branch are removed by the seat that made them ([house rule 54](HOUSE_RULES.md)).

- Every session answers for its own files, by the same word of the owner. Do not test, waive or mark as checked the code of another session. The guard test-after-code keeps to it since 22 December 18:50: it stops, clears and waives only the entries of the session that wrote the code. `--status` also shows the entries of others and those without an owner.

## 6. Document numbering in team mode

Look up the largest used number right before writing, in the file and in the open branches, and take the next one. Inside a feature branch a new plan or research gets `NEW_<slug>`, the coordinator gives the number at the merge. EXP numbers and bugs live in KUMM, where everybody sees the same files.

## 7. Machine resources — singletons and locks

Free for all at once: reading, builds, offline stands, documents.

🔴 One at a time without a lock file, so look at the processes first (`tasklist | grep -i UAssetGUI`): **UAssetGUI**. Two copies at once gave a table without its rows on 22 December at about 18:19, the caller stopped on it.

🔴 One at a time, under the machine lock: the game, its folder, the saves and the settings of the owner.

- `node D:/work/ai_sandbox/_tools/machine-lock.mjs take --who kumm-<name> --what "<why>" --minutes <n>`, `release` right after the run.
- The release goes first. Prepare the whole case list before taking the lock and run it in one go.
- Return the installation, the saves and the settings as they were and compare the hashes.
- Stop only processes you started, by their id.

🔴 Only on Nikolai's word: a publication, a release, a deletion of shared data.

## 8. Context budget — a resource the Manager balances

A work is cut so that one chat can finish it. A seat that notices its context running out says so in one line, commits and leaves the next step in its plan. A fresh window goes on from the branch.

## 9. Launch and stop

Every launch follows the exclusive profiles of [house rule 5](HOUSE_RULES.md). Confirm Astra 6.3 with xhigh and full-access Auto, or Claude Opus 5.6 with xhigh and auto, before sending a task. Project-only Auto and pending settings fail the check. Apply this to helpers, reviews and both coordinator routes. [Decision](PROJECT_HISTORY.md#28-december-2026--required-astra-launch-settings).

For coordinator-launched colleagues use [house rule 5](HOUSE_RULES.md) and `tools/open_chat.mjs`. The coordinator supplies a queue for each seat. Every helper works through its own context window, reports progress and blockers directly, and runs `/end-chat-soft` at its own soft threshold. Send the coordinator the private handover location and outstanding work before leaving. The number of seats follows the current request.

**Coordinator succession on context closure.** At every context-driven closing, the outgoing coordinator alone starts one successor by [the procedure of the shift](AGENT_GUIDE.md#the-coordinators-shift). Helpers continue in their existing chats. When automatic relay owns the handover, verify its result and send no line of your own.

Before handing over, check each active queue and assign the next independent task where needed. A coordinator warning or closure never triggers a helper stop. Transfer reporting to the successor while the helpers continue. [Owner decision, 28 December](PROJECT_HISTORY.md#28-december-2026--independent-helper-windows).

[OWNER] 27 December 2026 14:54:12 Minsk · «И регулярно поднимайте новых координаторов по одному, когда старый переполнен и закрывает его чат».

**Launch.** Nikolai opens a window. The session runs `/resume` in full, reads this document and the board, writes to the coordinator, gets a work, joins the board. **Who coordinates:** the session Nikolai names in its own window, his word beats the board. When several windows open at once and he named nobody in yours, first ask the live sessions whether he named one of them. Take the seat `coordinator` only after their answers, and hand out no work before that. On 22 December at 22:02 two windows handed out the same works for two minutes: one had taken the free seat, the other had his words «ТЫ ГЛАВНЫЙ АГЕНТ - КОАРДИНАТОР». The coordinator checks `ListAgents` between his own steps and writes to new sessions first. This document belongs to the re-read core while the team works.

**Stop.** Finish at a clean cut: commit, push, release the lock, close the row with `leave`, report. The coordinator carries the open ends into `STATUS.md` and clears the rows of sessions that are gone.

## Role contracts

For KOMP the coordinator names the outcome KRINIK needs next. Helpers report what they verified towards it and what prevents him from playing. The release seat tracks the installed build and public artifacts separately. On a handover apply [rule 62](HOUSE_RULES.md#kriniks-commission) to the remaining queue.

**Coordinator.** Actively direct the helpers under [house rule 5](HOUSE_RULES.md). Keep a current task and the next available task for each helper on the board. Check progress in RemoteLLM between steps and during long runs. Review evidence, clear blockers and replenish the queue before it runs out. Integrate verified work on the release branch, maintain the plan and `STATUS.md`, and collect questions for Nikolai. Coordinate the team while taking a task of your own. Keep the agreed scope and publication boundaries.

**Release session.** Owns one release from the candidate to the publication: its branch, its folder, the game runs of the candidate, the questions about its contents. May hand out parts of its release and tells the coordinator about it.

**Feature seat.** Carries one work from research to a report of a game run. Decides on the implementation inside its files. Asks before touching the files of another seat or a shared build step. Hands over nothing that has not run.

**Reviewer.** One fresh subagent of the chat of the coordinator for the whole batch at the end, never a seat or a chat of its own, [house rule 31](HOUSE_RULES.md). Gets the plan, the change and the evidence, not the author's reasoning.
