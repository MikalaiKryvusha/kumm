---
name: team-rebalance
description: Correct overlapping KUMM assignments, blocked or idle seats and handovers in an existing RemoteLLM team. Use on coordinator alerts, conflicting board claims or owner complaints about duplicated work.
---

# Restore one implementation owner per area

The launcher reserves launch_<area> before sending the brief. If an opening fails, check list_chats and the launcher result. A running or uncertain assignment keeps the reservation. After confirming the launcher stopped and no work was delivered, the active coordinator can run `node tools/team-board.mjs cancel-launch <area> <reservation-id>` using the exact last cell of that pending row. This command never closes a chat or removes an active seat.

1. Read TEAM_CONSTITUTION.md, Independent assignments. Compare `node tools/team-board.mjs directions`, `node tools/team-board.mjs show`, active RemoteLLM list_chats, actual file changes and the most recent direct reports. A different key for the same mod remains a collision. Check the real outcomes even when all seats say busy.
2. Keep the original implementer unless the owner decided otherwise. Stop only the duplicate task by a plain coordination message. Preserve work and have the duplicate seat send the minimum handover. Never close another session, overwrite its work or silently change its row. For an intentional transfer, the old owner releases the area via set --free --asking or moves to a distinct area with set --busy --work before the new claim.
3. Use /team-assign for the highest unclaimed approved change. A shared game stand limits live runs only. Give other developers independent code they can implement in their worktrees. A required independent review names the specific batch and writes no implementation. If no independent change remains, acknowledge availability. Respect explicit stops and each chat's own closure.
4. Check delivery and the new directions. When a claim fails, the board keeps its old row. Correct the assignment and retry only after release. A stale board row is reconciled against the exact closed chat and its handover before clearing. If contact is uncertain, keep unclaimed work with the coordinator. Report what changed for the owner, what is integrated and what is pending.
