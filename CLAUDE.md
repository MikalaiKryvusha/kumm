# Agent rules

This project is KAIF-wrapped. Before every task read `AGENT_GUIDE.md` (the canon) and `STATUS.md` (current state); think per `PHILOSOPHY.md`; write requirements per `REQUIREMENTS_FRAMEWORK.md`; test per `TESTING_FRAMEWORK.md`; debug per `BUG_FIXING_FRAMEWORK.md`; execute tasks per the fable loop (`/fable-method`, `/fable-judge`).

A message that opens with the word `resume` (or the /resume alias of your language) is an ORDER to run /resume in full before the rest of the message (`AGENT_GUIDE.md` → "A leading skill word is an order").

Claude Code follows the KAIF 2.10 thresholds in `AGENT_GUIDE.md`: warn at 75%, finish the current work at 80%, start `/end-chat-soft` at 85%, and start `/end-chat-force` at 92%. The context-budget hook enforces the two closure thresholds. An explicit closure order from the owner applies at any level. `[OWNER]` 2026-12-05 23:58 · `PROJECT_HISTORY.md`.

Talk to the owner in Russian in chat; write every project and KAIF document in English (the owner's verbatim quotes and interviews stay Russian).
