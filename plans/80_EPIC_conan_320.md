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

[OWNER] 12:59 Minsk. «работай автономно, выпускаем сборку». Publish the checked 0.9.2 and 1.2.0 drafts for 3.2.0 and complete the release follow-up. Leave the protected main branch for independent approval.

[OWNER] 14:03–14:05 Minsk. The PC froze and was restarted. VPN interruptions sometimes occur. A connection closed during upload. No cause established. Check the inventory of the draft, including incomplete assets, before resuming.

[OWNER] 14:11 Minsk. «сначала выпустим 1.2.0, который по старой схеме одновляется, и 0.9.2 будет еще на старой схеме» · «а потом выпустим сразу в догонку 1.2.1 лаунчер, который уже сможет на будущее умень новую схему обновлений, как в обливионе». Keep all seven volumes and per-file assets with 0.9.2, including its 1.2.0 launcher. Publish 1.2.1 separately afterwards for future file-only releases. Retain the current game and pack targets. [Transition and verification](57_EPIC_conan_launcher_self_sufficient.md#launcher-121).

[OWNER] 15:15–15:16 Minsk. «админский форс» · «мы сами себе пр не заводим». The [direct push decision](../AGENT_GUIDE.md#git-workflow) supersedes the earlier approval hold. Public main is at 053214e. GitHub marked PR 58 merged. «загрузка продолжается» · «мы с тобой в этом чате на паузу становимся» · «загрузчик пусть тебя в кли сам дергает при обрывах и успехе». Leave upload and event callbacks running during the chat pause. The draft uploads are distinct from publishing. Check the live GitHub inventory, .work/conan320/serial.log and .work/conan320/callback.log when resuming.

## Published 16 December 2026

[OWNER] 16:15–16:16 Minsk. «Мы на паузе ждали загрузки, а теперь снимаемся с паузы и доделываем релизы 🚀» · «Отвечаем людям» · «Оформляем релиз ноутсы» · «Ридми обновляем» · «Отправку ответов разрешаю, без подписи авторства ии». All three releases are public. [Checks and community replies](../testcases/reports/2026-12-16_conan320.md#publication-and-player-feedback).

[OWNER] 16:24–16:32. «Две фирменные кнопки переулючения языка» · «Да не этот скриншот, а красивый на скале» · «На котором писали версии и два лого рисовали» · «А в релизе лаунчера нужен скриншот лаунчера установленной сборки с кнопокой играть» · «Только зрелищные кадры берем, удачные, которые что-то из ярких особенностей сборки демонстрируют». Use the cliff cover with both logos and current versions on pack pages. Show the real installed launcher and Play button on launcher pages. For each language test the download destination and verify the actual destination of the language buttons. [OWNER] 16:50 «И как освежишь ридми - веди работы к мягкому закрытию чата».
