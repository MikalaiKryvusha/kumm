# Test run report — KOMP GitHub storefront

## Work

Check the [storefront MVP](../../plans/68_komp_github_storefront.md) against the reference inventory and public reader paths. Cover both languages, both viewports, development status, and the navigation actions.

## Contour

REAL WORLD: accumulated — existing public repository, Git history, ruleset and two issue/release surfaces. Data and machine — GitHub `main` at `0b4de8e0d4b6cedc5b432959250429eb660120a7`, Chromium at 1440 × 1000 in light mode and 390 × 844 in dark mode. Path — the existing public repository's Code tab and linked English README, viewed anonymously.

## Runs

| # | Moment | Command | Result |
|---|---|---|---|
| 1 | 2026-12-10 16:09 +03:00 | `node .work/komp_storefront/check.cjs` | GitHub rendered both drafts. Chromium showed the expected header, two pictures and both language variants in four runs. |
| 2 | 2026-12-10 16:10 +03:00 | `node .work/komp_storefront/check.cjs --live` | Chromium rendered both languages at each width and followed the section, language, release and issue links. |
| 3 | 2026-12-10 16:10 +03:00 | `gh repo view MikalaiKryvusha/krinik-oblivion-mod-pack --json description,repositoryTopics,defaultBranchRef,isPrivate` | Public `main`, expected description, five expected topics. |

## Checks

Hygiene: `git diff --cached --check`, KAIF voice lint and the stylometry core check passed. The independent language and source reviewer decoded both WebPs, checked the destinations and identified three text fixes. The final images total 382,032 bytes.

Functional run: Opened the live Code page without signing in and checked both language variants in Chromium. Read the rendered frames and the recorded navigation. Clicked in-page navigation and both language switches in both viewports. On desktop, read the Releases and Issues pages after clicking their README links.

| Case | Status | Observation |
|---|---|---|
| Header and status | pass | Both editions show the full title, panorama and first-release status across all four combinations. Both WebPs decode. The mobile article is 324 CSS pixels wide and its content fits within 324 pixels. |
| Language and section navigation | pass | The editions link reaches its heading in each language. The language links open the corresponding rendered README. |
| Releases, Issues and About | pass | Releases says there are no releases. Issues opens its issue list. The Code page displays five repository topics alongside the game description. |
| Image provenance | pass | The WebP banner depicts the approved Cyrodiil art. The second image shows the staged Windows launcher in its setup dialog. The caption identifies the stand, and the image has no visible local paths. |

## Found

- Draft copy needed to make the synthetic test data explicit and to describe mod switches in terms of compatibility. Both language variants were revised before push.
- The draft voice check read HTML attribute delimiters as Russian quotes. Converting the image markup to Markdown cleared the hits. The observed 1281-pixel native width also corrected the draft harness's assumption of 1280 pixels.

## Traces

- [Public Code tab and README](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack#readme), [English README](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/blob/main/README_en.md), [public commit](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/commit/0b4de8e0d4b6cedc5b432959250429eb660120a7).
- Local `.work/komp_storefront/` contains the browser command, `live_result.json`, desktop and mobile screenshots, and recordings. A browser can repeat the case list using the public pages above.

## Verdict

Pass for the functional storefront checks. The owner's visual and stylistic verdict remains open.
