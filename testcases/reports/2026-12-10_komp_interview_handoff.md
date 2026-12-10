# Test run report — KOMP interview handoff

## Work

Verify the [separate decision interviews](../../plans/66_epic65_phase1_baseline_and_catalog.md#komp-interviews) display their choices, reasons and player outcomes in the owner contour.

## Contour

REAL WORLD: accumulated — existing project contour, prior review receipt and ten stale Svarog documents. Data and machine — local KUMM, existing Edge app profile, live queue after opening. Path — the queue index and the linked document pages.

## Runs

| # | Moment | Command | Result |
|---|---|---|---|
| 1 | 2026-12-10 16:58 +03:00 | `node .kaif/tools/contour/review.mjs <each KOMP interview> --check` | Ten valid documents, fourteen questions attested. Advisory length warnings recorded. |
| 2 | 2026-12-10 16:58 +03:00 | `node .kaif/tools/contour/review.mjs interviews/interview_046_komp_loot_and_rewards.md --no-serve` | The Chromium render showed two independent groups with eight radio choices. Selected A for the loot question and B for the reward question. |
| 3 | 2026-12-10 16:59 +03:00 | `node .kaif/tools/contour/review.mjs --queue --silent` | Read the live Edge window title and fetched the queue index and each linked document. The contour recorded receipt for all ten documents. |

## Checks

Hygiene: voice lint and stylometry core passed. Independent review caught overlapping options, an ambiguous record count, and a missing Arena load-order constraint. Corrections were applied and the ten documents passed contour pre-flight again.

Functional run: the live queue responded with ten cards and fourteen questions. All ten linked pages returned HTTP 200 and contained fifty radio options total. Read a rendered pair of choices in the browser and observed two independent selections on the offline render. The owner's answers are pending.

## Found

- The index uses document links. Option counts belong to the linked question pages. The first HTML count queried the index, then the live run followed all ten links.
- Question lengths after shortening range from about 1,000 to 1,500 characters. Each carries a player scenario, the trade-off, the recommendation and the expected check.

## Traces

- [Interview index in phase 1](../../plans/66_epic65_phase1_baseline_and_catalog.md#komp-interviews) and `interviews/decisions/shown.json`.
- The local evidence includes `.work/komp_catalog/interview_preview.jpg` and [the spoken phrase](../../voice/2026-12-10_17-00-18_komp_interview_batch.txt).

## Verdict

Pass for the decision handoff. The choices have game scenarios to run after the owner responses.
