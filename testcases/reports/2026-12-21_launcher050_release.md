# Launcher 0.5.0 · final qualification, 21 December 2026

## Work and basis

[Scope](../TC_launcher050_release.md), [launcher backlog](../../plans/launcher050_backlog.md), [preceding issue 1 results](2026-12-21_komp247.md). Independent review scope is the full launcher, release builder and integration from launcher-v0.4.1. Publishing is a separate owner decision.

## Stand

Windows 11, one 3840×2160 monitor, no additional physical monitor or hardware virtualization. [OWNER] 16:15 Minsk «ну конечно можно» · «ты же тестируешь» · «это разрешение по умолчанию для тебя». See house rule 11. Private Windows desktop, local HTTP and disposable files. The published 0.4.1 SHA-256 9131a6643a72d42ade821f96e24c50ea01b86b828c8eee4567dc6a04aaf2b33d matched the release API and local verified copy. The copy under the newer development branch named 0.4.1 had a different hash and was excluded. Defender 1.467.105.0 returned 0 on the published file before use.

## Candidate before the independent review

26491d1 in .work/komp042/github. Launcher 0.5.0 with pack 0.4.1. Rebuilding reproduced 19,878,400 bytes and SHA-256 58bb5231ed65c44ce32f8ec8874528ba3468a3c6790db3e1840dc4c1de24a57d. [Defender result](../../.work/launcher_release050/KrinikOblivionLauncher_0.5.0_Defender.txt) at 13:20:20 UTC, no threats reported. Only this hash is covered.

## Direct upgrade

Run python -B -X utf8 testcases/tools/komp165_handoff.py --published. The exact published launcher ran and the native button was clicked on the private desktop. The disposable test used a synthetic installed 0.4.1 receipt and a real game Shipping file. The feed returned only a launcher offer. No external server, game startup or production installation was involved. Closing without accepting fetched only metadata. Disconnect after 8192 bytes produced a warning and left the original executable intact. Restart and retry replaced it with the exact candidate. The new window reached Play. HTTP order /releases, /launcher, /releases. Settings, selection, receipt and fixture bytes compared equal. Current and older version offers requested no binary. komp040_selfupdate.py also rejected a bad digest, early exit, wrong version and wrong alias. The first desktop harness lost the error popup by indexing all windows by PID. The corrected check follows GetLastActivePopup.

## Display and latency

- komp042_ui.py tested both languages at 96, 120, 144, 192, 288 and 384 DPI. Verified update priority, link destinations, frame insets, button visibility and three About closes per scale. The 960×540 independent [capture](../../.work/launcher_release050/transition.mp4) contains 146 sampled frames. First restored frame at 9 ms and later samples within two levels of the final pixels. The video uses constant playback speed. Timing comes from the original samples.
- Baseline failures at 96 and 144 DPI counted pending paints immediately inside the close handler. A regular event cycle cleared them. Synchronous full refresh took about 124 ms of a 135 ms close. At 384 DPI, after removing that call, drawing the saved frame still cost 71–84 ms. Direct output in 26491d1 took 1.96–4.73 ms for the whole handler across 18 samples. Zero pending paints after dispatch. A separate nonstandard bitmap forced the slower fallback at all six scales. It passed the visual control state checks but at 384 DPI it took 125 ms. The normal saved frame is 32-bit ARGB.
- komp164_display.py used a separate window station with an independent clipboard. Native paste retained the full quoted Unicode path and normalization resolved the existing directory. A bad path failed. Apply, verify and remove hit tests and install controls passed in RU and EN after each simulated DPI transition, including the return to 96 DPI. Native focus and keyboard traversal were tested separately by komp050_review.py on an interactive desktop. No physical mixed-DPI move was possible.
- On matching fixtures, 20 layouts at 384 DPI took 1.81 ms at 48fff93 and 1.66 ms on the candidate. Twenty refreshes took 6.73 and 4.77 ms respectively. No repeated font changes. DPI change handlers took up to 3.10 ms on the candidate. This excludes subsequent painting. First process launch to the installed UI took 1.29 s baseline vs 1.41 s candidate. Warm 0.91 s vs 0.98 s and changed executable 1.00 s vs 0.96 s. These single samples include host scheduling and do not show a startup improvement. The baseline was compiled from tagged sources with current artwork. Cold here means fresh launcher state, not a cleared Windows disk cache.

## Regression and limits

komp159_instance.py passed simultaneous launch, minimized restore and recovery. komp159_recovery.py passed seven interruptions and exact preserved backup inventory. komp042_model.py passed eight transfer budgets, duplicate and malformed metadata, refusal and retry. komp247_install.py passed the signed file, an edited runtime number, the development copy, the Steam retry button and changes during staging and commit. The tests never launch the game. No claim of compatibility with every future game build.

## Review and disposition

