# Test run report — the line of a coordinator's handover, the page of a document on the phone

**Created:** 2026-12-27 20:30 +03:00 · **Run by:** coordinator 27, Claude Opus 5.6 · **Version/build:** the commit that brings this file

## 1. Work

`tools/open_chat.mjs shift` and its refusal of a letter, [the guide](../../AGENT_GUIDE.md#the-coordinators-shift). `tools/phone_doc.py`, [rule 57](../../HOUSE_RULES_REFERENCE.md#rule-57).

## 2. Contour

The opener: the copy of the project the end-to-end test makes, against a stand-in of the RemoteLLM server, and once against the real server with `--look`, which opens nothing. The page: the real private server on port 50991 over HTTPS, Chrome at the width of a phone.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-27 20:28 +03:00 | `node tools/open_chat.mjs shift 28 "Координатор 28 · проверка" same --look` | 0 · the line printed, the chat to copy named |
| 2 | 2026-12-27 20:28 +03:00 | `node tools/open_chat.mjs .work/coord26/prompt27.txt "x" coordinator same --look` | 2 · refused, the right command named |
| 3 | 2026-12-27 20:29 +03:00 | `node .claude/auto-relay/e2e-remote.mjs` | 0 · 15/15 |
| 4 | 2026-12-27 20:29 +03:00 | `node tools/test-guards.mjs` | 0 · 346 of 346 |
| 5 | 2026-12-27 20:29 +03:00 | `python -B -X utf8 tools/phone_doc.py .work/film4/concept.md concept "Раскадровка ролика" "Решение режиссёра 20:09"` | 0 · the same bytes over HTTPS |

## 4. Checks

Hygiene: test-guards 346/346 · e2e-remote 15/15
Functional run: the page of the storyboard opened over HTTPS at 390 px, its text read, folded and open nothing leaves the screen. The opener ran to its end on the real server at 21:31, the change of the shift itself.

| Case | Status | Observation |
|---|---|---|
| The line names the new number, the old number and the chat that gives the shift away | pass | run 3, «Lead», under 500 letters, no bracket left |
| A letter for a coordinator | pass | run 2 and run 3, exit 2, no request reached the server |
| A helper keeps its own assignment | pass | run 3, «Travel» |
| A heading that is not in the document | pass | refused, no page written |
| The page at 390 px | pass | 390 of 390 folded and open, before the repair 417 when open |
| A real successor | pass | 21:31, chat «Координатор 28», a Codex, took the shift by the one line and answered at 21:33 |

## 5. Found

- A long word made the open archive 27 px wider than the phone, repaired in the same step.

## 6. Traces

`.work/tmp/concept390.png`, `.work/tmp/phone_look.cjs`

## 7. Verdict

pass: the page and the line, the first real successor took the shift by it at 21:33. What no line can give: a Codex in Full Auto may not write the lock of the machine, STATUS.md says it.
