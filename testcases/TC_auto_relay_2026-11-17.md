# Test cases — the auto-relay skill: a long autonomous run hops from chat to chat (KAIF decision №160)

**Created:** 2026-11-17 · **Under test:** `.claude/auto-relay/relay.mjs`, `.claude/hooks/relay-hook.mjs`, `.claude/auto-relay/open-chat.ps1`,
`.claude/skills/auto-relay/SKILL.md`, the wiring in `.claude/settings.json`, the export of `OFF` from `tools/hooks/autonomy-guard.mjs` ·
**Version/build:** KUMM after `d5f102b` + this work; VS Code 1.123.0, extension `anthropic.claude-code` 2.1.326, Windows 11, VS Code elevated
(«KUMM - Visual Studio Code [Administrator]»), the agent's shells at the high integrity level (S-1-16-12288)
**Test basis:** the owner's guide `KAIF/ideas/auto_relay_windows_guide.md` (KAIF `e34fd93`) §5 acceptance and §6 risks; the owner's task relayed by the KAIF
session 2026-11-17 11:02 (STATUS «FIRST NEXT CHAT — item 1», checks 1–6); the KAIF session's two extra risks of 11:26 (a Stop blocked by another hook;
STATUS freshness by a commit, not by mtime).

## 1. Goal vector

Achieve: when the owner starts `/auto-relay <task>`, every chat of the run closes by the project's own closure, and after its farewell a new chat opens by
itself in the same VS Code window and continues from STATUS.md — with no second window gauge, no second handover document, never two agents at once,
never a key pressed into the owner's work.

## 2. Requirements under test

| # | Requirement (EARS sentence) | Fit criterion (Scale · Meter · Target) |
|---|---|---|
| R1 | WHEN the run's chat ends with the marked farewell of an accepted closure AND STATUS.md is committed after the chat started, the Stop hook shall start the opener | `relay.log` «relay → chat N of M» · e2e · present |
| R2 | WHILE the old chat is not quiet (a write < 10 s ago, or the last record not a text answer), the opener shall not open a chat | e2e: a blocked stop («Stop hook feedback» last) opens nothing for 1.5 s, opens after the one-line answer |
| R3 | IF the stop is not a farewell, or another chat's, or STATUS.md is not committed / has edits, THEN nothing shall open | e2e, self-test · 0 openers |
| R4 | The relay hook shall never block a stop | e2e: Stop stdout empty in every case |
| R5 | WHEN the next chat gets «resume auto-relay continue», the hook shall order `relay.mjs continue`, then /resume | e2e: the order text |
| R6 | WHEN the chat limit is reached or the owner says a stop word, the run shall end and the autonomy mode the relay set shall go off | e2e |
| R7 | The opener shall press nothing while the owner's keyboard / mouse were used < 3 s ago, and Enter only into this project's VS Code window | live run L2 · `relay.log` «idle … s», «sent … to 'KUMM - Visual Studio Code…'» |
| R8 | The deep link shall open a new chat tab with the text, not sent | live run L1 · the owner's eye / the new session's transcript absent |
| R9 | The old hooks shall behave as before (the autonomy guard, the farewell hook, the budget gauge) | `node tools/test-guards.mjs` 308/308 · `context-budget.mjs --check` 38/38 |

## 3. Cases

