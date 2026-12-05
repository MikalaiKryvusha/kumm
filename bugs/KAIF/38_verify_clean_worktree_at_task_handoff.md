# KAIF improvement request: verify a clean worktree before handing back finished work

kaif-fp: .agents/skills/kaif-update/SKILL.md Verify and report :: untracked-worktree-debt-at-handoff :: v2.10
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/212
**Autocapture:** KUMM, Windows, KAIF 2.10-rc1, Codex, origin tracking.
**Dedup attestation:** Local searches for `clean worktree`, `untracked` with `working tree`, and `грязн.*дерев` found no matching ticket. Origin issue searches for `clean worktree untracked end-chat`, `dirty working tree untracked update-verify`, and `clean tree untracked stash` found field reports and #34 about a tracked team-board file. None covered this handoff gap.

## Gap

`kaif-update` calls for a clean tree at preflight. Its final steps verify the installer, remove transient files and commit the update. They do not require a Git check that includes untracked files before the agent hands work back.

## Field evidence

In KUMM, `update-verify` passed and both the update and the follow-up were committed. `git status --porcelain --untracked-files=no` had no entries. `git status --porcelain=v1 --untracked-files=all` still listed 52 pre-existing owner files as `??`. All 52 SHA-256 digests matched the pre-update inventory. The agent omitted that residual state from the first completion reply, and the owner asked why the tree was dirty. The owner's follow-up requires a clean worktree at handoff.

## Proposed change and acceptance check

At task handoff after a commit, check `git status --porcelain=v1 --untracked-files=all`. Fix or commit in-scope residuals. Record the disposition of pre-existing owner work separately, preserving it with the owner's authorization or naming what is still present. An untracked fixture must prevent a clean-tree claim. A fixture with unrelated owner work must stay recoverable and out of the task commit.

Keep the check separate from installer self-clean. It answers whether Git sees pending work after the task, including `??` entries. The test should also cover a branch that is ahead but has no worktree changes.
