# KAIF improvement request: use the local plan, checklist and approved examples at every work stage

kaif-fp: AGENT_GUIDE + plan-task + release :: local-stage-checklists-skipped :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/244
**Autocapture:** KAIF 2.11 · KUMM · programming · Russian · English skills and Russian contour · origin · Codex on Windows · Node 24.15.0 · 21 December 2026
**Dedup attestation:** Local `rg -ni 'kaif-fp:.*(checklist|plan-task|release|standards|example)' bugs/KAIF` found 13 (map maintenance) and 44 (mechanism coverage). Open `gh issue list --repo MikalaiKryvusha/KAIF --state open --search '"checklist" "release"'` returned installation reports 215, 230 and 203. Searches for '"чек-лист" "план"' and '"project-specific" "checklists"' found no match.

## Gap

The task ladder requires “ONE operational plan — goal, done-criteria, steps with checkboxes”. The release skill says “notes take their shape from THIS project's PREVIOUS release notes”. A previous artifact can itself omit a current requirement. An agent can complete a generic checklist without applying the local standard for a particular phase. This is a guidance proposal. The existing instruction to leave neighboring repositories untouched is already clear.

## Field evidence

On 21 December 2026 the project published a launcher with Russian and English sections. The launcher example was missing the language buttons used in the pack releases. I verified the cover and both download buttons but missed the language buttons. The owner had to repeat the request. The public correction is [the launcher release](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.0). Both buttons now lead to separate localized pages. Owner preference in the same conversation: «мне не нравятся блокировки процесса» and «и всегда нужно работать по лпну и чек-листам». This applies to planning, development, documentation and release work.

## Proposed change (smallest that closes the gap)

In the task entry checklist, ask the agent to open the existing plan, the applicable project standard or method, and an accepted example before each stage. Carry the applicable steps into a short working checklist. For small changes reuse the existing working note. A current owner decision takes priority over an outdated example. Record the observed result beside each completed item. When the scope changes, revise the checklist and continue independent work. Prefer checklists and worked examples over automatic blocks, extra confirmations or repeated owner reminders. Keep project-specific requirements in the project.

## Expected effect and its check

Give the agent an old release with download links but missing language navigation and an updated local style guide. It should include both language buttons, verify both destinations in the rendered release and record the result. Repeat with a single-language project to check that no irrelevant controls are added. During planning check scope and measurable acceptance, during development a boundary and retry, and during documentation compare the actual controls and links with the example. There should be no extra workflow stop. The same task should use the existing plan across these stages.

## Local remediation

KUMM AGENT_GUIDE.md, Before every task, now names all four stages. HOUSE_RULES.md and researches/oblivion/KOMP_RELEASE_NOTES.md specify both release types and the accepted examples. The correction keeps the original executable and Git tag. No changes were retained in any neighboring KAIF checkout. Reconcile this guidance at the next framework update.
