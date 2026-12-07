# KUMM field update to KAIF 2.10 stable
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/217

## 1. Chronology

- GitHub identified `v2.10` as the latest stable release. Tag commit `3dd89f5134f55f7f6ae00054d2efb0e7919397c2`. The core and bundle matched the published SHA-256 pins. Bundle `ae7aff4dae0a91cf4bee80af0d3db548ec7a4a503122580a14ef3b791e4d0316`.
- The bundled loader ran on Windows with Node `v24.15.0`, language `ru`, the stable release assets and the pinned `v2.10-rc1` baseline. The live bootstrap at 23:48:40 +03:00 on 2026-12-05 used the isolated rehearsal's receipt. Both exited 0. Ten receipt fields matched, excluding the pass timestamps. The receipts recorded 15 replacements, 18 in-place module merges, two additions, 98 kept files and ten adoptions.
- The hand merges added the full worktree status check and the Claude handoff step for outstanding work-area checks. The local Git staging rules were retained. `/resume` now has one handover section and uses the installed owner-queue command. The project maps link scoping and entry points to their notes. `sync` wrote 226 copies with zero failures.

## 2. Findings

- **S2 · Competing Claude Code closure hooks.** The RC1 wiring carried both handlers into the stable update. A 900,000/1,000,000-token Claude transcript passed to both registered prompt handlers returned `start /end-chat-force now` from the generic hook and `ПОРА ЗАКРЫВАТЬ МЯГКО` from KUMM's hook. `PreToolUse` for `end-chat-force` returned `permissionDecision: deny` from KUMM. The first independent review caught this before commit. The owner accepted the release thresholds. The generic Claude registrations now use `--observe-only` for liveness. KUMM's budget hook applies 75% warning, 80% cut, 85% soft closure and 92% urgent closure, with the autonomy guard using the same thresholds. Controlled fixtures observed both sides of the boundaries and the closing gate. The budget self-check passed 43/43 and `node tools/test-guards.mjs` passed 312/312. <!-- attribution-ok: the agent's own finding of the 2.10 update; no owner claim -->
- **Codex trust.** `wire-hooks --codex` added `PreToolUse` and `PreCompact` with matcher `auto` for the context monitor. A `hooks/list` request against the project path with its trusted drive-letter spelling returned 18 project entries, zero errors, 16 trusted and two untrusted. `--alive` returned 0 in the main thread. The two new registrations still need review in Codex Settings → Hooks.

## 3. Exercised

- REAL WORLD — Reproduced the stable core pin `9a69aed38aeea67bef87b74b5400ad502481ec2d39f0fd8416f9b229e709ae9e` on the working KUMM tree. The marker kept the prior settings except the context override. Its four previous history entries, both owner anchors, the game-hunt skill, six external skill links and the owner stash matched. The engine, deploy script, game files and product tests had no diff. `node .kaif/kaif-core.mjs check` reported 118 files plus 194 agent artifacts. The entry estimator warned that `AGENT_GUIDE.md` needs a split read.
- The real Codex workspace returned `resume`, `kaif-update` and `strict-code-review` as enabled project skills. An isolated Codex transcript passed the 74/75/80/85/90/95 boundaries, handover command filtering, automatic compaction refusal with incident record, and the saved-handover branch. A registered test work area refused its operation before reading notes, allowed it after the read and cleared its pending check after a reasoned repeat. In KUMM the existing mod notes gate stays in place. The new registry was exercised in the fixture.
- The clock and generic context hook self-tests passed. The KUMM CLI syntax check and the archive parsing (17/17), archive round-trip (8/8), variant selection (19/19) and command parity suites passed. Native delivery of the two new Codex events and live sessions in the other agent clients remain outside the observed results.

## 4. Wish for a later version

- Let a deployment declare that a project hook owns the Claude Code closure thresholds while the framework records liveness. That would make the release's single-monitor migration declarative.

## 5. Final state

- Policy change applied. Compatible release changes are merged. A real clash with recorded local behavior goes into one owner review containing the local rule, incoming rule and effects of each choice. Final verification waits for the owner's decision on any open conflict. The owner accepted the 2.10 thresholds on 2026-12-05 at 23:58 +03:00. The deployment now uses per-client defaults. Kimi's previous threshold values match its defaults.

> VERIFIED WITH CAVEATS on final code behavior.

The independent boundary run reproduced one Claude notice producer, the 85% and 92% gates at both sides of each boundary, the owner override, liveness and autonomy Stop decisions. Live boundary delivery in Claude Code remains unobserved. The two new Codex registrations still await trust.

## Follow-up verification on 2026-12-06

The final review found two interactions in the local Claude integration. An accepted `/end-chat-soft` call could leave the autonomy Stop guard armed because the farewell recognizer missed the slash. A zero-use `<synthetic>` transcript row could mask the preceding real usage. The final tree recognizes accepted slash-prefixed calls in both farewell paths and skips synthetic and zero-usage rows in the local budget reader. A fixture with 920,000 real input tokens followed by the synthetic row still produced the 92% urgent notice, required urgent closure at Stop and allowed its skill gate. The budget self-check passed 45/45, the full guard suite passed 314/314, and the independent review reproduced the corrected paths. These observations used isolated CLI fixtures.
