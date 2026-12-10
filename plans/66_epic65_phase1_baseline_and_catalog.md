# Plan 66 — Epic 65 phase 1: baseline, candidate catalog and delivery feasibility

> **Created:** 2026-12-10 · KUMM agent.
> **Parent:** [Plan 65](65_EPIC_krinik_oblivion_mod_pack.md), phase 1.
> **Status:** Source catalog and Russian research report prepared 2026-12-10. Baseline admission, exact distribution paths and the clean-copy functional run remain open.
> **Outbound:** Baseline and candidate cards for Nikolai, fixtures and test evidence for the launcher phases.

## Goal vector

The existing hand-built game mixes the corrected vanilla base, translations, gameplay mods and experiments. Recover a reproducible minimum recipe and give Nikolai enough evidence to decide each candidate. Establish how the approved files can be delivered before the launcher design depends on it.

## Acceptance criteria

1. A catalog reconciles the original 2025 inventory, the December snapshot and all entries in [idea 28](../ideas/28_oblivion_krinik_additional_mod_candidates.md). Each source record maps to exactly one candidate or an explained withdrawal/duplicate. The catalog gives the source, tested version and observed install status separately from the owner decision.
2. The baseline dossier records a game build, edition, exact archives and digests, dependencies, file destinations, official load order and activation rules. For each required baseline candidate, a decision card gives its purpose, upstream file and version, dependencies, affected files/records, overlap, save impact, estimated integration work, localization, distribution rights and the decision with provenance.
3. On an isolated copy of the supported build, the baseline recipe reaches control, saves, restarts and loads its save. A repeat run yields the same managed file hashes and plugin order. The report names diagnostics from every required loader, cases and test copy. Compare performance with the prior recorded benchmark or run two stock and two baseline passes on the same route and settings.
4. The distribution table names each file's source, what may be redistributed or modified, evidence, and proposed acquisition path. A test with substitute LFS bytes measures anonymous retrieval, chunk download/resume, reassembly and complete SHA-256 verification. Record the observed limits, expected quota per player and any unsolved permissions or delivery blockers.
5. Before phase closure, verify the reconciliation, decision evidence, clean-copy run and delivery report. Explicitly document any verification blocked by access or a pending owner decision.

## Work

`[OWNER]` 2026-12-10 16:24 +03:00: «нужно будет провести исследовательскую работу по тому, какие моды у криника были раньше, какие он просит сейчас, как их совместить, и какие моды ещё популярные из нексуса просятся в сборку криника» · «принести это отчетом кринику на согласование».

`[OWNER]` 2026-12-10 16:47 +03:00: «пореж на отдельные интнрвью вопросами. мне гдето нравятся твои предложения мержа, где-то нужно уточнять. когда есть конфликты, изучай, что приносят разные моды, какой тебе нравится больше и почему, чтобы мне было понятно межу чем я выбираю».

- [x] Present separate KOMP interviews for the product decisions found in the report. The batch was opened 2026-12-10 16:59 +03:00 and the voice call played. [Verification](../testcases/reports/2026-12-10_komp_interview_handoff.md). Apply the answers to the named target documents as they arrive.

- [x] **Bring the full-pack report for owner review.** [Russian report](../reports/komp_mod_research_2026_12_10_ru.md) compares historical use, all 49 current owner requests and December evidence by Nexus ID. It gives eight conflict groups and 17 additional candidates, including five from the 5 December download ranking. The contour opened it in the feedback view on 2026-12-10 16:36 +03:00. The proposed sequence awaits remarks. The eventual inclusion decision still belongs to each mod.

- [x] **Reconcile the baseline and catalog.** Phase 1 anchor: «Восстановить проверяемую базу, свести источники в каталог кандидатов и проверить ограничения распространения.» Compared the [catalog sources](../games/OblivionRemastered/PACK_CANDIDATES.md), including exact archive selections from `_update.log`. **Observed:** 179 unique Nexus rows, all 49 owner suggestions, 85 December component observations, and three unresolved historical notes with reasons. The [report](../reports/komp_mod_research_2026_12_10_ru.md) names the unresolved technical decisions giving priority to exact variants.
- [ ] **Prepare mod decisions in reviewable batches.** Epic decision anchor: «Николай обсуждает и решает, брать ли каждый мод, включая компоненты базы, уже установленные моды и наши собственные.» Start with the minimal baseline cards and capture one explicit decision per candidate. Bring each uncertain choice with a concrete gameplay example or technical report as appropriate. Record previously explicit decisions with the source and confirmed scope. **Check:** the releasable manifest contains only approved entries. Leave pending candidates in the catalog.
- [ ] **Recover a clean-copy recipe.** Phase 1 anchor: «Восстановить проверяемую базу». Inspect each archive and installed file and write `games/OblivionRemastered/PACK_BASELINE.md`. Document which game build was measured, detection signals, edition differences, plugin ordering, file ownership and what to back up. Run on a separate clean copy, with separate launcher, save and config state. **Check:** launch and control, save and load after restart, loader logs, managed inventory and hashes from two applications. Record the actual format of the game-version identifier.
- [ ] **Prove the distribution route.** Phase 1 anchor: «проверить ограничения распространения». Inspect author permissions for baseline files, Segnetofaza text and both voice candidates. Use local substitute data for the LFS reproduction until a hosted fixture has an agreed budget and location. Measure expected transfers and free space, and compare the prior voice failure with a focused dialogue test. Write `games/OblivionRemastered/PACK_DISTRIBUTION.md`. **Check:** permissions and limitations have sources, a fixture exposes a corrupt part, and the complete archive can be verified before touching the game.
- [ ] **Leave test inputs and judge the close.** Phase 1 gate anchor: «Утверждённая часть базы подтверждена наблюдением на стенде.» Write `testcases/TC_oblivion_fixed_baseline.md` before the run and record the result in `testcases/reports/`. Re-run observations and check artifact paths. **Check:** the case file and report are enough to repeat the run. Open the KUIPS phase plan after phase 1 passes.

## KOMP interviews

Fourteen questions in ten topic documents. Each has a player scenario, distinct candidate outcomes and the agent's recommendation. Most answers set the first comparison or desired behavior. Observed compatibility plus a per-mod inclusion decision still precedes delivery. Where the source only shows a shared record, compare the affected fields before proposing a winner.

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
| First new gameplay scenario | [Living Cyrodiil](../interviews/interview_052_komp_living_world.md) |

Keep the requested E confirmation binding, Loud Nirnroot ×4 and Lumen color correction as explicit test inputs. December's camera is the comparison baseline. Use the source and archive checks for isolated candidates that do not yet present a product choice. The report's remaining candidates are still eligible for separate admission discussions after their dependencies and effects are verified.

## Risks

| Risk | Observable mitigation |
|---|---|
| Old manual installation obscures what belongs to the base | Three-source file reconciliation and two clean-copy applications. Treat the December install as evidence. |
| Existing approval records are ambiguous | Preserve the precise scope and status of each candidate. Use a decision card where an inclusion decision is still needed. |
| A loader or patch depends on the exact build or edition | Record script extender and Deluxe constraints in the baseline matrix. Reject unsupported variants before a write. |
| Audio distribution rights or LFS cost prevent the intended installer experience | Keep file rights and LFS feasibility as separate evidence fields. Bring the supported options and blockers to Nikolai. |
| Local tool output contains personal paths or is mistaken for a release artifact | Preserve raw evidence locally and scan any outward material against a public allowlist. |
