# Plan 66 — Epic 65 phase 1: baseline, candidate catalog and delivery feasibility

> **Created:** 2026-12-10 · KUMM agent.
> **Parent:** [Plan 65](65_EPIC_krinik_oblivion_mod_pack.md), phase 1.
> **Status:** All fourteen owner answers received and propagated 2026-12-10. Visual and feature comparisons, baseline admission and the clean-copy run remain open.
> **Outbound:** Baseline and candidate cards for Nikolai, fixtures and test evidence for the launcher phases.

## Goal vector

The existing hand-built game mixes the corrected vanilla base, translations, gameplay mods and experiments. Recover a reproducible minimum recipe and give Nikolai enough evidence to decide each candidate. Establish how the approved files can be delivered before the launcher design depends on it.

## Acceptance criteria

1. A catalog reconciles the original 2025 inventory, the December snapshot and all entries in [idea 28](../ideas/oblivion/28_oblivion_krinik_additional_mod_candidates.md). Each source record maps to exactly one candidate or an explained withdrawal/duplicate. The catalog gives the source, tested version and observed install status separately from the owner decision.
2. The baseline dossier records a game build, edition, exact archives and digests, dependencies, file destinations, official load order and activation rules. For each required baseline candidate, a decision card gives its purpose, upstream file and version, dependencies, affected files/records, overlap, save impact, estimated integration work, localization, distribution rights and the decision with provenance.
3. On an isolated copy of the supported build, the baseline recipe reaches control, saves, restarts and loads its save. A repeat run yields the same managed file hashes and plugin order. The report names diagnostics from every required loader, cases and test copy. Compare performance with the prior recorded benchmark or run two stock and two baseline passes on the same route and settings.
4. The distribution table names each file's source, the applicable permissions and a proposed acquisition path. For the first Russian text profile, prove that game voices stay intact during installation and removal. For the later voice update, confirm the applicable rights and measure any large-file delivery with substitute data before using real voice archives.
5. Before phase closure, verify the reconciliation, decision evidence, clean-copy run and delivery report. Explicitly document any verification blocked by access or a pending owner decision.

## Work

`[OWNER]` 2026-12-10 16:24 +03:00: «нужно будет провести исследовательскую работу по тому, какие моды у криника были раньше, какие он просит сейчас, как их совместить, и какие моды ещё популярные из нексуса просятся в сборку криника» · «принести это отчетом кринику на согласование».

`[OWNER]` 2026-12-10 16:47 +03:00: «пореж на отдельные интнрвью вопросами. мне гдето нравятся твои предложения мержа, где-то нужно уточнять. когда есть конфликты, изучай, что приносят разные моды, какой тебе нравится больше и почему, чтобы мне было понятно межу чем я выбираю».

- [x] Present separate KOMP interviews for the product decisions found in the report. The batch was opened 2026-12-10 16:59 +03:00 and the voice call played. [Verification](../testcases/reports/2026-12-10_komp_interview_handoff.md). Apply the answers to the named target documents as they arrive.

- [x] **Bring the full-pack report for owner review.** [Russian report](../reports/komp_mod_research_2026_12_10_ru.md) compares historical use, all 49 current owner requests and December evidence by Nexus ID. It gives eight conflict groups and 17 additional candidates, including five from the 5 December download ranking. The contour opened it in the feedback view on 2026-12-10 16:36 +03:00. The proposed sequence awaits remarks. The eventual inclusion decision still belongs to each mod.

