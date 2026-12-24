# Bug 302 — The guard of the Russian replies finds the same places again after every letter of a neighbour chat

**Status:** ✅ DONE, 2026-12-24 22:35 +03:00 · **Severity:** S2, one more turn for each letter, in every seat of a team
**When/context:** 24 December 2026, 22:29 to 22:31, four times in a row in the chat of main045l, transcript 1e179739, reported by main045l
**Fixing:** the same session, seat care047

## Symptom

`tools/hooks/ru-reply-check.mjs` stops the chat with places that were corrected turns ago. And «0.4.6 с водой» is taken for a fraction of seconds, rule G27.

## Cause

- The turn begins for the guard at the last prompt of the owner. A letter of a neighbour comes as `type: user` with `isMeta: true` and `origin.kind: "peer"`, and the guard passed over every record with `isMeta`. A notice of a background task has `origin.kind: "task-notification"` and no `isMeta`, it began a turn already. Counted over the newest 14 transcripts: 250 and 115.
- G27 looks for a number, a point, a number and a unit, and found «4.6 с» inside of 0.4.6.

## Fix

- A record with `origin.kind` peer or task-notification begins a turn. Nothing goes past the guard by that: such a record is written only when the chat was idle, so the text before it has been through a Stop. A letter in the middle of a turn is an attachment and begins nothing. The feedback of the hook itself begins none either.
- G27 leaves a number alone that has «digit, point» in front of it, in `krinik-stylometry/AUTHOR_STYLOMETRY.md` §8 and its twin in `russian_norms/GOST_TECHNICAL_RUSSIAN.md`. A version of two parts, «0.5 с водой», is still taken for a fraction.

**Hygiene:** `node tools/hooks/ru-reply-check.mjs --selftest`: the old code fails the two new cases, the new one passes 10 of 10. `voice-check.mjs --selftest` 18 of 18. **Functional run:** NONE yet, the next letter to any seat is the first one.

TWINS: searched `isMeta` in the hooks, three other files ask for it: `farewell-capture.mjs`, `owner-presence.mjs` and `.kaif/hooks/stop-farewell-capture.mjs`. They were not read, whether a letter of a neighbour matters to them is open.

## Decisions made without the owner

The place of the repair, asked for by main045l.
