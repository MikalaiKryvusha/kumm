# Coordinator availability checks

## Independent assignments

[Run and limits](reports/2026-12-29_team_areas.md). Re-run with `node tools/test_coordinator_work.mjs`.

Run `node .claude/auto-relay/e2e-remote.mjs` with its disposable board and local server. During the first helper's entry ritual, a second launch for its area must make zero HTTP requests. Require an exact chat ID at handoff. Fail on a same-prefix impostor, a different area or a foreign cancellation. On a confirmed pre-creation failure release the area. Keep it on uncertain delivery until reconciliation.

[Owner order](../PROJECT_HISTORY.md#29-december-2026--parallel-development-of-different-mods). Expect a single owner per work area even for two concurrent joins. Exercise the real CLI and Codex and Claude hook registrations. Check a helper against the coordinator, two helpers with different descriptions for one mod, case variants, blocked ownership, missing area, an independent queue, explicit release and retry. A correction clears the alert. Ignore closed, retired, unrelated and nested sessions. Team work must never depend on a public service or send an automatic message. Inspect the active assignments and worktrees as a separate live case.

Created 29 December 2026. Parent [team rules](../TEAM_CONSTITUTION.md). [Owner correction](../PROJECT_HISTORY.md#29-december-2026--coordinator-assignments). [Report](reports/2026-12-29_coordinator_work.md).

Goal. Keep active KUMM helpers programming while approved work remains. The coordinator queues the next testable change in advance and confirms delivery. An idle chat with a stale busy board row must be detected during the current turn. No automatic task authoring or messaging.

- [x] Reproduce the 13:20 event with the real project dispatcher and three idle seats. Expect one named instruction in the coordinator's context. Check busy board, waiting and free rows. Confirm real assignments through list_chats.
- [x] Confirm quiet operation for working peers. At the context cut, prioritize handover over new tasks. Exclude closed and archived seats, other projects, unrelated chats, helpers and nested agents.
- [x] Exercise unavailable service, malformed state, ambiguous identity, retry and cooldown boundary. No secrets, message text, server address or game access in the output.
- [x] Run against the active project, both client registrations and the existing hook checks. Verify at most one local GET per sampling interval on routine tool events and prompt recheck on an incoming peer message. Never change an explicit owner stop.