- [x] **Reconcile the baseline and catalog.** Phase 1 anchor: «Восстановить проверяемую базу, свести источники в каталог кандидатов и проверить ограничения распространения.» Compared the [catalog sources](../games/OblivionRemastered/PACK_CANDIDATES.md), including exact archive selections from `_update.log`. **Observed:** 179 unique Nexus rows, all 49 owner suggestions, 85 December component observations, and three unresolved historical notes with reasons. The [report](../reports/komp_mod_research_2026_12_10_ru.md) names the unresolved technical decisions giving priority to exact variants.
- [ ] **Prepare mod decisions in reviewable batches.** Epic decision anchor: «Николай обсуждает и решает, брать ли каждый мод, включая компоненты базы, уже установленные моды и наши собственные.» Start with the minimal baseline cards and capture one explicit decision per candidate. Bring each uncertain choice with a concrete gameplay example or technical report as appropriate. Record previously explicit decisions with the source and confirmed scope. **Check:** the releasable manifest contains only approved entries. Leave pending candidates in the catalog.
- [ ] **Recover a clean-copy recipe.** Phase 1 anchor: «Восстановить проверяемую базу». Inspect each archive and installed file and write `games/OblivionRemastered/PACK_BASELINE.md`. Document which game build was measured, detection signals, edition differences, plugin ordering, file ownership and what to back up. Run on a separate clean copy, with separate launcher, save and config state. **Check:** launch and control, save and load after restart, loader logs, managed inventory and hashes from two applications. Record the actual format of the game-version identifier.
- [ ] **Prove distribution of the baseline and Russian text.** Phase 1 anchor: «проверить ограничения распространения». Confirm author terms and allowed acquisition paths for the relevant baseline and Segnetofaza files in [PACK_DISTRIBUTION.md](../games/OblivionRemastered/PACK_DISTRIBUTION.md). Interview #043, Q1 puts the first Russian release ahead of voice work. Treat rights, dialogue verification and LFS measurement as gates of the later voice update.
- [ ] **Leave test inputs and judge the close.** Phase 1 gate anchor: «Утверждённая часть базы подтверждена наблюдением на стенде.» Write `testcases/TC_oblivion_fixed_baseline.md` before the run and record the result in `testcases/reports/`. Re-run observations and check artifact paths. **Check:** the case file and report are enough to repeat the run. Open the KUIPS phase plan after phase 1 passes.

## KOMP interviews

