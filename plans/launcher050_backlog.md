# Launcher 0.5.0 · local defect and improvement index

> **Created:** 2026-12-21 · local review
> **Parent:** [Compatibility and delivery](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md)
> **Status:** Launcher 0.5.0 published at af790c8, main documentation updated at 348dad6. [Independent review and final checks](../testcases/reports/2026-12-21_launcher050_release.md). [Published release](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.0).
> **Outbound:** Local tickets only. Release 0.5.0 is live.

[OWNER] 21 December 2026 13:56 Minsk · «Ты оформляешь это локально в тикеты багов и импрувментов, как велит КАИФ? Нужно бы»

## [Six operational plans](../../OblivionRemastered/plans/159_DONE_EPIC_launcher_quality.md)

[OWNER] 21 December 2026 14:07 Minsk · «Все нравится, по всему пишем операционные планы работ и работаем.» · «Две копии запущенного лаунчера не нужно поддерживать. Я так полагаю, что если одна запущена - этого достаточно.» One interactive launcher per Windows session. Multiple game directories remain supported.

[Primary verification, unresolved cases and commands](../testcases/reports/2026-12-21_launcher159.md) · [independent review of the earlier candidate](../testcases/reports/2026-12-21_launcher159_judge.md).

## Work order

[OWNER] 21 December 2026 14:02 Minsk · «У нас приоритет такой, чтобы люди могли обновиться со старых лаунчеров на новый, но главное — качество нового лаунчера. Поддержка легаси низким приоритетом, и она не должна код переусложнять и делать его спагетти.»

