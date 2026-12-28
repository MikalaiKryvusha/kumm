# KUMM team launch modes

28 December 2026 · [Owner decision](../../PROJECT_HISTORY.md#28-december-2026--required-astra-launch-settings) · [Rule 5](../../HOUSE_RULES.md)

## Work

Require the exact engine, resolved model, xhigh effort and active Auto mode before delivering any first assignment. Keep the original three helper chats. A failed or pending change must send nothing.

## Contour

RemoteLLM app/src/ui/common.tsx and api.ts distinguish the project and full scopes. The local server's runtime.ts defers changes through the end of a busy turn. Claude uses permissionMode auto and the opus alias resolves to claude-opus-5-6. Codex requires both fullAuto and fullAccess. The two sets of fields are different.

## Runs

- 2026-12-28 16:08–16:14 Minsk. Read the actual chat profiles using `GET /api/chats`, compared active and nextSettings separately and verified both resolved model names against the app's model catalogue. Applied the requested changes through the app to the identified chats. No new agent was created.
- 2026-12-28 16:12 and 16:14. `node .claude/auto-relay/e2e-remote.mjs`, `node testcases/tools/kaif_helper_handoff.mjs` and `node tools/open_chat.mjs shift 33 KUMM --look`, also with same and the helper preview.

## Checks

Hygiene: 9/28 on the previous launcher, 28/28 after correction. Covered both coordinator paths, helpers, wrong identity, old Opus version, wrong effort, missing access, deferred settings and a downgrade between confirmation and actual readback. The five handover checks passed.

Functional run: the team launcher and automatic relay called the local test server through their normal command lines. The real server confirmed three resumed Codex helpers with xhigh and both flags true, the prior coordinator with the same profile, the separately requested project chat after its turn ended and the idle Opus 5.6 helper in auto at xhigh. The current coordinator initially had both changes queued. At 2026-12-28 16:19 Minsk a fresh `GET /api/chats` after the turn boundary confirmed the same coordinator and all three working helpers on gpt-6.3-astra with xhigh, fullAuto and fullAccess active and no deferred changes. No second coordinator was created.

## Found

- The old team opener explicitly selected project-only access. The old coordinator effort was high. The same-engine path could inherit the wrong model. The new opener resolves an engine-specific profile and independently checks the active server state before delivery.

## Traces

The local integration harness records the request sequence under a disposable root and removes the fixture afterwards. No account keys are written to the report. The live preview and chat states were read during shift 32.

## Verdict

Pass for the live profile audit and the isolated launch and refusal cases. Actual succession remains a handover operation.
