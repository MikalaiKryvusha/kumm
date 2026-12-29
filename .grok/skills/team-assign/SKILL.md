---
name: team-assign
description: Allocate independent KUMM development work to active RemoteLLM seats. Use before opening a helper, splitting an order or taking a coordinator shift. Russian triggers include «раздели работу», «распараллель разработку» and «распредели задачи».
---

# Assign separate outcomes

Read TEAM_CONSTITUTION.md, Independent assignments, and house rule 5. Use /team-deployment for team design. Keep the approved headcount and engine profiles.

1. Compare `node tools/team-board.mjs show`, `node tools/team-board.mjs directions`, RemoteLLM list_chats, the current plan and existing worktrees. Include your own change. Exclude closed and closing seats. Select separate useful changes to the product. Give one mod to one implementer. Share an existing finding or a small interface instead of assigning the same research twice.
2. Keep the same stable lower-case area key for a mod across shifts, e.g. npc_generation or item_quality. Check `node tools/team-board.mjs directions npc_generation` before assigning it. Exit 1 names the existing owner. Use /team-rebalance on a conflict. For a new seat verify a separate worktree. A second version of the same mod still needs coordination with its owner.
3. For an authorized launch use tools/open_chat.mjs with a UTF-8 brief beginning with resume. Include exactly one `--work "[npc_generation] Build the encounter group"` or the corresponding area and deliverable, branch, owned files, acceptance observation, next independent change, boundaries and reporting address. Check --look first. For an existing seat start an assignment message with `[npc_generation]`. Use send_message on the verified chat ID. Ordinary coordination messages need no prefix.
4. Each seat sets KUMM_TEAM_SESSION to its own REMOTELLM_CHAT_ID and uses `node tools/team-board.mjs join npc41 --session "npc41 [id]" --branch feature/creature-generator --work "[npc_generation] Build the encounter group" --doing "Pass initial attributes, then handle retry"` or set --busy with its actual values. Keep the current outcome and next step in Doing. Run directions and confirm the acknowledgment and worktree before a second dispatch. Verify that every independent owner is moving a separate feature forward. Integration stays with the coordinator.
