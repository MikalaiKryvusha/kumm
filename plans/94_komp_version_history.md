# Plan 94 · The history of the versions stays readable

> **Created:** 2027-01-01 19:33 +03:00 Minsk · coordinator 66 · [OWNER] [the order of 19:30](../PROJECT_HISTORY.md#version-history)
> **Parent:** [plan 189](../../OblivionRemastered/plans/189_EPIC_next_versions.md) · **Status:** in work, seat release66, branch feature/version-history of the public repository
> **Outbound:** [release checklist](../researches/oblivion/KOMP_RELEASE_NOTES.md)

**Goal vector.** Achieve: everybody can read how the pack has grown, the notes of every version with their pictures and films, also after KRINIK has deleted the old releases on GitHub. Maintain: each new release enters the history by itself. Avoid: a picture that lives only as a file of a release, an invented text or date.

## Acceptance

- [ ] Every version from the first one with a text to 0.6.0 has its notes in docs/releases, pack and launcher apart. What was never written is named as missing.
- [ ] No picture, film or link of these notes leads to a file of a release or to a strange address. Scale: addresses outside the repository. Meter: komp_version_history.py. Target: 0.
- [ ] README has the section «История версий» and «Version history» **with a picture or a film for every version**, [his word of 19:57](../PROJECT_HISTORY.md#version-history): version, date in words, its main news, link to the notes on main. Newest on top, both halves name the same versions, released ones alone. What is lost is filmed anew, not left out.
- [ ] The guide has the section near its end, short lists of what each version brought, in both languages, [his word of 19:54](../PROJECT_HISTORY.md#version-history).
- [ ] A full copy lies in F:/ai_sandbox/KUMM_TEMP/version_history and opens without a network.
- [ ] The release checklist has the step: a new row, a new copy, the check green, before an old release is deleted.

## Steps

1. [ ] release66: inventory, missing texts out of the git history, pictures into docs/media, the tool with its test, the section.
2. [ ] Coordinator: read the texts, merge into feature/060-integration, the step in the checklist, the local copy.
3. [ ] It goes out with the README of 0.6.0. It needs no new build and does not hold the release.

## Risks

- The step `readme` of the release writes eight places of the README: the row of 0.6.0 and its test go together.
- KRINIK deletes a release before the copy exists: the check is green first, he is told then.

## Decisions made without the owner

The section stands in the README and not in the notes of the last release, because those leave with their release. He named both places.
