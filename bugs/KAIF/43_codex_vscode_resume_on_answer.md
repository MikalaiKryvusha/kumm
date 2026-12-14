# KAIF improvement request: resume the originating Codex VS Code thread when an owner saves an interview answer

kaif-fp: tools/contour/review.mjs I8 I31 :: codex-vscode-resume-on-answer :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/238
**Autocapture:** KAIF 2.11 · KUMM · programming · Russian · English skills and Russian contour · origin · Codex in VS Code · Windows · Node v24.15.0
**Dedup attestation:** Local `rg -ni 'waiter|wake.*codex|codex.*wake' bugs/KAIF` found no match. GitHub searches for `"VS Code" "waiter"`, `"Codex" "wake"` and `is:open "waiter" "agent"` found field reports and unrelated issues, including #163 on batch notices.

## Gap

Owner-reviews I31 says “Process termination is the answer-delivery channel.” The contour prints “the waiter (--wait) wakes the agent (OW6, I8).” This needs an explicit host integration and a way to verify receipt in the originating thread. A detached process can exit successfully after the assistant has ended its turn.

## Field evidence

KUMM interview 054, 14 December 2026, Minsk. Started the page and waiter as separate hidden PowerShell Start-Process children with redirected logs. No completion subscription was attached. The assistant ended its turn. The first save at 15:23:32 woke the waiter, which logged “questions left: 6 — apply it; while questions are left, start --wait again (the page stays open).” The server recorded all seven saves by 15:27:02. The owner had to send another chat message at 15:27:21. All answers survived. This demonstrates the detached launch gap. It does not establish that a subscribed host callback failed.

## Proposed change

Provide a supported Codex VS Code route for a saved answer to resume work in the same workspace and conversation. Verify host capabilities first. Bind the interview to its originating thread. Deliver a reference to each durable decision after save, consume the archived records in order, and acknowledge processed revisions. Group rapid saves without losing any. While a turn is active, notify it or queue the event. When idle, resume that thread through a supported extension mechanism. Respect normal permissions and treat owner answers as data scoped to the interview. Never inject text into an arbitrary focused editor or start a competing worker.

If the host cannot resume an ended turn, keep an active subscribed wait where possible and report the limitation explicitly. Give the owner a visible route back to the right thread. Distinguish “saved”, “waiter exited” and “agent resumed” in logs and guidance.

## Expected effect and its check

In the actual VS Code extension, save a partial answer after the turn ends. Without another chat message the same thread acknowledges it and continues eligible work. Save the rest in rapid succession. Confirm one application per revision, no duplicate page, no cross-thread delivery with a second workspace open. Test a busy thread, extension restart, a closed page without answers, an unavailable host API and a replayed notification. Record host receipt and the resumed action as evidence. This protects owner decisions and autonomy.

## Local remediation

Upstream proposal only at the owner's request. No local change to the listener, extension, hooks or launch policy.
