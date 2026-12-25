# Test run report · the page where the owner chooses mods

**Created:** 2026-12-25 13:22 +03:00 +03:00 · **Run by:** the coordinator of 25 December 2026 · **Version/build:** `tools/mod_choice.mjs`, first version

## 1. Work

The page of [interview 063](../../interviews/interview_063_komp_mods42.md): 42 cards, «Хочу», «Не хочу» and a comment. Basis: his word of 25 December 2026 13:14, that stands in the interview. Cases C1 to C7 stand in the head of `testcases/tools/test_mod_choice.cjs`.

## 2. Contour

Windows 11, Node, Chrome headless 1920 x 1080 and 3840 x 2160, the real texts and the real pictures of Nexus. The answers of the test went into `.work/mods42/test/decision.json`, never into the decision of the owner.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-25 13:20 +03:00 | `node testcases/tools/test_mod_choice.cjs .work/mods42/test` | 0, eight lines PASS |
| 2 | 2026-12-25 13:21 +03:00 | `node tools/mod_choice.mjs interviews/assets/063/texts.json interviews/assets/063/mods.json --out interviews/decisions/interview_063_komp_mods42.decision.json --port 50963` | the page of the owner, answers 200, 58 592 bytes |

## 4. Checks

Hygiene: none beside the runs.
Functional run: the page was walked in a browser as he walks it, the file of the answers was read after every step, both stills were looked at.

| Case | Status | Seen |
|---|---|---|
| C1 | pass | 42 cards, no picture missing |
| C2 | pass | both clicks in the file at once |
| C3 | pass | a comment with quotation marks and `<b>` stands in the file as typed |
| C4 | pass | after a reload the line says 1 wanted, 1 not wanted, 40 open |
| C5 | pass | a write from another origin gets 404, the answers stay |
| C6 | pass | with the program stopped the page says so and keeps the click |
| C7 | pass | «Готово» ends the program with 0, the click made without it is saved too |

Not checked: a phone, and that the window of the owner stood in front.

## 5. Found

None in the page. After run 1 three phrases of the texts were corrected, no code. On the way into the repository the guard of identities stopped `mods.json`: the summaries of Nexus are not shown on the page and were taken out of the file.

## 6. Traces

`.work/mods42/test/top_1080.jpg`, `.work/mods42/test/top_4k.jpg`, kept until the interview is closed.

## 7. Verdict

pass: every case holds on the real data.
