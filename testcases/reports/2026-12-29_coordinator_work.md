# Active helper checks · KUMM

## 1. Work

[Owner correction](../../PROJECT_HISTORY.md#29-december-2026--coordinator-assignments) and [cases](../TC_coordinator_work.md). Detect an idle KUMM programming seat during a long coordinator turn, even if its board entry still says busy.

## 2. Contour

Windows, KUMM local Codex and Claude project dispatchers, RemoteLLM. Read only the board and chat status through the existing local API. No autonomous sending. The coordinator assigns work and checks delivery. The hook runs on main tool completions and incoming prompts. Sampling ordinary tool events is limited to once every 20 seconds per session. A prompt requests a fresh check. A long tool call can postpone the next check. No background timer or system service.

## 3. Runs

2026-12-29 13:20–13:31 +03:00. `node tools/team-board.mjs show`, RemoteLLM list_chats, `node tools/test_coordinator_work.mjs`, `node tools/test_engine_knowledge.mjs`. Real assignments at 13:21. Verified live session timestamp at 13:27:39 and 13:31:40.

## 4. Checks

Hygiene: On the old registration the three-idle fixture failed at lake36. Both routes then handled idle, stale busy, archived, closed, foreign project, ambiguous, nested and cut cases, service failure, retry and cooldown. Existing engine reminder suite passed on both clients.

Functional run: Confirmed all three real chats idle. Gave each a code assignment with follow-up tests and verified all three working through the chat list. After installation the actual Codex dispatcher wrote a fresh session stamp in this chat. Compared active settings and live status with the board. No idle seats reported while all three were working. The idle signal was also exercised through a local HTTP stand with the two registered client commands.

## 5. Found

- 13:32–13:36 Minsk. The actual incoming context named quest36 at its own cut. Its board row was still free after handover. The local runtime recorded closed for both quest36 and pack36. Added a check for the closed or completed handover marker in addition to the board. Both registered routes passed the new case. The two replacements and continuing lake36 were verified working. No chat was restarted by the hook.

The earlier autonomy check addressed stopping the coordinator but missed a free helper during ongoing work. Stale board rows cannot establish availability. A helper at its own context cut needs a handover check.

## 6. Traces

The test server accepts only GET /api/chats. Fixtures use random identifiers and a disposable key. No chat contents or connection information stored. The live workspace keeps the session throttle marker under .work/coordinator-work.

## 7. Verdict

Pass for registered KUMM seats. No guarantee of an alert during an uninterrupted operation or outside a running coordinator session.
