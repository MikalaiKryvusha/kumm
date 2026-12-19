# Bug 200 — a closing turn stopped on a waiting line, and the next chat read that line as the farewell

**Status:** 🔧 fix pending verification on the next real closure
**Severity:** S1 (the owner's trust: «опять»)
**Version/build:** `tools/hooks/farewell-capture.mjs` before commit of 2026-12-19 · **When/context:** 2026-12-19 22:46 +03:00, found by Nikolai at the first `/resume` of chat 5cbe55ff
**Fixing:** this session

## Goal vector and acceptance

Avoid: a closing chat leaves a turn that ends without the farewell, so the next chat starts on a progress line.
Accepted when the next real closure of a KUMM Claude chat ends its closing turn with the marked farewell, and `FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md` holds that farewell at the moment the turn stops.

## Symptom

Nikolai, 2026-12-19 22:46 +03:00 (chat 5cbe55ff): «прощальное письмо написано было неправильно, ты, клод, опять сломался в этом месте».
At 22:44 the file held one line from the closing chat a80b4904: «Отработанные копии сохранений удалены, рабочая папка стала примерно 36 МБ… Жду отчёта проверяющего, отправка коммитов будет после него.»

## Forensics (transcript a80b4904, timestamps local +03:00)

- 22:41:07 Nikolai: «закрывай чатъ»; 22:41:15 `/end-chat-soft` accepted (with the owner's words, past the 85 % gate).
- 22:42:23 closing commit `c775d280` made locally; 22:42:31 the closure's judge launched as a background `Agent`.
- 22:42:59–22:43:25 folder measuring and cleanup; 22:43:53 the turn stopped on the waiting line. Stop hooks ran: both farewell writers (`tools/hooks/farewell-capture.mjs` and `.kaif/hooks/stop-farewell-capture.mjs`) wrote the waiting line — no mark, closure in the turn.
- 22:44 Nikolai opened this chat with `resume`; Step 0 read the waiting line. `c775d280` was still unpushed (this chat pushed it at 22:45).
- 22:48:21 the judge's notification woke the old chat; it fixed standing statements, committed and pushed `3be1dff5` and `a4967a5`, and wrote the real farewell at 22:50:13 (Write tool plus the marked message).

## Root cause

I ended a closing turn before the farewell existed. A background helper in Claude Code ends the turn while it runs; the owner takes a stopped turn for the end of the chat. The mark of bug 103 protects a farewell only once it is written, so nothing stopped the turn from ending on a progress line. The skill already says the farewell comes after every judge and push; the rule was prose, and I broke it.

## Fix

`tools/hooks/farewell-capture.mjs` (Stop): the first stop of a closing turn whose last message does not end with `<!-- farewell -->` still writes the file as before and records the closure, then is refused once (`{"decision":"block"}`), with the instruction: finish the closure in this turn, wait in the foreground for what it needs, run its judge inline, then send the farewell with the mark; anything left unfinished is one debt line inside it; send nothing after the farewell. The next unmarked stop of that closure (an answer to another Stop hook) neither overwrites the file nor is refused; the marked farewell overwrites it. Refusals are kept per transcript (a map of eight), so two chats closing at once each get one. The skip for an already marked farewell holds only for the same closure, so a second closure in a chat is written and refused like the first. Guard declaration: `@guard closing-turn-ends-on-farewell` in the hook.

Policy: a closure never waits on background work at the end of a turn. For a soft closure ordered in advance, the work before the closure runs in ordinary turns; the turn that accepted the skill finishes in the foreground.

Judge, round 1 (fresh helper, the diff and the files only): 9 findings — confirmed and fixed 1 (the refusal threw the farewell away and the next unmarked answer overwrote the file, also the KAIF hook's correct write), 2 (tests replayed an identical second stop), 3 (two bug-103 tests passed only because the hook refused: fresh transcript names per stop), 4 (a second closure in one chat was silenced), 5 (one refusal slot for all chats; two chats were live at once on 19 December); 7 accepted as a policy line above; 6 no defect; 8 covered by the new cases; 9 cosmetic, removed with the rewrite.

## Verification

- Hygiene: `node tools/test-guards.mjs` — 329 of 329. Part J: the a80b4904 shape (closure → background Agent → cleanup → waiting line) writes the line and is refused; an unmarked answer after the refusal keeps the file; the marked farewell after it is written and not refused; a second closure in one chat is refused; two chats closing at once are refused once each; no refusal without a closure or for a marked first stop. The legacy unmarked cases walk two stops (the second with the feedback record and a new line, as Claude Code writes it). Red proof: `FAREWELL_HOOK=.work/farewell/old-farewell-capture.mjs node tools/test-guards.mjs` — 14 FAIL on the old hook, every one a refusal case; all file cases equal.
- Functional run: `node tools/farewell-replay.mjs <a80b4904.jsonl>` with both hooks, the file read after every stop; the corpus of the newest real transcripts through both hooks, FINAL compared. Report: `testcases/reports/2026-12-19_farewell-closing-block.md`.
- On the real path: NOT YET — the next real closure.

TWINS: searched the closure skills and hooks for an end of the closing turn without the farewell — `/end-chat-force` goes through the same hook (covered); `.kaif/hooks/stop-farewell-capture.mjs` still writes every stop of a closing turn (GAP below); Codex closures use their own Stop path (bug KAIF/40), not this hook.

## GAP

The KAIF hook still writes the last message of every stop of a closing turn. If a helper's notification arrives AFTER the farewell and the agent answers it, that answer can overwrite the file through the KAIF hook. The refusal text closes the usual way in (judge inline, nothing after the farewell); the hook pair itself is reported to KAIF.

## Decisions made without the owner

- [AI] The refusal fires once per closure and then fails open: a stuck loop of refusals would cost the owner more than one unmarked farewell.
- [AI] No PreToolUse refusal of helpers during a closure: one Stop guard covers every way a closing turn ends early; the refusal text carries the "judge inline" instruction.

## Links

- Bug 103 (the mark), EXP-0543, EXP-0657, EXP-0383; `.claude/skills/end-chat-soft/SKILL.md` Step 4 and the farewell section.
