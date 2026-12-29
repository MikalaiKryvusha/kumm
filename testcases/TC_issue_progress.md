# GitHub issue progress reminders

Created 29 December 2026. Parent [owner rule](../HOUSE_RULES.md#github-issue-progress). [Decision](../PROJECT_HISTORY.md#29-december-2026--github-issue-progress).

Goal. Keep issue history useful when progress precedes the public release. The agent determines what is material. Neither the hook nor the tests send anything. Use the same registered project routes as the [coordinator checks](TC_coordinator_work.md).

- [x] Both clients. Submit a numbered issue, direct issue link and Russian issue prompt. Expect a reminder to find the correct repository and read all comments before posting a verified new development. Include a reminder on an issue-linked change, saved bug or run report, commit, push and handover even without a number.
- [x] Skip routine reads, failed writes, nested agents and comment sends. Do not copy prompts, paths or stdout into the reminder. In a team only the coordinator publishes. No automatic closure, announcements or network access by the new logic.
- [x] Run against a real open issue and comments, compare current evidence, post only a material difference, then read the result. A second review of the same evidence must yield no new comment. Distinguish an unavailable conversation from one without comments.

[Execution and limitations](reports/2026-12-29_coord39.md).