The contour recorded fourteen answers in ten documents. Original receipts and wording are preserved in local commit `af8d23f3`. The [catalog decisions](../games/OblivionRemastered/PACK_CANDIDATES.md#applied-owner-decisions-and-outstanding-comparisons) drive technical work. The text-first Russian release is defined separately in the [baseline](../games/OblivionRemastered/PACK_BASELINE.md). Tested compatibility and per-mod inclusion decisions still precede delivery.

| Decision | Interview |
|---|---|
| Release order for Russian text and verified voices | [NPC and voices](../interviews/interview_043_komp_npc_voices.md) |
| When new landmarks become visible | [Discovering map markers](../interviews/interview_044_komp_map_discovery.md) |
| Which Russian map to compare first | [Map artwork](../interviews/interview_045_komp_map_art.md) |
| Which loot model and quest reward rule | [Loot and rewards](../interviews/interview_046_komp_loot_and_rewards.md) |
| First lighting preset and scope of roadside and city lighting | [Lighting and color](../interviews/interview_047_komp_lighting_and_color.md) |
| Numbers on resource bars and long-list menu navigation | [HUD and menus](../interviews/interview_048_komp_hud_and_menus.md) |
| Sprint comparison and length of day | [Movement and time](../interviews/interview_049_komp_motion_and_time.md) |
| First face texture comparison | [Face textures](../interviews/interview_050_komp_face_textures.md) |
| Whether Chameleon keeps a visual cue | [Invisibility and Chameleon](../interviews/interview_051_komp_invisibility_and_chameleon.md) |
| Direct comparison of living-world mods and what each adds | [Living Cyrodiil](../interviews/interview_052_komp_living_world.md) |

Keep the requested E confirmation binding, Loud Nirnroot ×4 and Lumen color correction as explicit test inputs. December's camera is the comparison baseline. Use the source and archive checks for isolated candidates that do not yet present a product choice. The report's remaining candidates are still eligible for separate admission discussions after their dependencies and effects are verified.

For the follow-up from interview #052, Q1, use direct descriptions and visual evidence on a reading page. For each mod, name what it adds, the relevant overlap, and which variant is worth testing first with a reason. Keep the executable checks in test documents. The owner wrote that the previous Situation/Action/Result/Check format made the choices unclear.

## First engineering passes after the answers

- **Lighting.** Inspect the locally retained Shadows and Lumen scripts before combining them. Shadows applies a fixed skylight multiplier `0.7`, periodic CVar writes, and properties on new fog components. Lumen has several skylight levels, per-volume color and white balance, and a hotkey that writes fog and eye-adaptation CVars. Both also write `LumenSkylightLeaking` and its override flag on post-process objects. The first proposed separation is one write path for Lumen color and exposure controls and one for Shadows fog. Pick one owner for each shared CVar and object field. Use load or settings events to apply the selected values. Compare day, night and indoor transitions and test increased radii for each supported light-source class. [Shadows](https://www.nexusmods.com/oblivionremastered/mods/1962?BH=0) · [Lumen](https://www.nexusmods.com/oblivionremastered/mods/1129)
- **Resource HUD and Mainspring.** The retained Mainspring 0.6.0 and Resource HUD 1.0.1 player archives contain runtime DLLs and readmes. Their public listings identify MIT terms for original code and show a distinct Mainspring SDK. Obtain reproducible sources or choose a source-based replacement approach before modifying game compatibility. Define supported build evidence for both components and verify the feature against more than one supported build when independent installs are available. [Mainspring](https://www.nexusmods.com/oblivionremastered/mods/5799?tab=description) · [Resource HUD](https://www.nexusmods.com/oblivionremastered/mods/5804)

- **Face comparisons.** `[OWNER]` 2026-12-10 17:44 +03:00: «сравнения лиц - ставь разные моды, запускай, снимай скриншоты разных расс, разных плов, возрастов, верстай хтмл сравнения». Use installed game captures only for the final comparison. Use the same race, body, age, preset, camera and environment across the stock control and individual mods. Record exact mod archives, file selection and observed gaps. The [first baseline cases](../testcases/TC_oblivion_fixed_baseline.md) remain separate from this visual comparison.

`[OWNER]` 2026-12-10 17:55–17:56 +03:00: «не нужно делать отдельный профиль» · «работаем в моем профиле основном» · «я все равно новую игру не начинал неа прохождение» · «и начинать не буду, пока мы сборку не создадим» · «я буду играть в то, что мы разрабатываем» · «поэтому сноси твой профиль нахуй» · «и работай в основном». Use the owner's main Windows account for the game tests. Keep test saves identifiable and preserve the original installation while cycling comparison textures.

## Skin and face compatibility patch

`[OWNER]` 2026-12-10 18:39 +03:00: «берем из **Realistic High Quality Skin 1.0**   только тело» · «из **Young Textures Revamped 1.4**    делем все лица».

`[OWNER]` 2026-12-10 18:44 +03:00: «входить в редактор пока не буду, чтобы ускорить работу. Видишь, мы без этого порешали, что брать» · «текстом обсуждая в чате, когда ты ясно мне поясняешь, что приносят и где конфликт».

`[OWNER]` 2026-12-10 18:50 +03:00: «я проверять буду крупными срезами» · «пока наполняем сборку модами».

Use the entire pinned Young 1.4 archive for supported faces. Generate the body-only patch from the pinned Realistic 1.0 input. Verify the humanoid skin references, package inventory and hashes. The rebuilt container shall omit Realistic's cheek and forehead packages. Test installation and mount behavior through game startup. The character creator and the comparative screenshot matrix are deferred. Wrye Bash 315's Bashed Patch remains the path for `.esp` record reconciliation.

Current focus is adding agreed mods to the build. Accumulate coherent groups for the owner's in-game review. Continue the agent's installation and compatibility checks as each mod enters the build.

`[OWNER]` 2026-12-10 18:51 +03:00: «я там очень много модов тебе накидывал. Давай ставить то, что не конфликтное, что поставил и пошел дальше». Start with the requested candidates in [idea 28](../ideas/oblivion/28_oblivion_krinik_additional_mod_candidates.md). Check the actual archive against the installed files, active plugin records and runtime dependencies. Add the clear cases in a batch and discuss concrete conflicts when they affect the choice.

`[OWNER]` 2026-12-10 18:52 +03:00: «тоже берем в сборку» · [High Quality Underwear and Color Options](https://www.nexusmods.com/oblivionremastered/mods/1433). Check the main replacement against the selected body and face textures.

`[OWNER]` 2026-12-10 18:57 +03:00: «берём в сборку» · [Staffed - Staves and Weapons Charge Increased](https://www.nexusmods.com/oblivionremastered/mods/256) «x2». Check Staffed x2 and Enchanted x2 separately and against the active plugin stack. Preserve the active patch's other weapon fields where a shared record needs reconciliation.

`[OWNER]` 2026-12-10 19:38 +03:00 confirmed the implementation: double the charge from the effective current record and preserve its other fields. Use the x2 source plugins as coverage. Install the generated compatibility plugin after the active patch stack.

Batch 7 admits the six checked resource-only mods (1433, 5850, 108, 673, 1206 and 2570) and the agreed Timescale 10 plugin (258). Confirm the exact installed bytes and an unchanged pre-existing load order with the new plugin directly before Bashed Patch. Launch to the main menu and read back the active plugin and opened containers. Keep record overlaps for the next reconciliation pass.

`[OWNER]` 2026-12-10 18:59 +03:00: «выглядит красиво, хочется взять, но нужно понимать, с чем он будет конфликтовать» · [Ultra Plus](https://www.nexusmods.com/oblivionremastered/mods/27). Inspect the 3.2.3 loaders, settings, presets and current build overlaps before an inclusion decision.

`[OWNER]` 2026-12-10 19:03 +03:00: «берем в сборку» · [No Hit Marker](https://www.nexusmods.com/oblivionremastered/mods/18?tab=description). Check the packaged widget against Better HUD and Better Reticle.

`[OWNER]` 2026-12-10 19:04 +03:00: «берем в сборку» · [Fix Persistent Character Glow](https://www.nexusmods.com/oblivionremastered/mods/3987). Keep the existing installation and verify it through BPModLoader at startup.

`[OWNER]` 2026-12-10 19:05 +03:00: «крупный мод, может быть конфликтным, но мне кажется что он был в моей старой сборке» · [Enhanced Goblin Wars](https://www.nexusmods.com/oblivionremastered/mods/2973). The old play notes list the mod as played. Inspect the retained Frequent 1.0.0 archive and its overlaps before placement.

`[OWNER]` 2026-12-10 19:07 +03:00: «берем в сборку» · [Slow Motion Shortcut Wheel](https://www.nexusmods.com/oblivionremastered/mods/1201) · «и похожий мод который замедляет мир при убийстве врага». The matching historical choice is [Kill Slow Motion](https://www.nexusmods.com/oblivionremastered/mods/3354), two-second file 11496. Both scripts set global time dilation to 0.1 and later set it to 1.0 independently. KillSlowMotion also searches for a controller in a blocking loop during startup. The pair needs coordinated slowdown ownership and delayed controller initialization before admission.

`[OWNER]` 2026-12-10 19:08 +03:00: «можем взять? с текстурами не будет конфликтовать?» · [No More Milk Drinkers](https://www.nexusmods.com/oblivionremastered/mods/604). Inspect all-in-one 0.1.9.e, file 4848, against the active skin, face, underwear and eye packages. Check material references as well as replaced paths.

## Progression above 100 and texture intake

`[OWNER]` 2026-12-10 19:13–19:14 +03:00: selected [Magic Skill Leveling Fixed](https://www.nexusmods.com/oblivionremastered/mods/3965), [Skill Leveling XP Curvature Increased](https://www.nexusmods.com/oblivionremastered/mods/1414) and [Skill Scaling Uncapper](https://www.nexusmods.com/oblivionremastered/mods/1846). «в целом, у нас нет капа на уровень, атрибуты, сккилы» · «нужно, чтобы это все работало и выше 100» · «и чтобы кривые прокачки были более медленными, и не читерскими, как у магии - в ваниле она ускорялась на высоких уровнях».

The test build shall continue normal character leveling past 100. Skills and attributes shall continue gaining effective points across 100, preserve growth through save and reload, and retain the formula effects supported by the selected uncappers. For the same spell, class and Luck, compare the gain as a fraction of the next rank around 99, 100 and 110. Higher ranks shall require at least as many repetitions across those samples. Compare fixed-condition weapon damage and spell cost at 100 and 110. Reproduce the level-up transition from 100 to 101 as its own test. Installed mods and a startup smoke establish readiness for these checks.

The candidate configuration pairs SLXPCI 4.0.0 ESP (file 14384) with Magic Skill Leveling Fixed 1.2.0 plus its official Uncapper-enabled configuration (15564, 15565). The existing skill and attribute growth mods and native scaling plugins stay active. The two new ESPs share zero record overrides with the active stack. The curve ESP sets `fSkillUseExp` to 1.7 and `fSkillUseFactor` to 0.33. The magic config uses the uncapped effective skill above 100 when computing the experience correction.

`[OWNER]` 2026-12-10 19:16 +03:00: «берем качественные текстуры в сборку» · [Iron](https://www.nexusmods.com/oblivionremastered/mods/3233), [Imperial body](https://www.nexusmods.com/oblivionremastered/mods/1614), [Khajiits](https://www.nexusmods.com/oblivionremastered/mods/3904), [leather armor](https://www.nexusmods.com/oblivionremastered/mods/4567) and [ebony armor](https://www.nexusmods.com/oblivionremastered/mods/3395). Check the main quality files against current assets and against No More Milk Drinkers as a candidate. If the proposed packs replace the same texture, identify the winning source before combining them.

`[OWNER]` 2026-12-10 19:17 +03:00: «берем в сборку» · [Improved Graveyard](https://www.nexusmods.com/oblivionremastered/mods/524). Check the Waterfront cell and Tamriel worldspace fields against active city, lighting and map mods.

`[OWNER]` 2026-12-10 19:19 +03:00: «берем в сборку» · [Climates Revised](https://www.nexusmods.com/oblivionremastered/mods/791). Start with the played 1.0.3 variant and check weather and climate records against the active stack.

`[OWNER]` 2026-12-10 19:21 +03:00: «берем в сборку, но нужно будет выбрать текстуры и показать мне сравнение. Я склоняюсь к высокому качесству, или максимальному.» · [Unchained Textures](https://www.nexusmods.com/oblivionremastered/mods/2189) · «если будут конфликты текстур - вырываем их - показываем мне сравнение».

Compare the high and maximum quality variants on the same game surfaces and conditions. When two mods replace the same texture, extract both versions for a side-by-side comparison and identify the affected object. Keep original downloads intact and resolve each common asset path in the generated build after the owner's selection. Compare the pack's armor, clothing and other matching categories against the selected individual HD replacers.

`[OWNER]` 2026-12-10 19:39 +03:00: use the [Younger Dunmer Lady](https://www.nexusmods.com/oblivionremastered/mods/673) mesh with the selected Young textures. For texture assets that need a higher-resolution variant, «если текстуры нужно будет апскейлить самим - будем апскейлить сами».

`[OWNER]` 2026-12-10 19:38–19:42 +03:00: assess [Less Bulky Fur Armor](https://www.nexusmods.com/oblivionremastered/mods/2520) with HD textures. Include [Physical Material Swapper](https://www.nexusmods.com/oblivionremastered/mods/4991) and [Wider Single Beds](https://www.nexusmods.com/oblivionremastered/mods/4518) after verifying their mesh, material and texture overlaps.

`[OWNER]` 2026-12-10 19:43–19:45 +03:00: «в папке идей делай отдельную папку для обливиона» · «по каждому моду нужно писать свой файл, хоть коротенький, но свой, там писать знания, с чем может конфликтовать, как совместить, какие работы итребуются, какие баги и атк далее». Maintain an individual file for each proposed mod under `ideas/oblivion/`.

## Debug harness and face handoff

`[OWNER]` 2026-12-10 18:03–18:04 +03:00: «если ты вступительный ролик не будешь пропускать, мы тут за 100 оет не управимся» · «во вторых, будет здорово, если для отладки ты сможешь быстро открывать игровые сцены, вызввать методы» · «пусть строть как для конана строили».

1. Reuse the current Conan remote's player-path discipline and inspect the existing Oblivion benchmark bridge at `.work/perffix_bench_2.0.0/mods/ue4ss/OblvBench/Scripts/bench.lua` for `obv` and `aim`. The benchmark also accesses saves, so take only the scene and method capabilities appropriate to developer testing. Build the first fast path back to the character creator. If testing uses an intro-file shortcut, before changing it preserve `Content/Movies/Modern/Intro_21_9.bk2` with its exact hash and restore it after the comparison.
2. Obtain the machine lock, run from the owner's primary profile, and start the existing partial build with `.work/komp_catalog/face_window.ps1 Launch`. It reached the native editor at 3840 × 2160. The game is currently closed. Confirm the face editor and age endpoints before running `Matrix -Variant control`. Keep its existing paks intact. The calibrated `Matrix` action was blocked at the context handoff and still needs an observed run.
3. Use `.work/komp_catalog/face_variant.ps1 <control|realistic|young|smooth>` with the game closed. It changes only `Paks/~mods/KOMP_FACE_CASE`. `control` ran and found zero files. The three switching arms are untested. Exact staged archive inputs and asset-only overlap scan are in the [partial report](../testcases/reports/2026-12-10_komp_face_comparison_partial.md).
4. Finish the [actual capture matrix](../testcases/TC_oblivion_face_mod_comparison.md). Build the page with `python .work/komp_catalog/face_review_build.py --crop 58 15 36 66` after checking the exact framing. The renderer passed fixture tests. It has not rendered the real comparison. The only named comparison frame is initial calibration `control_imperial_1_old.webp`, which must be replaced with a confirmed endpoint. Open the finished page and signal the owner by voice.

The other [comparison reading page](../reports/komp_comparisons_after_answers_ru.md) embeds the author maps and separate face references, the detailed loot matrix and the overview of living-world mods. It was rendered offline and read back with seven images and two tables. The requested real face matrix is a separate deliverable.

## Risks

| Risk | Observable mitigation |
|---|---|
| Old manual installation obscures what belongs to the base | Three-source file reconciliation and two clean-copy applications. Treat the December install as evidence. |
| Existing approval records are ambiguous | Preserve the precise scope and status of each candidate. Use a decision card where an inclusion decision is still needed. |
| A loader or patch depends on the exact build or edition | Record script extender and Deluxe constraints in the baseline matrix. Reject unsupported variants before a write. |
| Audio distribution rights or LFS cost prevent the intended installer experience | Keep file rights and LFS feasibility as separate evidence fields. Bring the supported options and blockers to Nikolai. |
| Local tool output contains personal paths or is mistaken for a release artifact | Preserve raw evidence locally and scan any outward material against a public allowlist. |
