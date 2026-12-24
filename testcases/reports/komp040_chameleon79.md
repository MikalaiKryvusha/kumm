# KOMP 0.4.0 · Chameleon 79
[OWNER] 2026-12-15 01:19 Minsk. «Начинаем с эксперимента №79 с Хамелеоном. В этом чате общаемся текстом, без озвучки.»

Basis [plan 79](../../plans/79_komp_chameleon.md), [prior control](../../bugs/168_DONE_komp_chameleon.md). Private Full RU, desktop Play. [TESTED: 2026-12-15 · visual experiment · testcases/reports/komp040_chameleon79.md]. The installed appearance fails the revised target. No visual change deployed.

## Cases before execution
- Smoke. Snapshot and hash saves, settings and remote. Continue the disposable KOMP Test at the sewer gate from prequip130/cham131. Inspect live world, loader, third person, Chameleon 100 and default scalars. No travel or equipment change.
- Controls. Frame the lit face, hair, shirt and grille. Hold simulation, camera and exposure steady. Record normal appearance, default overlay and an empty background if possible.
- Boundary and single-variable tests. Follow all values from plan 79. Read back the live overlay and actor value around bursts of PNGs. Reject drift. Return to default and retake endpoints. Compare the same regions with temporal noise, edges and blank background. Probe interactions or mesh visibility if unresolved.
- Recovery. Restore default values, remove the effect, verify absence of the overlay and normal appearance. Quit, compare receipt and original hashes. Keep only local evidence. No implementation or performance change under acceptance.

[OWNER] 2026-12-15 01:25 Minsk. «Ну что-то он даже чуть не стал прозрачным на 100% хамелионе... А должен был бы быть чуть прозрачным». At 100 the background should be faintly visible through the hero with readable features. Distortion alone fails this criterion.

[OWNER] 2026-12-15 01:26 Minsk. «А вот это размытие "масло на воде" мне не нравится, его бы поменьше. Полагаю, за него как раз и отвечает параметр силы магического эффекта». Test this hypothesis while holding gameplay strength at 100. Reduce the distortion in proposed alternatives.

[OWNER] 2026-12-15 01:29 Minsk. «От первого лица с луком и мечом в руках тоже важно проверять». Add first-person rendering trials for both held items. Observe hands and item separately, original, active, less distortion and removal. No combat.
[OWNER] 2026-12-15 01:31 Minsk. «Лучше смотри от первого лица на воду и руины». Use the lake and ruins for first person.
[OWNER] 2026-12-15 01:39 Minsk. «Ставь 50 чтобы понять, а не крайние». Add the intermediate case using the verified single CHML effect 00066C40 magnitude 50, with the player and item materials read separately.
[OWNER] 2026-12-15 01:41 Minsk. «Может модель героя и предметов - это разные материалы и у них разный эффект хамелиона? Может их нужно синхронно делать?» «Да, видно что в центе мечь есть, но сииииильно прозрачный».
[OWNER] 2026-12-15 01:42 Minsk. «Вот я про это и задумал мод, чтобы ослабить прозрачность». Reduce excessive transparency, keep some background visible. Compare matching the held item to the player overlay.

## Outcome

[Local comparison](../../.work/komp112/chameleon79/index.html) · [SpellStrength](../../.work/komp112/chameleon79/SpellStrength.webp) · [MaxRefraction](../../.work/komp112/chameleon79/MaxRefraction.webp) · [Blend Value](../../.work/komp112/chameleon79/Blend_Value.webp) · [observations](../../.work/komp112/chameleon79/run.log) · [measurements](../../.work/komp112/chameleon79/metrics.csv). Each frame in the gallery links to the original. Other originals share the same directory. Suffixes _1, _2 and _3 denote the three frames in a burst. Before and after readbacks share the stem in JSON.

[OWNER] 2026-12-15 01:44 Minsk. «Ой, точками справа плохо». The owner rejected the rightmost dotted option in bowvariants.webp. [Visual goal and gameplay constraint](../../../OblivionRemastered/plans/104_after_review.md).

## Functional run

