# KAIF bug 41 — a reply after the marked farewell overwrites the farewell file

> **Created:** 2026-12-11 · on the owner's word 22:45 («чини хук» · «и баг в апстим каиф»)
> **Severity:** S2 — the next chat's entry point lost its handover
> **Status:** fixed locally in KUMM `tools/hooks/farewell-capture.mjs` (2026-12-11 22:46); the KAIF `stop-farewell-capture.mjs` not checked yet
> **Outbound:** KAIF origin — this ticket

**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/236

## Description
The soft closure ends with the marked farewell (`<!-- farewell -->`), and the Stop hook writes it into `FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md`.
Another Stop hook of the same stop (here the Russian reply check) then asks for a correction; the agent sends the correction as a new short
message. On that stop the farewell hook takes its unmarked branch — the closure turn is still «closed», and the state file written by the
marked branch carries `closureId: "marked"`, which never equals the turn's closure id — and writes the one-line correction over the farewell.

## Steps to reproduce
1. Close a chat with `/end-chat-soft`; the farewell ends with `<!-- farewell -->`.
2. Let any Stop hook block that stop and ask for a correction of a word.
3. Send the correction as a separate message.

## Expected result
The farewell file keeps the farewell.

## Actual result
The farewell file holds only the correction line (KUMM, 2026-12-11 22:45; the owner saw it and asked to fix the hook).

## Build · Environment · Evidence
KAIF 2.11 in KUMM; Claude Code, Windows 11; the local hook `tools/hooks/farewell-capture.mjs` lines 128–150 (marked and unmarked branches).

## Local remediation
The marked branch records `transcript` in the state; the unmarked branch returns when the state is `marked` for the same transcript. Lesson
EXP-0657: after the farewell nothing else is sent — a correction goes into a re-sent full farewell. Proposal for the origin: the same guard in
`framework/hooks/stop-farewell-capture.mjs`, and `/end-chat-soft` Step 5 saying that a Stop-hook correction re-sends the whole farewell.
