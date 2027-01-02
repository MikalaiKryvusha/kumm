# KUMM — MASTER PLAN

> The roadmap: how we get from the project's **current state** to the vision in `GOAL.md`. A high-level,
> stepwise decomposition — phases and milestones, not day-to-day tasks (those live in `plans/`). Derived
> from `GOAL.md` by the agent at deploy and refreshed with `/revision` as the goal or the state changes.
>
> This is a **living reference**, not a task — never DONE-tagged.

---

## Vision (one line)

One command assembles, updates and repairs a modded game build — for any game, on a free Nexus account.

## What matters now

**30 December 2026 · Game verification.** [Epic 88](plans/88_EPIC_game_automation.md) supports the current KOMP release. Measure the slow steps, build reusable game and visual checks, then validate them on protected player paths before retiring slower procedures. Use two isolated clients for eligible logic checks and one normal client for performance. [Owner decision](PROJECT_HISTORY.md#30-december-2026--game-automation-by-response).

**Main KOMP phase.** KOMP 0.6.0 is public since [2 January 2027](testcases/reports/2027-01-02_release060.md). Reports of players on it come first, then 0.7.0 by the middle of January 2027, [his word](PROJECT_HISTORY.md#answers-076), [epic 190](../OblivionRemastered/plans/190_EPIC_komp070.md): the bugs, nine skills above 100, hearing and Maslenitsa. The installed build is one acceptance step. Track the release checklist and actual player risks together. Allocate independent work on both editions, the installer, language support and release materials. Use automation where it shortens the remaining work. KRINIK decides publication.

Krinik Oblivion Mod Pack is the flagship. Launcher and pack versions are independent. See [current state and release evidence](STATUS.md). **Pack 0.6.0 is public since 2 January 2027, 0.5.0 since 27 December 2026 and launcher 0.6.0 since 26 December,** [plan 182](../OblivionRemastered/plans/182_komp047.md). Fixed Vanilla and Full go in step since [pack 0.4.4](bugs/279_DONE_komp_fixed_ru_voices.md).

What comes behind it stands in [plan 189](../OblivionRemastered/plans/189_EPIC_next_versions.md): 0.6.0 with the thirteen approved mods of nature, towns and houses and with the repairs that were to be 0.5.1, one version by his word of 27 December 2026 19:07. The generator and the quality of things were meant for 0.7.0 and go on beside it since [2 January 2027](PROJECT_HISTORY.md#plan-070). [OWNER] 27 December 2026 15:16 Minsk, [interview 071](interviews/interview_071_komp_next_steps.md) · «Генератор и качество переезжают дальше, на 0.7.0. 0.6.0 посвящаем наполнению игры согласованными модами».

- [KRINIK's priorities](GOAL.md#who-komp-is-for) govern the queue. For 0.6.0, integrate the approved additions and verify them in the game he plays.
- [Epic 176](../OblivionRemastered/plans/176_EPIC_skills_without_end.md): every skill grows by one law without an end, one skill in a version. Sneak and Alchemy are public, [plan 185](../OblivionRemastered/plans/185_epic176_alchemy.md), the bow and the cold weapons are next, his word of 27 December 2026 15:16. Each mechanic is talked over with him before any code, his words of 24 December 2026 17:43 and 17:48 stand there.
- [The epic of the generator](../OblivionRemastered/plans/139_EPIC_komp050.md) with [creatures and people](../OblivionRemastered/plans/140_epic139_phase1_birth.md) and [the quality of things](ideas/oblivion/37_item_level_and_quality.md). [OWNER] 25 December 2026 14:54 Minsk · «давай это будет версия 0.5.0, а то, что мы делали - генератор NPC, качетсво предметов, переносится дальше». It goes on beside 0.7.0 and has no version since 2 January 2027. Separate versioned evidence for inputs, generated objects and live behavior.
- [Wild life among itself](ideas/oblivion/46_wild_life_among_itself.md), a mod of our own, ordered on [31 December 2026](PROJECT_HISTORY.md#wild-life-mod) for a version after 0.6.0.
- [The backlog of his wishes](ideas/oblivion/48_wishes_from_his_words.md), [his word of 1 January 2027](PROJECT_HISTORY.md#wishes-as-backlog): bring him one of them now and then and ask whether to do it.
- [The audit of every mod of the pack](../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3, beside the others.

[Epic 65](plans/65_EPIC_krinik_oblivion_mod_pack.md) builds a standalone public pack and launcher
from the corrected Oblivion Remastered vanilla baseline, using the Conan work as a reference. There are two pack profiles and EN/RU installation choices.
The [original baseline and catalogue plan](plans/66_epic65_phase1_baseline_and_catalog.md) documents the starting point.
Nikolai decides on each mod after discussion under [house rule 46](HOUSE_RULES.md).

**KOMP object model, 15 December.** [Goal](GOAL.md#generation-and-inheritance-in-krinik-oblivion). Use the same generation and identity rules for creatures and later for items. Preserve distinct source, owner and current location. Keep future equipment scope separate from beta acceptance until scheduled.

Conan is parked. Svarog and Medieval Dynasty retain their separate plans. See [project priorities and previous mandates](PROJECT_HISTORY.md#roadmap-milestones-through-december-2026), including KARMA, UI resolutions and GPU use. Keep the combined 1 ms mod budget for core gameplay frames, including spikes. Opening windows and infrequent one-off actions are outside that specific budget. Use [house rule 7](HOUSE_RULES.md) for measurements and the native design principle for mods.

## Guiding principles

- Follow [house rule 50](HOUSE_RULES.md) for design and implementation priorities. KOMP growth uses one formula per dependency and generation on demand. No precomputed level ranges or legacy save migration requirement for the 0.4.0 beta. [Actor growth](../OblivionRemastered/plans/132_EPIC_actor_levels.md).

- **The engine is stateless; the pack owns everything.** No database, no cache, no hidden config.
  Every fact is re-derived from `modpack.json` and from the library's file names on each run. This is
  what lets one engine serve many packs and many games (`PHILOSOPHY.md` → simplicity).
- **The game is data, never code.** Palworld is a default, not an assumption. Oblivion Remastered must
  cost a manifest, not a release.
- **Zero dependencies.** Node ≥22 and Windows PowerShell ship what the project needs. A dependency is a
  design change, not a commit.
- **Observation over trust.** A deploy verifies itself; staleness is decided by the file's upload date,
  not by a version string an author forgot to bump.
- **Courtesy toward Nexus.** The tool reproduces exactly the request the site makes on a human click —
  no batching, no click emulation, no premium bypass. This constraint shapes the architecture.

## From here to there — the phased path

### Phase 0 — the two halves ✅

Working in daily use. The CLI acquires archives and PowerShell deploys and verifies them.

### Phase 1 — an engine you can trust unattended 🔲

In progress. Preserve the four core regressions, launch guard and isolated fixture. Recheck the unattended cases from the [original phase plan](PROJECT_HISTORY.md#original-engine-phases-and-decisions) before claiming closure.

### Phase 2 — the second game 🔲

Conan Exiles Enhanced proved reuse without an engine edit. The original Oblivion acceptance scope remains separate. Keep the remaining acceptance checks for other games separate from this result.

### Phase 3 — compatibility, the part that hurts 🔲

Plan conflict detection before deployment, load order and explicit resolutions. Begin with research into existing solutions.

### Phase 4 — optimization as knowledge, not folklore 🔲

Measure and version pack presets, preserving hardware, cost, gain and visual trade-offs.

### Phase 5 — the goal is reached 🔲

- A new game build lands; the owner runs one command; mods update, conflicts are reported, the pack
  deploys into the new build and verifies itself. What is left for a human is the decisions — which
  mods, which presets — and nothing else.

## Decision log

Keep the dated [engine decisions](PROJECT_HISTORY.md#original-engine-phases-and-decisions) and [game milestones](PROJECT_HISTORY.md#roadmap-milestones-through-december-2026) in project history. Record new decisions there with evidence, date and time. Keep the current priority and milestone criteria here.

---

> **Maintenance:** keep this in sync with reality. When `GOAL.md` or the project's state shifts materially,
> run `/revision` to re-derive the phases. The per-step detail plans that implement each phase live in
> `plans/`.
