# Read and extend the game maps

30 December 2026 · [Command results and live activation limit](reports/2026-12-30_game_knowledge.md) · [Owner request](../PROJECT_HISTORY.md#30-december-2026--use-and-extend-game-knowledge) · [Existing reminder](../tools/test_engine_knowledge.mjs)

Goal: Before a game operation the active agent receives the relevant verified routes, maps, tools and known failure cases. Keep new evidence for the next shift. Reuse the KAIF work-area reader and its session-scoped checks.

- [x] Read the live registry in KUMM. Check both client registrations, agent skill copies and a real read-only game tool. No unrequested game launch.
- [x] A new session cannot start a known game operation before reading. An unrelated shell command and a read of the sources still work. Test Windows paths, a new wrapper, Claude and Codex inputs, another game and an agent with a separate session.
- [x] Read the matching route and repeat. An edited note or context reset requires another read. A failed operation can still reveal useful knowledge.
- [x] A normal stop with an open observation requests documentation. A declared new fact blocks reuse until it and its evidence are saved. A repeat needs a reason. Check a missed fact, stale evidence, recovery and a clean retry on isolated files.
- [ ] Preserve guard cleanup, menu exit, restoration and explicit owner stops. Check the existing reminders and no new work on the game thread. Recovery cases passed. No live owner stop was requested.
