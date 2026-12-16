# Move the Conan pack to 3.2.0

[OWNER] 16 December 2026 10:43 Minsk. «Давай станем на паузу. Как докачается, сделаем все для адаптации сборки в 3.2.0, и выпустим сразу для неё нашу версию.» [OWNER] 10:45 «Лаунчер называем 1.2.0». Release pack 0.9.2 and launcher 1.2.0 directly for 3.2.0 after adaptation. No 3.1.1 release. [Checks and next steps](../testcases/reports/2026-12-16_conan092.md).

**Goal** Leave one working Conan installation on 3.2.0 with the owner's saves, plus the pristine download and build sources per house rule 25. [Request and evidence](../researches/80_conan_320.md).

1. Preserve the old inventory and verify the download. [Steps](81_epic80_input.md)
2. Compare overridden assets and underlying game CL. Check mod loaders, launcher's offline and online matching, conflicts and settings. Reject a mixed build or incompatible candidate.
3. Deploy on a separate copy. Verify every intended mod, menu version, load, movement, feats, level-up, schedules, exit and reload. Record frame timing and errors. Keep the working 3.1.1 until this passes.
4. Switch the working target. Verify save migration and personal files before retiring only the superseded working installation. Keep one public release per intended game CL available to existing users. No release without matching feed and files.

## Release run, 16 December

[OWNER] 11:52–11:53 Minsk. Replace the old working copy, preserve the download, check the mod list and logs, start a new single-player game, run for a minute and benchmark FPS. Publish both releases and notes, update README, reply to and close open GitHub issues, respond on Nexus. 12:05 «Возможность работы старого сейва - будет хорошим бонусом». Old save compatibility is optional. Retain the data and prioritize new-game quality. 12:17 Skip cinematics during agent tests.

[OWNER] 12:41 Minsk. Publish in the next chat. [Handoff and verification](../testcases/reports/2026-12-16_conan320.md#handoff-for-the-release-chat).