The independent reviewer examined the module structure, sampled source and tests, and ran a synthetic publisher counterexample on 26491d1. The assessment covered the launcher, integration and publisher, without a line-by-line audit. It found no confirmed blocker for the standalone EXE. Strengths include the separate delivery policy, single-instance gate, journal checks under lock, atomic replacement and retained player backups. Main weaknesses include the large form controller, the number of interacting state flags, dated comments and the installer's dependency on the form for catalog lookup.

I verified the findings and made the following corrections in 663b228. The reviewer did not independently retest these changes.

- [Publisher](../../bugs/249_DONE_launcher_publisher.md). Before correction both full and mixed-base publishers accepted permutations, incorrect equal-length substitutions and four invalid destination types. After correction all twelve negative cases were refused. Both fixed cases passed. The actual 0.4.1 replay reused 93 assets, produced 23 and matched the prior metadata byte for byte.
- [Refresh and selection](../../bugs/250_DONE_launcher_reload.md). A live window with a seeded paused selection and an altered test executable received a different tag. The test failed before correction and opened setup after correction. Longest measured DoEvents call dropped from 223 ms to 36 ms, 39 ms with logging. In that logged run the final Launcher.Refresh span was 9 ms and Render took 4.1 ms. DoEvents includes other messages and paints. Some calls still exceed 16 ms. This test used the real reload entry point, not a physical F5 key.
- Installed catalog lookup now belongs to KompPlanner. Updating Full EN with the signed executable, interrupting and resuming, receipt matching, settings and all 617 hashes passed after the move. Keeping the two large modules readable remains maintenance work.

## Final EXE · 663b228

Launcher 0.5.0, 19,878,912 bytes. Rebuilt with identical SHA-256 e8a7801cdb6678c60011e0e167f99816baa52f0669f512ad28ef00e7494d04cb. [Local Defender](2026-12-21_launcher050_Defender.txt) returned 0 with no threats reported. Local scanning was the owner's choice in place of manual Microsoft submission. During subsequent preparation the EXE had already been submitted for external analysis before the owner ended external checks at 16:36. Only the local Defender report is maintained. No publication.

The original 0.4.1 EXE repeated the direct handoff, interruption and retry with these bytes. The successor fetched the feed again and preserved the fixture and settings. The 90 printed checks, seven interrupted repairs, five updater interruption points, eight delivery budgets, Steam install and retry cases and display checks passed again. The six scales are simulated. Twenty refreshes took 3.21–3.80 ms per batch. The ordinary About handler took 2.30–6.28 ms. All 18 dismissals, including forced fallback, drained their paint queues. The fallback took up to 76 ms. [Final 146-frame capture](../../.work/launcher_release050/final/transition.mp4) showed the first restored frame after 6 ms. Startup under concurrent tests was 1.51 s cold and 1.00 s warm. No external distribution, production feed promotion, separate physical monitor or real player machine was used.

## 16:40 Minsk · local documentation

Read both previous launcher release bodies and both prior pack pages with gh and verified their presentation in Chrome. The independent language pass identified a repeated 0.4.1 change and ambiguous references to Steam. Replaced the duplicate with failed-update rollback, named the actual retry button and clarified the folder. The release text passed the voice check. Local GFM rendering verified two buttons in each of the notes and README, matching digests and pinned Defender links. Both languages passed desktop/mobile layout and the two-page preview was inspected. Public links require the planned tag launcher-v0.5.0. No historical release pages were modified. Local documentation commit 4372ea1 includes the current public main. No tag or publication.
## Published release and owner installation

[OWNER] 21 December 2026 16:44 Minsk · «и выпускаем релиз. даю добро. Ишую - ответить человеку со ссылкой на новый релиз, попросить пожалуйста его дать обратную связь нам, и закрывать тикет» · 16:46 «и давай удалим 0.3.0 релизы из ГХ» · 16:47 «и мне локально на мою сборку тоже было бы здорово последний лаунчер поставить и ярлык на столе».

Published [launcher-v0.5.0](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.0) at af790c8, one 19,878,912-byte asset. The downloaded file and tagged local Defender report matched the final digest. The launcher release left pack v0.4.1 latest. Both 0.3.0 releases and their assets were deleted, both source tags retained. [Reply](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/1#issuecomment-7914113542) read back, issue closed as completed. Player feedback remains welcome.

I omitted language navigation on first publication. Corrected the live release body and main at 348dad6. Both language buttons were opened in Chrome, both returned the expected localized page with a download link. The published release body matched main exactly. The release tag and executable stayed unchanged. [Checklist and examples](../../researches/oblivion/KOMP_RELEASE_NOTES.md#чек-лист-выпуска).

Installed the downloaded launcher in the active game folder. The Krinik Oblivion 0.5.0 desktop shortcut launched that exact file. The actual live feed reported launcher 0.5.0 and pack 0.4.1. The installed state showed Play, settings, feedback and guide. Closed the launcher normally. Receipt SHA-256 stayed unchanged. The old Krinik shortcut was archived privately and the separate vanilla shortcut was left alone.
