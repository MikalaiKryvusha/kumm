# KUMM field report — KAIF 2.9 to 2.10-rc1

**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/210

## Release and chronology

- 2026-12-05, Windows, Node `v24.15.0`, Russian deployment, bootstrap. [Tagged source](https://raw.githubusercontent.com/MikalaiKryvusha/KAIF/v2.10-rc1/dist/kaif-manifest.json) declared `2.10-rc1` before the other files were fetched. `git ls-remote --tags` returned tag object `0d8baaf8781bdfc17b5262d46b8736e7aa36853d` and peeled commit `c61b6bde4b3f76dfcebb7dfe971ad301e20a5f2c`.

| File | Downloaded SHA-256 |
| --- | --- |
| `kaif-manifest.json` | `6b56d3d771597bc0888f77c96e032e5c5daecf610161aef4cf346c2ff4abe44f` |
| `KAIF-CORE.mjs` | `2246e7761827451989ed022cbe8ecf7a6286c66895106102953fcf6a9531be21` |
| `KAIF-CORE-BUNDLE.md` | `e9bef7167982d295826b42849e1555cb351f2c6662ead415cdb7f764d7d122ff` |
| `KAIF.md` | `36f2b492a414e43f5d06a8d2ad0fe9e04a51751457be34a9204f4ad79a06bf2a` |

The core and bundle matched the manifest pins. The other two sums identify the downloaded files. The manifest's source-tree hash was `796a65dc09732cea9b338fb8c85bc034246f133b2c2702193df764c6c49c9b57`.

- Preview used the incoming core with `diff --source <verified-tag-assets> --baseline <verified-2.9-assets>`. It found static module changes in seven files and recorded `AGENT_GUIDE.md: baseFound 31 of 31, ceiling 4 → merged`.
- The rehearsal started from a Git archive with a working-byte overlay, including `.kaif/kaif.json` with the owner's pre-existing context-window settings. Both passes ran the tagged loader with `--lang ru --source <same-verified-tag-assets> --baseline <same-2.9-assets>`. The live pass added `--rehearsal <copy>/.kaif/last-update.json`. The bootstraps took 10.522 s and 2.501 s respectively, measured on this machine. Both exited 0.
- Both receipts recorded 24 replacements, 12 additions, 78 kept files, 23 in-place module merges and 19 adoptions. All 11 compared receipt fields agreed. The core copied 48 legacy skill files to `.kaif/skills-canonical/`. The task had 14 checkpoints, including 12 modules in four files and eight non-Markdown files for review. The hand merge addressed the local agent and contour rules, the clock and refresh hooks, the close and release rituals, and the three owner-document conventions.
- Before `update-verify`, the machine recheck passed for 116 framework files and 194 agent artifacts. Wiring added eight Claude registrations and reported 18 Codex registration changes. The five deployed systems were Claude Code, Codex, Grok Build, Cline and Zoo Code.

## Reproducible friction

1. **S2, Windows directory links in `.claude/skills/`.** Create a junction in that directory in a 2.9 rehearsal copy and run the RC bootstrap. The process exits 1 with `EISDIR: illegal operation on a directory, read` at `migrateLegacyCanonical` after the update journal is written. One junction suffices. KUMM had six directory symlinks. The working bootstrap temporarily relocated those six entries and restored them with the same targets after the process. `node tools/skill-packs.mjs check` passed. [KAIF issue #209](https://github.com/MikalaiKryvusha/KAIF/issues/209)
2. **Local sweep and the canonical move.** Compare the old bundle's `.claude/skills/` blocks against the incoming `.kaif/skills-canonical/` blocks under their shared identity. With that path alignment, the existing sweep checked 97 files, found zero absent files and reported 23 line differences. The differences are wrapped or locally worded instructions, filled KUMM build or release slots, and retained owner choices. The raw sweep uses exact path and line matching. The update verifier similarly reports 16 absent upstream lines and five local edits within the task's module diffs. The merge retains the KUMM prayer cadence, dayloop and decision-attribution rules, owner-only quotation rule, Claude-only relay, explicit staging and local build commands. The new farewell, background-wait, contour-call and Markdown clock instructions are present in local wording.
3. **Claude-local skills were copied into other systems.** Both passes migrated the local `auto-relay` and `game-hunt` skill files into the neutral canon. The first Codex `skills/list` exposed both. Each existed exclusively under `.claude/skills/` before the update and neither was in the KAIF manifest. I removed ten newly generated paths for those two skills and preserved their original files. `sync` regenerated 226 copies and a fresh Codex discovery showed 38 project skills, with neither Claude-local skill registered.
4. **Stale version wording missed by the scanner.** In the rehearsal, `stale-claims --from 2.9 --to 2.10-rc1` printed `0 line(s) assert an older version` while `STATUS.md` still said `KAIF 2.9 since 2026-10-16`. The live status line now names the RC and links the report.

For the next release, a fixture that places both a directory link and a host-local custom skill under `.claude/skills/` would cover the highest-cost part of this migration. The old-status sentence above is a small fixture for the version scanner.

## Preservation and verification

The before/after inventory found zero changes to all 52 pre-existing untracked files and zero changes to the three recorded local files at the pre-verify checkpoint, including `.claude/settings.local.json`. All 141 changed tracked files fell within the framework or the explicit migration list. Eleven owner marker keys and all old history entries matched. The creed and prayer blocks matched after line-ending normalization. The original Claude `game-hunt` skill hash and six external links matched. The rehearsal contour self-test passed all 193 checks. The clock self-test passed in both trees.

> VERIFIED WITH CAVEATS - The tagged payload and live receipt agree with the rehearsal, the owner fields and anchors are preserved, and all listed agent artifacts pass the manifest gate. The audit was self-run. The exact-line diagnostics require semantic review of the local adaptations. Runtime coverage is recorded separately in the field report.

## Post-verify and Codex entry

`update-verify` passed and removed the task, thin entry, loader and install cache. The live receipt recorded `verifiedAt: 2026-12-05T18:58:10+03:00`. The marker read `version: 2.10-rc1`, `prerelease: 2.10`, `build: 796a65dc0973`. The installed core matched the published SHA-256. `check --gate-budgets` exited 0 with 116 framework files and 194 agent artifacts. The entry estimator gave about 129k tokens for `/resume`; it is a separate document-size estimate.

Codex CLI `0.174.0-alpha.17` opened a fresh read-only session on the live tree. `codex exec --ephemeral --json --sandbox read-only` exited 0 in 16.058 s and returned `AGENTS.md 2.10-rc1`. The app server's `skills/list` with `forceReload: true` returned `resume`, `kaif-update` and `strict-code-review` as enabled from `.agents/skills/`. `hooks/list` found 16 entries from `.codex/hooks.json`, all `untrusted`, with no registration errors. The installed `/resume` command was exercised directly from a nested working directory using a `UserPromptSubmit` payload. It returned the resume order for `/resume` and no context for an ordinary prompt. At this first smoke, the project hooks were awaiting review in Codex Settings → Hooks. The other four agent systems were checked for files and mirrors. Their live clients were outside this run.

### Follow-up verification in a trusted Codex thread

At 19:08 +03:00 a fresh read-only Codex thread listed all 16 project registrations as enabled and `trusted`, with zero registration errors. The app server emitted 15 completed calls across 12 distinct registrations on `UserPromptSubmit`, `PostToolUse` and `Stop`. Both the clock and knowledge messages reached the model. `node .kaif/hooks/context-window.mjs --alive` reported `KAIF Codex hook observed in this thread` and exited 0. `SessionStart` on compaction or clear, the write-matched `PreToolUse`, `SubagentStart` and `Interrupt` were covered by the trust check only.

Two details matter when repeating the check on Windows. The saved trust keys use `d:`. `hooks/list` with `cwd` spelled `D:` returned 16 `untrusted` even though every saved `trusted_hash` matched. The same query with `d:` returned 16 `trusted`. A nested smoke process also has to drop its inherited `CODEX_THREAD_ID` and `CODEX_SESSION_ID` before starting a fresh app server. With the parent IDs inherited, the first smoke received prompt hooks but `--alive` exited 1. The clean child process reproduced the positive result above.

## Sol Extra High measurement

The current Codex rollout recorded `gpt-6.2-sol` and reasoning effort `xhigh` in `turn_context`. Window from `task_started` at `18:46:34.875 +03:00` through the response at `19:00:46.489 +03:00` that covered the completed update and entry checks. Wall time was **14 min 11.614 s** across **58 model responses**. The report publication, commit and final reply come after this cutoff. The separate CLI smoke uses its own token accounting.

| Counter | Tokens |
| --- | ---: |
| Input, including repeated context | 6,901,863 |
| Cached input | 6,737,920 (97.62%) |
| Uncached input | 163,943 |
| Output, including reasoning | 30,145 |
| Reasoning within output | 4,526 |
| Total input plus output | 6,932,008 |

Reproduce the measurement from the rollout JSONL by filtering `token_usage_record` on the turn and model, counting response records and reading the last record's `turn_token_usage`. Subtract its timestamp from `task_started` for wall time. Output divided by elapsed work time was 35.40 tokens/s, including tool and network waits in the denominator. The rollout has no isolated model decoding timer. This is one Sol field sample for a comparison against an equivalently measured Astra Medium run.
