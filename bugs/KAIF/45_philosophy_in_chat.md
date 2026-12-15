# KAIF improvement request: name the applicable principle in chat when a finding changes the work

kaif-fp: PHILOSOPHY + hooks :: applicable-principle-not-surfaced-at-decision :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/241
**Autocapture:** KAIF 2.11 · KUMM · programming · Russian · English skills and Russian contour · origin · Codex on Windows · Node 24.15.0 · 15 December 2026
**Dedup attestation:** Local `rg -ni 'kaif-fp:.*(philosophy|principle)|principle.*(chat|voice|trigger|surface)' bugs/KAIF` found 33 on algorithmic cost. Open origin `gh issue list --repo MikalaiKryvusha/KAIF --state open --search '"principle" "announce"'` found none. GitHub issue searches for "PHILOSOPHY" "chat", "Occam" "hook", "principle" "additionalContext" and "принцип" "озвучить" found no match on both fields. Related #200 concerns computational cost, #240 concerns general mechanisms and their acceptance.

## Gap

The local PHILOSOPHY says “Do not multiply entities without necessity.” The entry ritual names the principles. There is no corresponding step to apply one visibly at the moment new evidence changes an engineering decision. An agent can quote Occam on entry, notice redundant work during execution and leave the owner to point out the connection.

## Field evidence

On 15 December a runtime trace showed 26 reads for 13 independent requests. Each request already had a selected result. A second calculation was discarded on that path. The agent discussed the absence of a measured frame-time regression. The owner had to prompt the agent to name Occam and require the single necessary read.

Verbatim owner direction, 21:43 Minsk: «Если во время работы агент "чувствует", что тут один из принципов срабатывает философии КАИФ - нужно написать явно в текст чата это замечание и принцип который тут срабатывает, как замеченное попадает на принцип, и далее работать с найденным с учетом озвученного принципа, скорректировать работу, как гласит принцип.»

## Proposed change (smallest that closes the gap)

Add a short rule to PHILOSOPHY and an optional nonblocking reminder in the hook module. When a concrete observation makes a principle relevant, tell the owner in ordinary chat before the next dependent action. State what happened, name the principle, explain the connection and say how the next action will change. Carry out that action and verify the result. If the current approach already fits, say what the evidence justifies keeping and check it. Reuse an existing progress update. Do not recite a checklist or report routine steps that reveal nothing new.

An event handler can prompt this judgment. It cannot observe understanding or verify semantic compliance by matching words. Use the existing prompt and tool-result events with a per-session limit for long runs. Only send fixed additional context to the main agent. No captured prompt, output, transcript or private reasoning in storage. Do not block a tool or force another turn. Include a decision-time check in independent review.

## Expected effect and its check

Replay the duplicate-read example. Before the next change, the agent should explain why Occam applies, remove the redundant read on the ready path and retain the one required read on the other path. Check counts independently of frame-time measurements. A statement that names the principle while leaving the decision unchanged without evidence fails. Test a second principle on a disproven assumption. Routine successful calls should add no public chatter. Verify long runs, concurrent sessions, malformed input, disabled hooks, subagents and restart. This protects simplicity, honest acceptance and owner oversight.
