# Coordinator engine selection · 1 January 2027

## Work

Preserve the selected engine on both succession routes and allow an explicit switch. [Rule 5](../../HOUSE_RULES.md) and [cases](../TC_auto_relay_2026-11-17.md#shift-engine).

INTENT: the launcher selected Codex on every omitted engine. Expect continuity and explicit selection for shifts. Rule 5 permits Claude Opus 5.6 Auto xhigh and Codex Astra 6.3 full-access Auto xhigh.

## Contour

RemoteLLM in KUMM, live previews on the registered parents of coordinators 57 through 59, isolated local fixture for creation and delivery. The owner directed the current coordinator to keep working.

## Runs

- 2027-01-01 08:34 Minsk · `node tools/open_chat.mjs shift 60 KUMM claude --look` refused the new syntax before the change.
- 2027-01-01 08:35 Minsk · `node .claude/auto-relay/e2e-remote.mjs` before and after the change. Ran the preview for claude, same and omitted selection.
- 2027-01-01 08:36 Minsk · `node .claude/auto-relay/relay.mjs --check`, `node .claude/auto-relay/e2e.mjs`, `node testcases/tools/kaif_helper_handoff.mjs`. Read each actual parent engine via GET and called `openNext({from:parent.sessionId,look:true,role:'coordinator'})`.

## Checks

Hygiene: Remote fixture 32/40 before and 40/40 after. Relay self-check 24/24, dry run 21/21, private helper and root handoff checks passed. The fixture verifies no dispatch on pending or downgraded settings and exercises both default engines.

Functional run: the live read-only preview returned claude-opus-5-6 xhigh auto from Claude and gpt-6.3-astra xhigh full-access from both Codex chats. Explicit claude also selected the required Opus profile from Codex. No live creation or delivery in this check.

## Found

- The old default always selected Codex, and the CLI rejected an explicit Claude selection. The parent of coordinator 58 used Claude. The original launch arguments were not recovered.
- TWINS: both the automatic relay and the shift command call openNext. The shared policy covers both. Only shifts accept engine arguments.

## Traces

.work/coord59/relay_red.log and relay_green.log. No authentication data or chat contents retained.

## Verdict

Pass for selection and isolated dispatch. Live receipt remains for the next authorized handover.
