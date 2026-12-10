# Plan 67 — Epic 65 phase 1: first read-only KOMP launcher build

> **Created:** 2026-12-10 · development planning opened by Nikolai.
> **Parent:** [Epic 65](65_EPIC_krinik_oblivion_mod_pack.md) and its [baseline plan 66](66_epic65_phase1_baseline_and_catalog.md).
> **Status:** Read-only Windows prototype verified on 2026-12-10. Baseline approval and the clean-copy recipe remain open under plan 66.
> **Outbound:** Build and fixture evidence for the launcher, installer and removal phases.

## Goal vector

Carry the accepted visual direction into a Windows window that can inspect a game folder, take the player's profile and language selection, and explain which files and state would change. Exercise the same planning path with test data while the actual Fixed Vanila recipe is reconciled. Preserve the observed game tree and player data throughout this first build.

## Acceptance criteria

| Case | Expected observation |
|---|---|
| Folder and identity | In the Windows window, choose a supported test-game folder with spaces and Cyrillic characters. The window shows the detected build and opens the installation dialog. A wrong folder and a folder with an unsupported build show distinct actionable messages. Neither yields an applicable plan. |
| Installation choices | For the four Fixed Vanila/Full × EN/RU fixture combinations, the dialog produces the corresponding deterministic file plan. The plan identifies the selected release and game build and lists downloads, writes, replacements and existing-file conflicts. The UI shows the result and the fixture can assert the plan independently. |
| Removal destinations | In the fixture, a complete Full installation can plan either Fixed Vanila or Clean. Fixed Vanila can plan Clean. Full → Fixed preserves baseline components and leaves a valid target activation order. Both Clean plans list restoration of original content and removal of pack-created content. A fixture with pre-existing foreign files preserves those files and reports their presence. A move whose input state is incomplete or whose required original is missing shows the reason and yields no applicable plan. |
| Read-only run | Compare a before/after inventory and content hashes of the test root and save/config fixtures after success, rejection and cancellation. The comparison records zero differences. The program can save its diagnostic outside the inspected game root. |
| Native visual check | Observe the actual Windows window and its installation dialog with the selected Ivory art. Compare a full frame and 3× crops of chrome, buttons and dialog edges against the KUIPS frames. Check at 100% and one available scaled Windows display setting, and record the actual settings and results. |

## Work

- [ ] **Confirm the game inputs with plan 66.** Epic anchor: «Восстановить проверяемую базу, свести источники в каталог кандидатов и проверить ограничения распространения.» [Baseline candidates](../games/OblivionRemastered/PACK_BASELINE.md) and a private executable fingerprint were recorded. The approved support matrix and clean-copy verification remain under plan 66.
- [x] **Run the Windows host probe.** Epic anchor: «Спроектировать путь игрока и макеты в KUIPS.» The WebView2 shell displayed the selected markup at 96 and 288 DPI, and the missing-runtime case was exercised. The [run report](../testcases/reports/2026-12-10_komp-native-readonly.md) records the measurements and crops.
- [x] **Connect the read-only folder and version check to the window.** Epic criterion 1 anchor: «Лаунчер определяет поддерживаемую установку игры или проверяет выбранную папку, показывает версию и применяет только сборку, совместимую с этой версией.» Automatic Steam search reuses Conan's KeyValues path. The probe recognizes the game executable through catalog SHA-256 because the observed PE fields are empty. The native GUI stood on one-copy, multi-copy, invalid, unknown, and incomplete cases.
- [x] **Resolve the selected profile and language to file operations.** Epic criterion 10 anchor: «На первой установке основная кнопка внизу справа открывает окно выбора языка и двух вариантов сборки.» All four fixture combinations produced the expected path sets, amounts, conflicts and plugin order through the modal.
- [x] **Give the planner the two removal destinations.** Epic criterion 12 anchor: «Из полной сборки можно перейти к пофикшенной ванили или чистой игре. Из пофикшенной ванили можно перейти к чистой игре.» All three transitions, missing backups, modified files and an explicit language change in Settings passed the Windows cases. Removal to Fixed preserves the installed language.
- [x] **Run the Windows cases and hand off.** Epic criterion 9 anchor: «Проверяем, что по тем же сценариям можно пройти в живом окне лаунчера.» [Case set](../testcases/TC_komp_launcher_readonly.md) and [run report](../testcases/reports/2026-12-10_komp-native-readonly.md) record the result. Proceed to file application on an isolated game copy after the baseline and production installer design are ready.

## Verification

Use the [focused KUIPS sheet](../testcases/reports/2026-12-10_komp-kuips-ivory-install-and-updates.md) as the screen reference and the artifact paths above as the evidence for the Windows executable. Keep fixtures and expected file operations prepared independently of the calculation. Inspect the simulated restoration outputs and the before/after inventory of the real test root. This plan covers detection, choice, planning and visual handoff. The next installer phase proves real writes, interrupted transactions and actual restore on a separate clean copy.

Interview #043, Q1 sets the first release to text selection with the original game voices. The prototype's SynthVoiceRu text describes the later voice update. Before release, derive any voice choice from the actual release manifest and verify that the first Russian installation plan has no voice assets or replacements.

## Risks

| Risk | Reaction |
|---|---|
| The exact edition and game build vary | Keep release support tied to observed identifiers. The first run uses a versioned test fixture and logs which real installations were inspected. |
| A game update or foreign mod changes a managed file | Display the affected path and reason. Establish ownership from the installed record and pre-install journal before offering a state change. |
| The native shell changes the appearance or fails on a target machine | Keep the local probe and its startup and DPI evidence. Resolve the host choice using that run before implementing installer operations. |
