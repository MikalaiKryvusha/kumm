---
name: strict-code-review
description: Enable strict independent review of completed large batches in this chat. Assign one independent reviewer in a chat of his own per large batch. The primary agent verifies corrections. Triggers include «строгое независимое ревью», «строгое ревью кода», «строгий аудитор» and «прогони аудит сборки».
---

# Strict code review for this chat

On activation, tell the owner which request enabled the mode. It applies to this chat until the owner ends it. A question about review does not itself enable the mode. Follow [house rule 31](HOUSE_RULES.md).

1. Define one substantial deliverable with its plan, acceptance criteria and failure cases. The primary agent checks the plan before implementation. Revisit it if evidence changes an assumption.
2. Finish the batch and run its checks. Small edits, commits, individual fixes and test cases belong to the same batch.
3. Assign **one independent reviewer once for the entire large batch**. In KUMM he works in a chat of his own, opened by `tools/open_chat.mjs`, a fresh one for every round the owner has ordered, [house rule 31](HOUSE_RULES.md). A subagent is not enough for a strict audit. Give that reviewer the plan, exact diff including new files, affected entry points and test results. Omit the author's rationale. Ask for one consolidated report with file and line, failure scenario and an observable check. Use claims from comments to challenge the code. Review correctness, cost, recovery, previous behavior and missing coverage.
4. The primary agent verifies the findings, fixes confirmed defects and reruns the affected cases and adjacent workflows. Record counterexamples and explain refutations. Do not start a new reviewer or another independent round for corrections. A new review requires a distinct large deliverable or an explicit owner instruction.
5. Record the review outcome honestly, including any unresolved risks. A missing independent review remains pending. Review mode grants no permission to publish, send or push.