| ID | Case | Expected | Status |
|---|---|---|---|
| S1 | `node .claude/auto-relay/relay.mjs --check` | `auto-relay self-test: 22/22` | — |
| E1 | `node .claude/auto-relay/e2e.mjs` (copies in `KUMM/.work/`, own git repo, dry opener) | `e2e: 19/19`, the scratch folder gone | — |
| G1 | `node tools/test-guards.mjs` · `node .claude/hooks/context-budget.mjs --check` after the `OFF` export | 308/308 · 38/38 | — |
| M1 | mutant: `turnFinished` skips `user` records | E1 «blocked stop: no chat opened» goes red | — |
| M2 | mutant: the Stop hook spawns without the farewell mark | E1 «a plain stop … nothing opened» goes red | — |
| L1 | the deep link by hand: `Start-Process "vscode://anthropic.claude-code/open?prompt=…"` | a new chat tab with the text, not sent | fail 11:37 / 11:41 / 15:20 — no tab in any window. **Cause found 15:21:** `ELECTRON_RUN_AS_NODE=1` inherited from the extension host makes the handler `Code.exe --open-url` run as Node. |
| L1′ | the link from a shell WITHOUT `ELECTRON_RUN_AS_NODE`, with `&windowId=2` (KUMM's number from `code --status`) | the link reaches the KUMM window | pass 15:21 — the KUMM window shows VS Code's «Allow 'Claude Code for VS Code' extension to open this URI?» (frame `.work/launcher54/relay_l1_kumm2.jpg`); the tab itself waits for the owner's «Open» / «Do not ask me again» (a security consent — his). NOT isolated (relay judge 15:33): KUMM was probably the last active window too, so windowId routing is read from VS Code's source, not observed — the isolating case is L1″ |
| L1″ | after the owner's tick: KAIF focused last, the link with `windowId=2` | the tab opens in KUMM, not KAIF | — waits for the tick |
| L0 | `open-chat.ps1 -Folder <KUMM> -WindowIdOnly` (the bounded `code --status` path of the script itself) | `relay.log` «window [2] is KUMM», nothing raised | pass 15:34 — found in 3.6 s, the temp file removed |
| L2 | the opener by hand: `open-chat.ps1 -Folder <KUMM> -Prompt "Ответь одним словом: открылся"` from the elevated shell | the new chat answers; `relay.log` «sent» | — |
| L3 | the live chain: a run's real closure → the next chat opens by itself and runs `relay.mjs continue` | `relay.log` relay → open → sent; the new chat's first command `continue` | — |
| C5 | `CLAUDE_CODE_SESSION_ID` in the agent's shell (check 5) | not empty | — |
| C4 | the hooks' `os.tmpdir()` (check 4) | `F:\Temp`, never `D:\Temp`; the relay keeps no tmp memory at all | — |

### Part N · the next chat opens in RemoteLLM, 2026-12-23

#### Shift engine

1 January 2027 · [Decision](../PROJECT_HISTORY.md#1-january-2027--shift-engine). INTENT: the launcher selected Codex on every omitted engine. Expect continuity and explicit selection for shifts. Rule 5 permits Claude Opus 5.6 Auto xhigh and Codex Astra 6.3 full-access Auto xhigh.

- [x] Check automatic and manual handovers from both parents with no override, explicit selection and same. Preserve the single assignment after active settings are confirmed.
- [x] Reject wrong model, lower effort, pending or incorrect permissions, unknown engines and helper overrides before delivery. Retry on a fresh isolated fixture.
- [x] Compare real RemoteLLM previews. [Results](reports/2027-01-01_shift_engine.md). At the normal threshold, observed one confirmed handover from Codex to Claude. No early launch.

The VS Code route (R7, R8, L0 to L2) is gone together with `open-chat.ps1`: the owner works in RemoteLLM now. His order of 2026-12-23 03:09 stands in STATUS.md, the run block.

| ID | Case | Expected | Status |
|---|---|---|---|
| N1 | `next-chat.mjs --look` in a live chat | names this chat, its mode, model and effort, opens nothing | pass 03:13 |
| N2 | `next-chat.mjs --way remote` with a harmless prompt | a chat in RemoteLLM answers by itself, same mode and model, project hooks run | pass 03:13, chat 190ea313, answer «готово», mode auto, archived afterwards |
| N3 | the same `--way cli` | a background session answers | blocked 03:13: «Workspace not trusted», the consent is the owner's |
| N4 | `e2e-remote.mjs`: `relay.mjs open` against a fake server | nine cases, among them: the mode is copied and never raised, a chat without its message is no reason for a second one, the key is in no log | pass 9/9, red with the mode raised on purpose |
| N5 | `--until`: a second before and at the time | before: next chat, at the time: the run ends | pass, self-test 24/24 |
| L3 | the live chain: a real closure opens the next chat, its first command is `relay.mjs continue` | `relay.log` relay → open → RemoteLLM chat …; continue | open, comes with the first closure of the run |

### Part T · RemoteLLM team chat, 26 December 2026

[Rule 5](../HOUSE_RULES.md). INTENT: the team opener copies a permission string and looks for a Claude session. New KUMM helpers and coordinators must enter project Full Auto before receiving work. RemoteLLM exposes that mode separately (app/src/api.ts enableFullAuto, server/src/http.ts and runtime.ts, 26 December).

- [x] T1. Run the team opener with a Codex parent for each role. Same KUMM project, gpt-6.3-astra with medium effort for a helper and high for a coordinator, Full Auto confirmed before the message on the test server.
- [x] T2. Return an inactive mode. Nonzero exit, no prompt and no second chat. Fresh valid runs passed.
- [x] T3. Check the real helper in RemoteLLM and exchange progress. [Report](reports/2026-12-26_team_modes.md) distinguishes a running turn from a new launch.
- [x] Neighbours. All nine ordinary relay checks still pass. No second live team chat was started.

### All KUMM successors, 26 December 19:26 Minsk

26 December 19:29 Minsk. `node .claude/auto-relay/e2e-remote.mjs` passed 14/14 on the isolated endpoint. The live `next-chat.mjs --look` selected KUMM, Codex, high coordinator effort and Full Auto. No live successor was created.

Run the local RemoteLLM fixture. Expect each successor to confirm project Full Auto before delivery even if its parent used a different mode. Reject a deferred change, refusal, wrong chat or Full Access. An unknown parent or offline service must leave the assignment unsent. Check both team roles and the automatic relay without opening a real chat.

### Autonomous helpers, 28 December 2026

Expect a KUMM helper to start on Codex gpt-6.3-astra at xhigh with active project Full Auto. Check the actual chat before delivery. A mismatched model, lower effort, pending change, or conflicting inherited engine must deliver nothing. Verify the assignment includes the coordinator ID, continuous work, reporting, soft closure and isolated handover. A coordinator keeps its own settings. For the live request verify three distinct working chats and their acknowledgements. Assess closure only when each chat reaches its own threshold.

## 4. Not covered (risks named)

- An archived parent cannot be matched. The opener reports failure.

- The extension's Stop hook kills a detached child when the hook exits — only L3 shows it (the opener writes «open: waiting…» first).
- A Windows foreground lock when the owner is in another app (a game, a browser): the window may not come forward → `FAILED`, Enter not sent; the owner
  sends «resume auto-relay continue» by hand. Seen only in L3 with another app in front.
- An unknown future transcript record type after the farewell makes the opener wait (fail closed) until the 30-minute `FAILED`.
