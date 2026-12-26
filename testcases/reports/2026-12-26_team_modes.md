# KUMM team chats in RemoteLLM

## Work

[Rule 5](../../HOUSE_RULES.md), [T1–T3](../TC_auto_relay_2026-11-17.md). Start a single helper and exchange progress. Verify the mode before future team assignments.

## Contour

KUMM, Windows, Codex. Local RemoteLLM, its installed API and a test server. The first helper started before the owner gave the mode instruction.

## Runs

- 2026-12-26 12:13 Minsk · `openNext` through the local RemoteLLM API, with the explicit Codex model and KUMM helper effort. One chat created. `list_chats` identified it. `send_message` delivered directions for travel, brewing and map markers.
- 12:15–12:16 · inspected the local API and requested `POST /api/chats/<helper>/full-auto`. The response and nextSettings confirmed a deferred project mode. A later selection superseded that request.
- 12:17 · `node .claude/auto-relay/e2e-remote.mjs`, 9/12 before and 12/12 after the change. 12:33 · `openNext({role,look:true,...})` with the current Codex session, both roles.

## Checks

Hygiene: test server, exact order of create, tune, mode confirmation and prompt. No delivery when the returned mode was inactive.

Functional run: one working helper, two sets of work received in the shared folder and confirmed by the coordinator. The live preview resolved the KUMM parent and both roles. The changed opener has not created a second live chat.

## Found

- The parent permission string alone did not set Full Auto. Project scope and Full Access have separate endpoints. The live helper's final mode was Full Access after a separate selection.

## Traces

`.work/travel9/notes.md`, `.work/travel9/notes_brew.md`, RemoteLLM system events 485, 688, 744 in the helper chat.

## Verdict

Partial. Live coordination worked. The first future authorized team launch will exercise the new sequence against the real service.
