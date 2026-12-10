# Plan 67 — Epic 65 phase 1: first read-only KOMP launcher build

> **Created:** 2026-12-10 · development planning opened by Nikolai.
> **Parent:** [Epic 65](65_EPIC_krinik_oblivion_mod_pack.md) and its [baseline plan 66](66_epic65_phase1_baseline_and_catalog.md).
> **Status:** Planned. The Ivory mockup and the December installation evidence are available.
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

- [ ] **Confirm the game inputs with plan 66.** Epic anchor: «Восстановить проверяемую базу, свести источники в каталог кандидатов и проверить ограничения распространения.» Reuse the December build and paths as evidence for what to probe. Record the approved support matrix, edition and plugin/loader destinations in `games/OblivionRemastered/PACK_BASELINE.md`. Start the executable checks on fixtures while the baseline decisions are pending.
- [ ] **Run the Windows host probe.** Epic anchor: «Спроектировать путь игрока и макеты в KUIPS.» Start by loading the existing local Ivory markup in a Windows WebView2 shell. Measure startup, visual parity, keyboard focus, installed runtime, and the behavior when runtime detection fails. Capture evidence and settle the production host only after the probe. See [launcher planning evidence](../researches/65_krinik_oblivion_mod_pack.md#launcher-development-entry).
- [ ] **Connect the read-only folder and version check to the window.** Epic criterion 1 anchor: «Лаунчер определяет поддерживаемую установку игры или проверяет выбранную папку, показывает версию и применяет только сборку, совместимую с этой версией.» Reuse Conan's distinct found/incompatible/installed states. Base the Oblivion descriptor on the game evidence. Feed it a fixture with versioned executable metadata, then verify the supported, wrong-folder and unsupported cases through the actual window.
- [ ] **Resolve the selected profile and language to file operations.** Epic criterion 10 anchor: «На первой установке основная кнопка внизу справа открывает окно выбора языка и двух вариантов сборки.» Define the smallest fixture catalog that distinguishes Fixed Vanila, Full, EN and RU. Record source size and SHA-256, destination relative to the game root, ownership, original state, and the list of expected operations. Route the modal to the planning operation. The result is a preview and a repeatable snapshot of intended changes.
- [ ] **Give the planner the two removal destinations.** Epic criterion 12 anchor: «Из полной сборки можно перейти к пофикшенной ванили или чистой игре. Из пофикшенной ванили можно перейти к чистой игре.» Use one target-state calculation for install and removal. A Fixed Vanila result retains the baseline and drops full-only files and activations. A Clean result restores files backed up before KOMP and removes KOMP-created files. Include an original voice archive and a shared plugin list in the fixture. The planned default for Full → Fixed is to preserve the installed language.
- [ ] **Run the Windows cases and hand off.** Epic criterion 9 anchor: «Проверяем, что по тем же сценариям можно пройти в живом окне лаунчера.» Write `testcases/TC_komp_launcher_readonly.md` before the run. Make each test folder and expected plan available to the verifier, then record the observed results in `testcases/reports/`. Proceed to file application on an isolated game copy after the baseline and production installer design are ready.

## Verification

Use the [focused KUIPS sheet](../testcases/reports/2026-12-10_komp-kuips-ivory-install-and-updates.md) as the screen reference and the artifact paths above as the evidence for the Windows executable. Keep fixtures and expected file operations prepared independently of the calculation. Inspect the simulated restoration outputs and the before/after inventory of the real test root. This plan covers detection, choice, planning and visual handoff. The next installer phase proves real writes, interrupted transactions and actual restore on a separate clean copy.

## Risks

| Risk | Reaction |
|---|---|
| The exact edition and game build vary | Keep release support tied to observed identifiers. The first run uses a versioned test fixture and logs which real installations were inspected. |
| A game update or foreign mod changes a managed file | Display the affected path and reason. Establish ownership from the installed record and pre-install journal before offering a state change. |
| The native shell changes the appearance or fails on a target machine | Keep the local probe and its startup and DPI evidence. Resolve the host choice using that run before implementing installer operations. |
