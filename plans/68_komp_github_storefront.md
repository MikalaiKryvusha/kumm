# Plan 68 — KOMP GitHub storefront MVP

> **Created:** 2026-12-10.
> **Parent:** [Epic 65, Start](65_EPIC_krinik_oblivion_mod_pack.md) · [reference inventory](../researches/oblivion/65_krinik_oblivion_mod_pack.md#github-storefront-reference).
> **Status:** Published and observed on GitHub 2026-12-10 16:10 +03:00. [TESTED: 2026-12-10 · public GitHub reader path at two widths · testcases/reports/2026-12-10_komp_github_storefront.md]
> **Outbound:** [Public KOMP GitHub repository](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack).

## Goal and acceptance

**Achieve.** Give an Oblivion Remastered player a public project page that shows which packs are being made and where the first build will appear.

1. The anonymous GitHub Code page shows the cover, full pack title, and development status. The header fits the desktop and 390 CSS pixel viewports and has no failed artwork requests.
2. Both language entries explain both profiles, link to Releases and Issues, and identify the launcher image as an engineering prototype. Click the language and section links on GitHub and observe the destination text.
3. The hero and prototype images use existing project material, weigh under 1 MiB together, and contain no local paths or private identifiers. Read the rendered frames and compare staged files with the declared scope.
4. The About sidebar shows Oblivion Remastered and discovery topics. Read the public page and the repository topics from GitHub after saving.

## Work and checks

- [x] Prepare two README entries and the two public WebP derivatives. The cover derives from the approved artwork and the launcher frame from `run-ww3CV4` in the [native run](../testcases/reports/2026-12-10_komp-native-readonly.md).
- [x] Check the staged source, image weights and links. Review the rendered pages in a browser at desktop and mobile widths. Run the independent text and scope check.
- [x] Push to KOMP and update the topics. Check the public GitHub Code and English pages at both widths and read through Releases and Issues. Record the observed results under `testcases/reports/`.

Risk controls. Keep the approved pack names and art. State that the first release is in development. Scan the native capture for stand paths and account data before it leaves the machine.

AUTH: user said «начинаем с красивого MVP оформления репозитория гитхаб».

## About description update

`[OWNER]` 2026-12-10 16:22 +03:00, current chat with the GitHub About frame: «подробнее. Расширяющая игру, приносящая множество QoL фич и погружающая игрока в длительное иследование живого захватывающего мира TES 4 Oblivion».

The About text describes the purpose of the full edition. It expands the game, adds quality-of-life features and invites players to spend time exploring Cyrodiil. It keeps the existing English register. Updated and verified by API readback and by reading the visible anonymous Code page at 1440 pixels in dark mode on 2026-12-10 16:23 +03:00.

## Decisions made without the owner

- Cropped the approved artwork to 1440 × 672 for the header and linked the 4K master. Used the real native profile and language dialog from the stand.
- Put English in a linked README. Used the standard Releases and Issues pages and five GitHub discovery topics. The release page is empty and the README names the first release as in development.
- The upload control for a separate social preview requires an authenticated GitHub browser. The public README cover is verified. The optional sharing preview was left as a later metadata task.
