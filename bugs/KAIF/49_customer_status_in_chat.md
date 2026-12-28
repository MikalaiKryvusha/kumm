# KAIF improvement request: give customers an at-a-glance status table in chat

kaif-fp: fable-method Step 6 + AGENT_GUIDE :: customer-status-in-chat :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/248
**Autocapture:** KAIF 2.11 · KUMM · programming · Russian · English skills and Russian contour · origin · Codex on Windows · Node 24.15.0 · 28 December 2026
**Dedup attestation:** Local `rg -ni 'kaif-fp:.*(status|report|customer|owner-facing|fable-method|emoji)' bugs/KAIF` found unrelated tickets about delivery, maps and worktrees. Open `gh issue list --repo MikalaiKryvusha/KAIF --state open --search '"customer" "status report"'`, '"отчёт" "заказчику"' and '"отчет" "эмодзи"' had no matches. '"status" "emoji"' found 109 about parsing closed decisions.

## Gap

Step 6 says “The first sentence answers "what happened" or "what did you find". Detail comes after.” A general engineering report can meet that rule and still leave a customer searching for the state of their order. A link to a long page adds another step.

## Field evidence

On 28 December the customer rejected an engineering summary and a separate document. He requested “Отчет заказчику в чат, кратко, тезисно, с графической индикацией цветными эмоджи” and accepted the compact response with “Правильный формат отчета для заккзчика. Закрепи в KAIF”.

## Proposed change (smallest that closes the gap)

Add a customer status example to the reporting guidance and the report mode of the work skill. Use the customer's language. Answer directly in chat. Start with two short lines on what the customer has now and how far the order is from completion. Group the work by requested outcome in a two-column table. Pair color with a word so that the meaning survives a monochrome display. Close with the next priority and whether the customer needs to act. Keep technical evidence in the work record and honor an explicitly requested format.

### Example

🟢 **You can use the installed build today.**

🟡 **The order is partly complete. Public release is pending.**

| Status | Outcome |
|---|---|
| 🟢 Ready | You can open and save a document. |
| 🟡 Checking | Search is installed. Verification with long documents remains. |
| 🔴 Missing | PDF export is unavailable. |

Next I will check search with the longest supported document. No decision is needed from you.

## Expected effect and its check

Ask for customer status with one verified result, one installed but untested change and one unavailable function. Expect both summary lines, distinct labeled rows, an explicit next action and decision status in the message. An unsafe function gets an actionable warning. A working private build and pending public release must remain distinguishable. Repeat with no missing work, a real decision and an explicit request for technical details. Omit empty categories and never invent a percentage.

## Local remediation

KUMM adopted this format in house rule 14 and the coordinator procedure. Its KAIF guide carries the example for the local reporting workflow. The origin checkout is untouched.
