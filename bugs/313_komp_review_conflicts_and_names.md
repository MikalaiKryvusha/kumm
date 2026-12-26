# 313 · KOMP icon review conflicts and misleading names

**Status** Partial. The updated phone gallery is live. Shared in-game paths still need separate artwork. **Severity** S2. [Owner report](../PROJECT_HISTORY.md#26-december-2026--player-facing-updates-and-icon-feedback).

## Symptom

Repeated conflicts on the phone and pictures that look unlike their labels. The phone cannot preview local HTML attachments. Use WebP comparisons in chat.

## Reproduction and evidence

On page 5 in a disposable browser profile, choose the first view on 522. Hold its acknowledgement after the server commits. Choose another view and discard that acknowledgement. The original client reported a conflict in this single tab. The same situation can cross a reload. This proves one source of conflicts. The owner's network trace is unavailable.

The title selector in tools/icon_review.py ranks familiar records independently of the object in the shot. One shared slot can name ceramic, pewter and silver items. Compare 522, 590, 766 and the [owner decision](../interviews/interview_070_komp_shared_icons.md). Plates 537 and 538 need a separate material check.

## Change and checks

Keep the outstanding choice with subsequent edits until the server confirms the revision. Replaying a committed choice is idempotent. Debounce rapid letter changes, show both competing letters and preserve the original letter on undo. Keep conflict protection for independent updates. Generate page 5 captions from the intersection of models across the offered shots. If ambiguous, show a common caption and the alternative names. Never rename an existing vote to force it to match.

[Run evidence](../testcases/reports/2026-12-26_komp050_inventory.md). Repeat the browser checks and actual HTTPS device test on deployment. Keep both active pages accessible. Preserve the live JSON and browser drafts, wait for pending writes before any service change. Do not start another writer on the same JSON.

## Remaining

On 26 December at 17:04 Minsk the combined gallery replaced the old template on the same HTTPS origin. The 17:15:19 update to 522 retained both questions and the refusal at revision 15. [Deployment and evidence](../testcases/reports/2026-12-26_komp050_gallery.md). This does not establish that all pending phone drafts reached the server. At 17:34 the installed inventory still showed the same picture for pewter, ceramic and silver. Verify all corresponding world models, separate their paths and repeat in the game after the new choices.
