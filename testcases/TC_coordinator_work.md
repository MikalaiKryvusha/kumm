# Coordinator availability checks

Created 29 December 2026. Parent [team rules](../TEAM_CONSTITUTION.md). [Owner correction](../PROJECT_HISTORY.md#29-december-2026--coordinator-assignments). [Report](reports/2026-12-29_coordinator_work.md).

Goal. Keep active KUMM helpers programming while approved work remains. The coordinator queues the next testable change in advance and confirms delivery. An idle chat with a stale busy board row must be detected during the current turn. No automatic task authoring or messaging.

- [x] Reproduce the 13:20 event with the real project dispatcher and three idle seats. Expect one named instruction in the coordinator's context. Check busy board, waiting and free rows. Confirm real assignments through list_chats.
- [x] Confirm quiet operation for working peers. At the context cut, prioritize handover over new tasks. Exclude closed and archived seats, other projects, unrelated chats, helpers and nested agents.
- [x] Exercise unavailable service, malformed state, ambiguous identity, retry and cooldown boundary. No secrets, message text, server address or game access in the output.
- [x] Run against the active project, both client registrations and the existing hook checks. Verify at most one local GET per sampling interval on routine tool events and prompt recheck on an incoming peer message. Never change an explicit owner stop.