- Smoke and controls passed. Desktop shortcut, Play, UE4SS 4.0.0 30afe5ff, Continue and confirmation via live widgets. Restored disposable cham131. KOMP Test by the sewer gate. No travel or equipment change in the main grille series. Front camera at (67272.09, −118835.97, 480.34) cm, yaw 93°, pitch 0°, horizontal FOV 64°. Face, clothes, light and grille held with VFreezeInMenuSubsystem. SetGamePaused alone did not hold. Output 3840 × 2160, DLSS enabled, ScreenPercentage 58, dynamic resolution off. DefaultFeature.AutoExposure 0. No direct readback of per-frame exposure. Small variations persist even in matched controls.
- Main matrix passed as an experiment. Strength 100 through ability 0001EEF4. Nine marked meshes, one active overlay. Change one scalar at a time, wait 650 ms and check again after recording. Reacquire on each request. Set each series back to 0.45, 1.035, 1. Repeat endpoints. Compare base, back, empty (actor hidden), visible and bare (only the overlay removed on the same frozen pose). Off is actual ability removal, with a small head shift after unfreezing. Extras x00 through x11 cross SpellStrength 0 and 1 with MaxRefraction 1 and 1.1. Frozen controls matched across 65 captures including bare. Off is the 66th. The later 50 run is separate and has different lighting and equipment.
- The item tests used yaw −45° and FOV 80 at the lake. Earlier captures with an idle camera were discarded. Baseline, 50 (single-effect 00066C40), 100 and removal were observed with the bow and sword. The sword hand was visible. The bow hand was outside the frame. The first-person tests used individual lossless frames with state before and after, plus clips bowbase.mp4 and swordbase.mp4. Three one-second samples from each and base.mp4 were inspected. No combat. [Remote fix and limits](../../bugs/178_DONE_komp_remote_pose.md).
- Recovery passed. The scalar and dither probes were reverted, the final player value and marked overlay count returned to zero, materials returned, and the original appearance was checked in recovered_1.webp. The item component Form could still name Chameleon after the original material had returned. No claim that every internal field was cleared. Quit acknowledged, process gone. The wrapper did not record the numeric game exit code. The receipt eb2ddcc79df0 and all 771 digests passed komp040_main131.py. All 58 saved and configuration hashes matched after restoring the two temporary save files. The deployed development remote now matches the tested repository file. Temporary probe.lua is absent from the game.

## Measurements and interpretation

On the frozen grille shots, metrics.py averages three RGB frames then compares to bare. Mean absolute differences use 8-bit channel units. The shirt rectangle is [1760,2050) × [570,816), face [1860,1960) × [261,403), hair [1780,1840) × [305,431). No scalar below is a percentage of transparency.

| Probe | Observation | Limit |
|---|---|---|
| SpellStrength 0, 0.25, 0.45, 0.5, 0.75, 1 | Shirt difference to bare 26.05, 18.51, 14.59, 13.14, 8.11, 7.02. Face 41.78 to 4.83, hair 27.89 to 5.17. Larger values reduce coloured fringes and smearing. | Original material still underneath. No continuous grille line identified through face, hair or cloth. |
| MaxRefraction 1, 1.035, 1.1 | Shirt difference 14.32, 14.26, 14.45. No repeatable displacement isolated. Changing only this scalar on the native sword at 50 gave mean RGB changes 5.37 and 5.74 for 1 → 2.532325 → 1. Same-setting endpoints differed by 5.95 in [2760,3078) × [640,1110). | Does not establish that the shader ignores it in all contexts. |
| Blend Value 0, 0.25, 0.5, 0.75, 1 | Mean shirt channel level 197, 198, 172, 129, 99. Low settings whiten the model, remove colour and obscure the cloth. | No clean background reveal. |
| Mesh dither enabled, scale 0 through 1 | At 1, grille detail appears with conspicuous dots. Mean absolute horizontal difference on the shirt rose from 7.65 (d0) to 17.05 (d100). Even 0.9999 gave 7.70. | Rejected. No smooth opacity curve established. |

Cross-check: at MaxRefraction 1, moving SpellStrength from 0 to 1 reduced the shirt difference from 25.63 to 8.01. At 1.1 the same change reduced it from 25.94 to 7.00. The direction held in both pairs.

## Separate rendering paths

The player keeps original materials and uses an overlay. In the installed reconcile.lua the holder branch bypasses player_chameleon. Both held actors replace their base material with the effect. At 50 the hero read 0.725 / 1.0175 / 1, the item 0.495 / 2.532325 / 1 in the paired trials. A later bow sample read 1.791149 for the middle value. At 100 the player read 0.45 / 1.035 / 1, the native held item 0.99 / 1.06465 / 1. Visible flags were true while texture was nearly absent. At 50 the sword outline and distorted background were visible. No evidence of exactly zero opacity at 100.

The temporary matched trials restored the item surface and shared the pawn overlay. SpellStrength 0.925 at 50 and 0.85 at 100 kept the grain of the wood and the metal visible. These settings are experimental. A faint transmitted background without dots remains unresolved. Test a separate smooth material treatment before acceptance. Keep the underlying magnitude intact. NPC detection, timed expiry, transitions on the matched implementation and performance A/B remain open. No shipping shader code, polling or game-thread cost added by this experiment.

Hygiene: two conversion workers met at d88_2. The second completed the image. The independent metrics pass decoded all 204 WebP files and matched their original RGB SHA-256 digests, including d88_2. Eleven early JPEG previews converted with zero pixel differences. The local gallery passed Chrome at widths 390 and 1440, with 23 decoded images, zoom and 32 existing file links. Local reproduction tools are under .work/komp112/chameleon79. The archived run.py and start.ps1 include a spent process handle and snapshot directory. Do not replay without a new guard and fresh process checks.
