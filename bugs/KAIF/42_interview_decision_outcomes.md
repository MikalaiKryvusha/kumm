# KAIF improvement request: explain what the owner decides, how it works now and what each answer changes

kaif-fp: skills/interview step 3a :: missing-decision-outcomes :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/237
**Autocapture:** KAIF 2.11 · KUMM · programming · Russian · English skills with Russian contour · origin · Codex · Windows · Node v24.15.0
**Dedup attestation:** Local `rg -i 'decision-outcomes|baseline.*outcome' bugs/KAIF` found no match. GitHub searches in MikalaiKryvusha/KAIF for `is:open interview "situation"`, `is:open "decision" "options"` and `is:open "как сейчас"` found no equivalent request. #142 covers length and #187 covers images.

## Gap

The interactive contour specification says “Every question and every option is a four-line scenario (Situation · Action · Result · Check) in the owner's language”. An author can fill all four labels while leaving the owner unable to predict what an answer will change.

## Field evidence

KUMM, 14 December 2026. The first version of interview 054 asked which eight changes belonged in the next release. Its opening lines were “Ситуация. В пробной Full есть «Облики».” and “Действие. Выбираем состав.” The result listed pending work. The check promised to test both editions. The unrelated feature said nothing about the choice. A second card described a proposed capacity as though the player already had it. All seven cards passed `review.mjs <interview> --check`.

The owner asked for the question in ordinary language. A standalone card should answer three things. What am I deciding? How does this work today? What will happen if I pick each option?

## Proposed change

Update the interview template, step 3a, owner-reviews and the contour specification. Write the decision in the heading. Describe the relevant current experience once, including limits or uncertainty. Give each option a concrete outcome for the same action, including what happens if the change is deferred. For a bundle, pair each item with its effect. Keep technical checks in the work plan unless they affect the choice.

Example in the owner's language

> **Сколько колец герой сможет носить в следующей версии?**
>
> Сейчас герой может носить два кольца одновременно.
>
> A. Добавить ещё два места. Герой сможет носить все четыре кольца сразу.
>
> B. Отложить изменение. Чтобы надеть третье кольцо, придётся снять одно из двух.

## Expected effect and its check

Read a single rendered card with the recommendation, option letters and links hidden. The reader should be able to describe the decision, today's behaviour and each distinct consequence. The original card fails. The ring example passes. Include both as authoring examples. Keep the existing form and length checks. A label counter cannot verify meaning. This supports owner decisions and self-sufficiency.

## Local remediation

KUMM updated the contour specification, interview and owner-reviews instructions, authoring template and guide. The local change concerns wording and human review. The renderer and stored answers are unchanged. Reconcile the guidance on the next KAIF update.
