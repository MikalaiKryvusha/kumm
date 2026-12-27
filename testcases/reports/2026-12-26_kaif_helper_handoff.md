# KUMM helper closure

## Work
[KAIF 47](../../bugs/KAIF/47_codex_helper_handoff.md). An independent Codex helper must save its own handover without editing or inheriting the coordinator's root documents.

## Contour
26 December 2026, Windows, Node 24.15, KUMM local KAIF 2.11. The owner stopped the affected helper. No chat creation or restart on the live service. The test substitutes RemoteLLM transport, uses the actual launcher function, temporary project files, separate thread IDs and synthetic usage transcripts, then runs the actual hook entry points in Node processes.

## Runs
From KUMM, run `node testcases/tools/kaif_helper_handoff.mjs`, `node .kaif/hooks/stop-farewell-capture.mjs --selftest` and `node .kaif/hooks/context-window.mjs --selftest`. The current thread still reported an observed hook at 15:39 Minsk.

## Checks
The initial helper run failed with “This closure still needs to save STATUS.md” after writing both private files. After correction all five test groups and both hook selftests passed. The root pair stayed unchanged on helper Stop, including a second Stop and a missing chat ID after binding. Missing, stale, empty and other-session files were rejected. Retrying after a partial handover succeeded. Forced closure allowed the private patch and rejected a root patch. An owner interrupt remained latched across delayed peer prompts. A real owner continuation remained possible. The coordinator still used both root files at the logical cut.

## Found
The final Stop capture was a second writer to the project root. Redirecting the initial validation alone would have lost the coordinator's farewell. The helper now keeps its validated file and closes only its own runtime.

## Traces
The fixture deletes its temporary project after each run. Regression tests and the local ticket contain the reproduction. The deployment-specific rules are in AGENT_GUIDE.md, HOUSE_RULES.md and .kaif/hooks/README.md. The two read-only skill copies were unchanged.

## Verdict
Local regression passed. Verify the first real helper launch when the owner requests one. Upstream KAIF delivery blocked at CLI authentication. The separate RemoteLLM queue report is [issue 122](https://github.com/JustTryingAI/RemoteLLM/issues/122).
