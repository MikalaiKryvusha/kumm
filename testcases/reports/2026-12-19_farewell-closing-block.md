# Run report — the closing turn is refused until the farewell (bug 200)

**Work:** `tools/hooks/farewell-capture.mjs` after the bug 200 change, against the acceptance of `bugs/200_closing_turn_stops_before_farewell.md`: a closing turn that stops on a waiting line is refused once, the marked farewell after it is written, turns without a closure and marked first stops are never refused.

**Contour:** KUMM working tree on this machine, Node v24.15.0; the hook run as a child process on cut transcripts in `.work/farewell/` and in the OS temp (test-guards); the real transcript of chat a80b4904 (4 415 lines); the old hook taken from `HEAD` into `.work/farewell/old-farewell-capture.mjs`.

**Runs:**
- 2026-12-19 22:53 +03:00 (output file time 22:53:35) `node tools/test-guards.mjs`
- ≈ 2026-12-19 22:54 +03:00 `node tools/farewell-replay.mjs F:/Claude/.claude/projects/d--work-ai-sandbox-KUMM/a80b4904-dc27-444a-83e8-d1cec8ec7340.jsonl --hook .work/farewell/old-farewell-capture.mjs`
- ≈ 2026-12-19 22:54 +03:00 `node tools/farewell-replay.mjs F:/Claude/.claude/projects/d--work-ai-sandbox-KUMM/a80b4904-dc27-444a-83e8-d1cec8ec7340.jsonl`

**Checks:**
- Hygiene: test-guards 329 of 329 after judge round 1; on the old hook (`FAREWELL_HOOK=.work/farewell/old-farewell-capture.mjs`) 14 FAIL, every one a refusal case.
- Functional run: the real closing transcript a80b4904 replayed stop by stop through both hooks, the file read after every stop.
  - old hook, stop @4288 (22:43:53): file WRITTEN with the waiting line «Отработанные копии сохранений удалены…» — pass as the red control (the defect reproduced).
  - new hook (after judge round 1), stop @4288: file WRITTEN with the waiting line, as before, and the stop refused — the refusal is not printed by the replay; it is proven by the test-guards cases (the a80b4904 shape) — pass.
  - corpus, ≈ 23:05–23:10: `bash corpus200.sh 40` — the newest 34 real KUMM transcripts replayed stop by stop through both hooks; FINAL equal in 34 of 34, differences 0 — pass.
  - new hook, stop @4414 (22:50:13, the marked farewell «Чат закрыт, работа сохранена и отправлена…»): file WRITTEN with the farewell — pass.
  - both hooks, FINAL: the same farewell — pass (the change does not alter what a finished closure leaves).

**Found:** none in the change. Known gap: the KAIF hook `.kaif/hooks/stop-farewell-capture.mjs` writes every stop of a closing turn (bug 200, GAP).

**Traces:** `.work/tmp/tg200.txt` (test-guards output); replay output in this chat; transcript a80b4904 lines 4165–4415.

**Verdict:** partial — the change is verified on the real transcript; the live refusal in a real closing turn is NOT YET observed (the next closure).