1. **Current launcher quality.** Prioritize interrupted replacement, stale actions, integrity checks, performance and a single maintainable implementation. See [replacement](../bugs/222_DONE_replace.md), [stale choices](../bugs/221_DONE_stale.md) and [receipt integrity](../bugs/228_komp_prior_inventory.md).
2. **Required upgrade path.** [Existing launcher to current launcher](../ideas/oblivion/33_DONE_komp_launcher_legacy_matrix.md). Preserve Play and settings on failure and verify restart after retry.
3. **Low priority.** Historical exports, manual old-client combinations and special handling of superseded formats. Keep compatibility decisions outside the main install and recovery flow. See the [scope decision](../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md#priority-and-compatibility-boundary).

## Review evidence

[First verdict](../testcases/reports/2026-12-21_launcher050_independent.md) · [First retest](../testcases/reports/2026-12-21_launcher050_review.md) · [Second verdict](../testcases/reports/2026-12-21_launcher050_judge2.md) · [Second retest](../testcases/reports/2026-12-21_launcher050_round2.md).

The original reviewer priorities describe release impact. KAIF severity in each document describes the incident. A local DONE concerns the stated check only.

## Six gaps identified on 20 December

| Obligation | Evidence and remaining work | Local records |
|---|---|---|
| Launcher understands the release | Format and origin checks exist. The staged inventory now declares required operations, checked before offering a transfer. | 31, 223, 232, 236 |
| Older clients cannot install partial packs | Both extracted feed parsers ignore the patch. Manually copied bundles and historical executables need separate checks. | 33, 224 |
| Two update actions cannot conflict | Local precedence and stale-click cases passed. Verify the full click-to-restart path. | 221, 223, 227, 233 |
| Detect omitted operations at the current version | Detected and reconciled for Quickbar on both Full languages. | 226 |
| Repair without discarding preferences | Missing pack files recover. Explicit user values survive missing history and retry. | 32, 214, 226, 228 |
| Rehearse both orders with actual executables | Direct upgrade and safe refusal are required. The wider historical matrix is low priority. | 33, 36, 222 |

## [Interrupted repair and build checks](../testcases/reports/2026-12-21_launcher245_recovery.md)

Process-loss recovery, preflight and feedback drafts passed on the local candidate. Outstanding work remains in PARTIAL, including mixed-DPI, stale actions and unavailable former receipts. [Capacity and self-update interruption tests](../testcases/reports/2026-12-21_launcher160_pressure.md) passed on the local fixtures.

## Defects

### PARTIAL · 10


- [215 · Repeated hashing scales with total installation size](../bugs/215_DONE_komp_reads.md)
- [217 · Interactive test error reached the owner desktop](../bugs/217_DONE_komp_test_window.md)
- [220 · Fixed 0.1.0 packaging rejects its own small files · low priority](../bugs/220_legacy.md)
- [221 · A stale setup can replace a newer installed release](../bugs/221_DONE_stale.md)
- [225 · Dry controls can launch external processes](../bugs/225_dry.md)
- [228 · Missing prior receipt row can leave obsolete files](../bugs/228_komp_prior_inventory.md)
- [231 · Missing catalog error names the wrong file](../bugs/231_komp_catalog_message.md)
- [233 · The update button can act on a withdrawn offer](../bugs/233_DONE_komp_changed_feed.md)
- [235 · Embedded guide is skipped before installation](../bugs/235_komp_offline_guide.md)
- [236 · A cumulative offer can precede inventory validation](../bugs/236_DONE_komp_patch_offer.md)

### DONE · 27

- [246 · Self-update with insufficient capacity](../bugs/246_DONE_launcher_capacity.md)
- [211 · Rollback needs extra space to copy the displaced file](../bugs/211_DONE_komp_undo.md)
- [222 · Replacement interruption can leave the shortcut without an executable](../bugs/222_DONE_replace.md)

- [245 · Repeated repair duplicates player backups](../bugs/245_DONE_komp_repair_retry.md)
- [234 · A release candidate can appear uninstalled in feedback](../bugs/234_DONE_komp_rc_feedback.md)
- [237 · Partial build resources can silently disable the launcher skin](../bugs/237_DONE_komp_asset_preflight.md)

- [242 · Unknown requirements can fall through to ZIP](../bugs/242_DONE_launcher_fallback.md)

- [226 · Installed status hides missing required configuration history](../bugs/226_DONE_komp_same_version_history.md)
- [238 · Repeat operation reports another launcher](../bugs/238_DONE_launcher_lock.md)
- [239 · Verify reports success for an unusable installation](../bugs/239_DONE_launcher_false_clean.md)
- [240 · Stale parent argument suppresses startup recovery](../bugs/240_DONE_launcher_stale_restart.md)
- [241 · Incomplete standalone release passes discovery](../bugs/241_DONE_launcher_standalone.md)
- [243 · Release can require a missing Quickbar plugin](../bugs/243_DONE_launcher_quickbar_dependency.md)
- [244 · Game path appears cropped after opening settings](../bugs/244_DONE_launcher_folder_scroll.md)

- [210 · Pack completion can launch an unrelated executable](../bugs/210_DONE_komp_independent_launcher.md)
- [212 · Publisher omits a required catalog payload](../bugs/212_DONE_komp_publisher.md)
- [213 · Invalid numeric receipt fields stop discovery](../bugs/213_DONE_komp_receipt.md)
- [214 · Missing pack file prevents repair from cache](../bugs/214_DONE_komp_repair.md)
- [216 · Feedback labels the reporter version as the launcher](../bugs/216_DONE_komp_feedback.md)
- [218 · Keyboard cannot reach setup options](../bugs/218_DONE_input.md)
- [219 · Stable launcher layout reallocates button fonts](../bugs/219_DONE_fonts.md)
- [223 · Incomplete launcher evidence can authorize a pack update](../bugs/223_DONE_discovery.md)
- [224 · Staging accepts inconsistent release metadata](../bugs/224_DONE_inventory.md)
- [227 · A different executable version can satisfy a newer release digest](../bugs/227_DONE_komp_exe_identity.md)
- [229 · Copy picker can confirm an offscreen or unrelated row](../bugs/229_DONE_komp_copy_choice.md)
- [230 · Progress can divide by zero during a stage switch](../bugs/230_DONE_komp_progress.md)
- [232 · Unsupported schema values are coerced to integers](../bugs/232_DONE_komp_schema.md)

Related prior visual checks: [About dismissal](../bugs/208_DONE_komp_launcher_about_border.md) and [monitor scaling](../bugs/209_DONE_komp_launcher_frame_scale.md). No physical monitor transition was available.

## Improvements and test coverage

- [31 · Check required launcher operations before offering a pack](../ideas/oblivion/31_DONE_komp_launcher_capabilities.md) Implemented and tested on staged complete and cumulative manifests.
- [32 · Audit and repair incomplete same-version installations](../ideas/oblivion/32_DONE_komp_launcher_history_repair.md) Implemented locally. Confirmed backup and repeat verification passed. Mid-commit process interruption remains open.
- [33 · Verify the transition from installed launchers to the current version](../ideas/oblivion/33_DONE_komp_launcher_legacy_matrix.md) Direct transition remains required. Tagged readers and surrogate activation passed. Historical binary rehearsal pending.
- [34 · Measure and reduce repeated work when showing an installed game](../ideas/oblivion/34_DONE_komp_launcher_startup_cost.md) Initial discovery and changed folder fingerprinting moved to a worker. Physical end-to-end latency remains open.
- [35 · Explain an unavailable update and offer a visible retry](../ideas/oblivion/35_DONE_komp_launcher_retry.md) Visible retry implemented locally. Unsupported operations and unavailable files have distinct messages.
- [36 · Bind every verification run to the executable and test inputs](../ideas/oblivion/36_komp_launcher_evidence.md) Partial evidence in the local report. Automatic per-run capture remains open.

Related requests: [independent language selection](../ideas/oblivion/29_DONE_komp_launcher_languages.md) and [editable game folder](../ideas/oblivion/30_DONE_komp_edit_game_folder.md). No duplicate requests or external issues were created.

## 21 December 2026 · Issue 1 and launcher 0.5.0

[OWNER] «полное совпадение с нашим образцом - неправильно» · «нужно делать менее строгое правило» · «да, просто предупредить, если номер отличается одной строчкой в сводке, и все равно разрешать устанавливать сборку». See [decision 59](../interviews/interview_059_komp_version.md) and [defect](../bugs/247_DONE_komp_steam_detection.md).

[OWNER] «не торопимся, а качественно планомерно работаем над лаунчером 0.5.0, скурпулезно тестируем и запускаем на него ревьюверов». Promised the reporter a fix today [in the issue](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/1#issuecomment-7912365549). Prioritize testing and independent review. No release authorization.

[OWNER] «Лаунчер должен предупреждать, что игру нашел но она еще не до конца установлена и сборку ставить не рекомендуется пока что?» · «да, делаем». With an incomplete Steam installation show the reason, wait for completion and let the player retry without a restart. The other-version warning remains nonblocking. [Verified](../testcases/reports/2026-12-21_komp247.md).

## 21 December · final launcher checks

[OWNER] 16:08 Minsk · «и запустишь в конце ревьювера, и пусть он смотрит на красоту кода. на архетиктурную граммотность построения лаунчера. все ли ему нравится, или есть притензии». Require one review of all launcher modules, their responsibilities, readability, maintainability, implementation quality and release issues.

[OWNER] 16:14 Minsk · «panel-ivory.png» · «важна прозрачность» · «лучше оставляем png» · «а то у кого-то винда может например вебп не прочесть». Keep the transparent PNG for this embedded WinForms panel. The player must not need an optional WebP codec. WebP rules for screenshots remain unchanged.

[OWNER] 16:05 Minsk · «Можно делать не перед релизом, а параллельно с оформлением и выпуском релиза» · «или локально дефендером проверять, как быстрее». For the final launcher use local Defender instead of a separate Microsoft submission. Antivirus checks can run alongside release preparation. See [verification](../researches/oblivion/KOMP_RELEASE_VERIFICATION.md).

## Defender only

[OWNER] 21 December 2026 16:36 Minsk · «нет, не укажешь» · «перестаем проверять через вирустотал» · «только отчеты защитника виндовс делаем и их ведем». This supersedes the earlier external scanning instructions for KOMP. Keep only the local Defender report per released launcher. No external scans or new reports from other services. Do not rewrite previously published releases.
## 21 December 2026 · launcher 0.5.0 publication and local installation

- [x] Publish the tested EXE, keep pack 0.4.1 latest, compare the public download with the local Defender report.
- [x] Correct the language row and open both versioned pages. Keep the approved binary and tag unchanged.
- [x] Reply with the public URL and ask for feedback. Verify issue 1 closed as completed.
- [x] Remove both 0.3.0 releases without deleting the Git tags. Check surviving releases.
- [x] Verify the active game receipt, install the downloaded binary and update the Krinik shortcut. Leave the vanilla shortcut alone.
- [x] Open the actual shortcut, verify the version, selected game and Play state and compare the receipt after launch.
- [x] Record planning, development, documentation and release checklists with examples. No new workflow blocks.

[Published evidence](../testcases/reports/2026-12-21_launcher050_release.md#published-release-and-owner-installation) · [Local method](../KAIF_FRAMEWORK.md#plans-and-checklists-in-kumm) · [Upstream proposal](https://github.com/MikalaiKryvusha/KAIF/issues/244).

## 23 December 2026 · launcher 0.5.2

Large files of the pack lie on the disk once, the voices are called by their author. [Plan](launcher052_disk_space.md).

## 23 December 2026 · the name of the desktop shortcut

- [x] [OWNER] 00:32 Minsk · «и почему у меня на рабочем столе 0.5.0. мы же выпустили след версию». The shortcut is called «Krinik Oblivion 0.5.0», the number of the LAUNCHER, he took it for the pack, which is 0.4.2. [AI] Proposal, waits for his word: call the shortcut «Krinik Oblivion» without a number. The pack and the launcher name their versions inside the window. His machine still runs launcher 0.5.0, 0.5.1 is public since 22 December and he was told about the button «Обновить лаунчер». `komp_switch.ps1` names the 0.5.0 file as its default, look at it after his update. [/AI] ✅ 12:19 Minsk · «и мне обнови на рабочем столе для моей игры локальной»: launcher 0.5.2 lies in his game, the shortcut is called «Krinik Oblivion 0.5.2» and points at it, 12:22. The old launcher files stay, `komp_switch.ps1` still names 0.5.0 as its default.
