# KUMM field update to KAIF 2.11 stable
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/232

## 1. Chronology

- The GitHub stable release was `v2.11`, tag commit `2c09b7c94997e20bbc51cec70bc43265a80130ec`. The six downloaded assets matched the published SHA-256 digests. The bundle hash was `e2488821f0caafd32d09c390697c917d9b977f257e9f5b8c9aba7f1f970950d7` and the installed core hash was `8f2dab6d15591f72e23faf10b1f92526372558101649e11481971552d8754707`.
- The release loader ran first in a Git archive copy including the working KUMM marker, then on the live deployment at 18:19:55 +03:00. Both exited 0. Ten receipt fields matched, excluding the pass timestamps. The receipt recorded 13 replacements, six in-place module merges, five additions, 103 kept files and 12 adoptions. The live loader reported a 118-file pre-update backup.
- The rehearsal sweep identified 28 incoming lines for the hand merge of `context-window.mjs`. KUMM now uses `contextWindow.claudePolicy` with its existing closure hook. The live post-merge sweep checked 104 framework files and reported zero missing upstream additions. `sync` regenerated 248 skill mirrors with zero failures. `check` verified 123 framework files and 204 agent artifacts. The entry estimator still reports approximately 117k tokens.

## 2. Findings

- **S2 · Claimed source test from a stale installed copy.** The fixture ran `node --no-warnings sample.mjs` in the installed copy's directory. It printed `stale installed copy`, and v2.11 reported `KAIF testing: a run counted for framework/hooks/sample.mjs`. Dropping the flag preserved the debt with the same child output. Reported upstream with a control case in [KAIF #231](https://github.com/MikalaiKryvusha/KAIF/issues/231). This fixture leaves both KOMP face scripts in the live test ledger.
- **S2 · Premature Claude refresh cutoff in KUMM.** The KUMM hook was configured for 1,000,000 tokens. The KAIF observer interpreted a Sonnet 4.6 transcript at 150,000 tokens as the cutoff. The red fixture returned an empty refresh message and failed `AssertionError [ERR_ASSERTION]: 150000 tokens is 15% of the project window`. The observer now reads the registered project window only in the delegated Claude event path. The timer spoke at 150,000 and 749,999 and was silent at 750,000. The latch held after a lower sample, and a fresh session still refreshed.
- **KUMM integration.** Claude's local registration covers the two test hook events. The live installer kept it, while the scratch copy without local settings wired the standard fallback. KUMM's local test hook now uses its own ignored ledger. Its fallback reads the historical local test kinds and waivers from the prior file. A fixture ran the game-test accounting path and confirmed the Codex ledger bytes were untouched.

## 3. Exercised

- `hooks/list` returned 18 trusted project registrations with zero errors for the trusted drive-letter spelling. `skills/list` enabled `resume`, `russian-writing` and `sleep-project-consolidation`. `--alive` confirmed a live Codex hook event. The active Codex turn received the two carried KOMP testing reminders. The hook fixture verified one reminder per turn, silent Stop, the next-turn reminder and clearing after the matching run.
- KUMM archive parsing 17/17, archive round-trip 8/8, variant selection 19/19, CLI help parity, the 78 fixture-pack observations, guard suite 314/314, and local Claude budget 45/45 passed. The two test hook self-tests and generic context-window self-test passed. The KUMM engine, deployer and game content matched the pre-update tree.
- Claude boundary behavior was exercised through the installed hook commands and test transcripts. When the prompt timer fires before the observer has recorded the first qualifying sample, it can still emit once. The next prompt was silent. The resume hook accepted a bare command and a task below it. It suppressed the dash and next-line cancellation forms. Live Claude and Kimi sessions, games and overnight loops remain outside the observations. The open face comparison remains in the project handover.

## 4. Wish for a later version

- Let delegated Claude monitoring read a project-specific window size independently of the Kimi measurement setting.

## 5. Final state

- The active marker is 2.11 stable. The working copy retains its pre-existing context overrides and untracked Svarog screenshot. The Codex defaults introduced by 2.11 are recorded in `.codex/config.toml`.

> Final verdict: VERIFIED WITH CAVEATS for KAIF 2.11 on KUMM (existing upstream #231 false credit); VERIFIED for the specific Claude compatibility rework.

The second independent review reran both Claude paths against the registered 1,000,000-token window. The local gate allowed soft closure at 85% and urgent closure at 92%. KAIF remained silent at both boundaries. Receipt and live Codex checks are recorded above.
