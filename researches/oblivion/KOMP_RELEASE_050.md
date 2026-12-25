# How 0.5.0 can go out whole, and when the old releases can go

> **Created:** 2026-12-25 14:57 +03:00 · the coordinator of 25 December 2026
> **Parent:** [epic 186](../../../OblivionRemastered/plans/186_EPIC_komp050_release.md)
> **Status:** the research for the epic, web and local. What was not found is named

## What he has asked for

[OWNER] 25 December 2026 14:56 Minsk · «И она будет полная, со всеми файлами, переводами, озвучками, и после релиза 0.5.0 можно будет удалить прошлые релизы сборки, когда докажем, что 0.5.0 стабильна». And at 14:54 the number 0.5.0, the generator and the quality of things move on.

## What others do

- A release on GitHub takes up to 1000 files, each smaller than 2 GiB, with no limit for the whole and none for the traffic. [GitHub, about releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases). A file of exactly 2 GiB was refused, [discussion 61733](https://github.com/orgs/community/discussions/61733).
- The way back is settled before it is needed and rehearsed once for a large release. [WooCommerce, release readiness](https://developer.woocommerce.com/docs/contribution/releases/readiness/), [Amazon, release and operations](https://dev.to/amazonappdev/release-and-operations-excellence-2a6g).
- What counts as good enough is written down before the release and not after the first complaint: stages, how long each is watched, what stops it. The same source of Amazon. A stopped release does not take back what players have installed.
- For lists of mods a version is a plain number and an installed list is updated, never installed anew. [Wabbajack, compilation settings](https://wiki.wabbajack.org/modlist_author_documentation/Compilation%20Settings.html).
- **Not found:** a rule how long an old release has to stay beside a new one, and how other packs treat old saves. So both are ours and his to decide.

## How it stands here, read on 25 December 2026 14:57

| Release | Size | Taken by | Who still needs it |
|---|---|---|---|
| 0.4.0 | 7.69 GB | 2158 downloads | 0.4.2, 0.4.4, 0.4.5 and 0.4.6 take pieces from it |
| 0.4.1 | 7.67 GB | 2906 | the newest pack for launchers 0.4 |
| 0.4.2 | 0.06 GB | 117 | nobody |
| 0.4.4 | 11.53 GB | 1169 | 0.4.5 and 0.4.6, and the newest pack for launchers 0.5.0 to 0.5.4 |
| 0.4.5 | 0.38 GB | 351 | 0.4.6 |
| 0.4.6 | 0.04 GB | 107 | the newest pack for launchers from 0.5.5 |

`python -B -I -X utf8 pack/pieces.py needed` says it, downloads are the sum over all files of a release and no number of players.

- ✏️ 25 December 2026 15:31, corrected by the next coordinator: **the whole release has its tool.** [OWNER] 23 December 2026 23:55 Minsk · «0.5.0 будет полноценной сборкой, а все до неё удалим потом», [plan 179](../../../OblivionRemastered/plans/179_DONE_piecewise_updates.md), was carried out the same night: `pieces.py stage` refuses X.Y.0 on purpose, «cumulative.py makes it, without a base», and takes files for X.Y.Z only from its own series, `pack/pieces.py:226` and 243. The public half of 0.5.0 holds this code. So 0.5.0 goes out by `pack/cumulative.py <export> <new folder> --notes <text>` with no `--base`, complete, with manifest.json of format 1, `pack/CUMULATIVE.md`. Case U14 of plan 179: with every release before 0.5.0 gone an installation and an update to 0.5.1 work.
- 0.4.4 was the last whole one, 71 files.
- The trial pack of 25 December holds 806 objects, 14.5 GB unpacked, for four editions in two languages with both voices.

## What follows for the epic

1. **Whole means two things to prove:** a clean installation takes nothing from another release, and an update from 0.4.6 still fetches only what has changed.
2. **Old launchers:** a release of format 1 is read by every launcher, says the contract, and format 3 begins again with 0.5.1. So when 0.4.1 and 0.4.4 go, launchers 0.4 and 0.5.0 to 0.5.4 still find 0.5.0. Open and to be tried in phase 5 with each published launcher: whether they carry out the instructions of the new pack, its launch flags and policies of config, or offer their own update first.
3. **Deleting is for ever:** every pack from 0.4.0 to 0.4.6 becomes impossible to install, a player cannot go back. So the way back for a player of 0.5.0 has to be something else than an old pack, a repaired 0.5.1 quickly.
4. **Stable has to be a number, written before the release.** Proposal in the epic, his decision.

## Open forks for him

- What proves 0.5.0 stable. · Which number the generator gets, 0.6.0 is our proposal.
