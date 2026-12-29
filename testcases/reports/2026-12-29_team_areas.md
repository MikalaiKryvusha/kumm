# Independent KUMM development assignments

Created 29 December 2026 in Minsk. Parent [owner decision](../../PROJECT_HISTORY.md#29-december-2026--parallel-development-of-different-mods), [cases](../TC_coordinator_work.md) and [constitution](../../TEAM_CONSTITUTION.md#independent-assignments).

## 1. Work

INTENT: the old monitor identified idle sessions but accepted two busy people doing the same work. The team must advance separate approved changes at the same time. Give the coordinator an area too. Detect conflicts at dispatch and refuse a second board claim under the existing exclusive lock.

## 2. Contour

KUMM is a multi-mod game project with several isolated feature worktrees and one protected installation. Game access and release are high risk. The operator owns that boundary. The two independent C++ changes share an item level and identity contract. Neither requires another game client. The coordinator handles release integration.

### Adoption of the existing team

| KAIF practice | Decision for this team |
|---|---|
| Existing constitution sections 1–9, board and activation | Keep the local constitution and one live board. Initial KAIF check returned 0. |
| Naming and ownership | Keep seat IDs and worktree branches. Add a stable key for each independent area. |
| Communication and escalation | Keep direct peer interfaces, short reports, decisions through the coordinator. |
| Git, integration, numbering, CI | Preserve project branching, review and merge procedure, NEW placeholders and existing gates. No CI change requested. |
| Locks and context | Keep the machine lease and independent handovers. A busy game operator does not occupy another developer's worktree. |
| Launch and stop | Keep current verified profiles, owner-approved size, private handovers and one coordinator. |
| Missing control | Owner approved the assignment and correction skills, launch check, board exclusion and hook alerts. |

## 3. Runs

2026-12-29 19:42–19:45 +03:00. `node .kaif/kaif-core.mjs check`, `node tools/team-board.mjs show`, `node tools/open_chat.mjs .work/coord41/npc41.txt "KOMP 0.7.0 · npc41 · Генерация NPC и существ" helper` and the corresponding quality41 brief. Verified live engine settings, separate worktrees, board and direct replies.

2026-12-29 19:45–19:54 +03:00. `node tools/team-board.mjs directions` was unknown before the change. The new CLI lists all three owners. `node tools/open_chat.mjs .work/coord41/npc41.txt "NPC duplicate" helper --look` refused the occupied area with code 2 before opening a chat. Ran `node tools/test_coordinator_work.mjs`, `node tools/team-board.mjs --selftest`, `node tools/test_engine_knowledge.mjs`, `node .claude/auto-relay/e2e-remote.mjs` and the core check again after adding mandatory keys on join. Both new Codex skills passed quick_validate.py.

## 4. Checks

At 20:02 Minsk the live launcher command against the isolated RemoteLLM fixture passed 30/30. The first helper reserved the area before the server created the chat. The second launch during entry made zero server requests. The verified chat replaced the reservation in one board write. The original fixture recycled a chat ID, so the existing registration guard stopped it before delivery. A unique fixture ID preserved the guard. The separate concurrency case also rejects a different full ID sharing its first eight characters.

Hygiene: simulated simultaneous claims, unknown key, denied duplicate, blocked owner, explicit release, takeover, retry, retired peers, competing work labels and both registered client commands passed. Eight concurrent writers preserved all ten board rows, existing launcher suite 28/28.

Functional run: actual board, worktree inspection and RemoteLLM confirmed coord41 on Anvil, npc41 on actor creation and quality41 on weapon and armor quality. The real launcher rejected the duplicate preflight. The developer chats agreed to pass an existing level without another draw. Actor factory and item quality source files changed in separate worktrees. Neither future feature was installed.

## 5. Found

- The previous coordinator reminder could remain silent on duplicated active work. A check of availability alone was insufficient.
- The original launch check could miss a second request during the new developer's entry ritual. At 20:00 Minsk `node tools/test_coordinator_work.mjs` reproduced simultaneous requests on the isolated board. Only one reached the provider double. A pre-creation failure released the area. Uncertain delivery kept the claim, another developer could not clear it, and the active coordinator could release it by exact ID. A topic spelled with unrelated keys requires human or coordinator judgment.

## 6. Traces

The board and launch briefs remain private. The [board](../../tools/team-board.mjs) provides the single ownership lookup. [Pre-dispatch](../../tools/hooks/team-dispatch.mjs) is registered for explicit RemoteLLM message tools. On clients that wrap messages inside other tools, the launch preflight, board lock and existing coordinator dispatcher remain active. No extra network poll. The hook never sends messages or changes another seat's assignment.

## 7. Verdict

Pass for explicit assignments and board claims. A real-time comparison of chat contents is outside scope. Use /team-rebalance for missing, stale or overlapping work. Existing independent review and handover constraints remain.
