# KUMM — External structure map

> **The EXTERNAL map: what the project looks like from the outside** — its directories, files, and the
> cross-references and dependencies between them. This is the "where things live" map a fresh session
> reads to navigate. Its companion is `PROJECT_ARCHITECTURE_INTERNAL_MAP.md` (the *internal* logical
> architecture — the abstractions and how they interact).
>
> Adapt the vocabulary to the project's **sphere**: for software — directories, files, modules; for a
> research/writing/business project — sections, documents, datasets, artifacts. Keep it in sync with the
> real tree. **Living reference — never DONE-tagged.**

---

## The tree

For game UI work, start with the [KUMM UI manuals](manuals/README.md). Codex and Claude project hooks bring the local reading guide into context when UI work starts.

The repository contains the engine, project records and test tooling. A mod pack (manifest + config + archive library) is the owner's
private collection, lives in its own folder with its own git, and is reached through `-PackDir` / `--root`.

```text
KUMM/
  kumm.mjs, Deploy-ModPack.ps1, package.json, README.md
  test-*.mjs, tools/, tools/hooks/, testcases/{tools,reports}/
  games/<Game>/ (game maps and mod dossiers), manuals/
  plans/, ideas/, bugs/, researches/, interviews/, homeworks/, reports/
  AGENT_GUIDE.md, HOUSE_RULES.md, STATUS.md, GOAL.md, MASTER_PLAN.md
  AGENT_GUIDE_REFERENCE.md, HOUSE_RULES_REFERENCE.md, PROJECT_HISTORY.md, EXPERIENCE.md
  PHILOSOPHY.md, *_FRAMEWORK.md, PROJECT_*_MAP.md
  .kaif/ (local deployment, skills-canonical/, hooks/, tools/)
  AGENTS.md, CLAUDE.md and agent-specific skill mirrors
<pack root>/ (separate repository)
  modpack.json, targets.json, _config/, mods/ (local archive library)
```

## What each part is

- [CLI and deployer](README.md) own the two engine entry points. [Internal map](PROJECT_ARCHITECTURE_INTERNAL_MAP.md) explains the execution model. Keep archives, credentials, private packs and scratch work out of the public tree.
- [Tools and hooks](HOUSE_RULES_REFERENCE.md#engine-and-tool-index) links the test harness, identity and claim checks, update sweep, large-address tool and dump analysis. For specific commands search the tools table there.
- [Local KAIF](KAIF_FRAMEWORK.md) describes the deployment. Read the [agent procedures](AGENT_GUIDE_REFERENCE.md) and [house procedures](HOUSE_RULES_REFERENCE.md) by heading. Use [the UI manuals](manuals/README.md) before UI work.
- Current task, evidence and open cases live in [STATUS.md](STATUS.md). The roadmap and chronology live in [MASTER_PLAN.md](MASTER_PLAN.md) and [PROJECT_HISTORY.md](PROJECT_HISTORY.md).

## Cross-references & dependency rules

1. **The engine never stores pack data.** Neither half keeps state of its own: everything they know
   comes from `modpack.json` at run time. A feature that needs to remember something between runs
   belongs in the manifest, not in the engine.
2. **The two halves do not call each other.** `kumm.mjs` fills the library; `Deploy-ModPack.ps1`
   reads it. Their only contract is the manifest plus the archive naming scheme
   (`<name> <ver> <modId> <ver> <ISO-date> <token>.<ext>`, parsed by `parseArchive`) — change either
   side of that scheme and both halves must change together.
3. **Paths inside the manifest are relative to the pack root**, resolved by `Resolve-UnderRoot` /
   `ROOT`. An absolute path in a manifest is legal but ties the pack to one machine.
4. **The game is a manifest key, never a hard-coded value.** `nexusGame` (Nexus slug) and `gameExe`
   (target sanity check) exist so Oblivion Remastered needs no engine change. Palworld is only the
   fallback default.
5. **KAIF documents link down, never up:** `AGENT_GUIDE.md` routes to the frameworks and the maps;
   the maps do not re-explain the guide.

## Entry points

For Oblivion script compilation use [the compiler](testcases/tools/obscript/obscript.py), [the gate extension](testcases/tools/obscript/obscript_gates.py), [stock comparison](testcases/tools/obscript/test_obscript.py) and [the editor control](testcases/tools/obscript/cs_compile.py). Run [the emitted gate checks](testcases/tools/komp_gates50.py) with the private pack source and stock game root. See [gate evidence](testcases/reports/2026-12-30_coord50.md#gate-compiler) for the limits of script tests.

For d20 title and load checks use the [edition procedure](testcases/tools/komp-scene/ROUTE_FIXED.md). [route_fixed.py](testcases/tools/komp-scene/route_fixed.py) binds Fixed to the current catalog and uses the existing load and exit reviews. Keep [route_stand.py](testcases/tools/komp-scene/route_stand.py) for Full.

The [static icon exporter](tools/public_icon_gallery.py) and [browser-only template](tools/public_icon_gallery.html) build the bilingual inventory gallery from a review page and a pinned pack. [Test](testcases/tools/test_public_icon_gallery.py) · [language selection](PROJECT_ARCHITECTURE_INTERNAL_MAP.md) · [current evidence](testcases/reports/2026-12-30_coord46.md#static-gallery).

A KOMP case in the game is a list of lines in [plays](testcases/tools/komp-scene/plays), run by [play.py](testcases/tools/komp-scene/play.py). It asks [screen.lua](testcases/tools/komp-scene/screen.lua) for the whole screen or one action, reads stages and counts by komp_forms.py and keeps a pass in [komp_evidence.py](testcases/tools/komp_evidence.py) with the digests of its files. The older clients game_route.py and route_agni_*.py stay for the archive readers and the start of a run. Portraits of people are taken by [portraits.sh](testcases/tools/komp-scene/trial/portraits.sh) with [studio.lua](testcases/tools/komp-scene/trial/studio.lua), lamps, lens, gaze and mood, and [eyes.lua](testcases/tools/komp-scene/trial/eyes.lua), the material of the eyes. KRINIK chooses between pictures on [choice_page.mjs](tools/choice_page.mjs).

Game operations start at the [Oblivion route](games/OblivionRemastered/ROUTES.md) or [other game routes](games/ROUTES.md). Use [game-knowledge](.kaif/skills-canonical/game-knowledge/SKILL.md) and the operation registry in .kaif/kaif.json. [Registered hook checks](testcases/TC_game_knowledge.md).

For team allocation use the [constitution](TEAM_CONSTITUTION.md#independent-assignments), [assignment skill](.kaif/skills-canonical/team-assign/SKILL.md) and [correction skill](.kaif/skills-canonical/team-rebalance/SKILL.md). The [board](tools/team-board.mjs) owns area keys. [Launch and message checks](tools/hooks/team-dispatch.mjs) share the same lookup with the [coordinator monitor](tools/hooks/coordinator-work.mjs).

For KOMP delivery to [KRINIK](GOAL.md#who-komp-is-for), start with [the current installation](STATUS.md) and [the verification route](HOUSE_RULES_REFERENCE.md#rule-62). The public repository records a separate release state.

For private KOMP research see [the versioned mod decisions](researches/oblivion/mod_audit/2026-12-28_decisions.md) and [the OOORF survey](researches/oblivion/ooo_5928/README.md). The survey generator reads the dated author snapshot, calculates encounter probabilities and produces a standalone phone page. The two pages have separate state.

For encounters, [source rules](../OblivionRemastered/tools/pack040/actor_index.py) → [offline catalogue](testcases/tools/komp-scene/actor252/archers.py) → [decisions](../OblivionRemastered/github/mods/KrinikOblivionNPCManager/encounter.hpp) → [MobInit](../OblivionRemastered/github/mods/KrinikOblivionNPCManager/mob_init.hpp) → [numeric conversion](../OblivionRemastered/github/mods/KrinikOblivionNPCManager/numeric_init.hpp). The [live observer](testcases/reports/2026-12-16_komp040_actor262.md) does not enter the release. [Offline engine readers](testcases/tools/komp-scene/actor242/projection.py) and [memory tests](testcases/tools/komp-scene/actor252/sanitize.cmd) do not establish live delivery.

Read in this order: `README.md` (what it does) → `GOAL.md` (why) → `STATUS.md` (where we are) →
`PROJECT_ARCHITECTURE_INTERNAL_MAP.md` (how it thinks) → the header comment of `kumm.mjs` (lines 1–42,
a complete CLI reference) → the `.SYNOPSIS`/`.DESCRIPTION` block of `Deploy-ModPack.ps1` (lines 1–39).

For game work, follow `STATUS.md` to the current game plan and `HOUSE_RULES.md` to the per-mod notes under `games/<Game>/mods/`.
For KAIF work, start at `KAIF_FRAMEWORK.md` and `.kaif/hooks/README.md`. Run `node .kaif/hooks/work-area-knowledge.mjs list` to see any operations registered under `workAreas` in the KAIF marker.

For KOMP runtime work start with [TES, Unreal, generated instances and the MSPR interface](../OblivionRemastered/researches/132_instances.md). Preserve verified observations, original sources, exact versions and negative controls there. [Creation and restoration on 1.512.105.0](../OblivionRemastered/researches/132_birth_paths.md) covers both list branches, the form and process registries, direct references and saves. [Health evidence](testcases/reports/2026-12-15_komp040_actor216.md) and [remote](testcases/tools/komp-scene/REMOTE.md).

The 0.5.0 manager's [birth handoff](../OblivionRemastered/github/mods/KrinikOblivionNPCManager/birth_handoff.hpp) consumes prepared groups and checks ownership on retry. [Numeric reads](testcases/reports/2026-12-16_komp050_actor265.md) and [live observation](testcases/reports/2026-12-16_komp050_actor268.md) remain separate proofs. For older build commands see [historical routes](PROJECT_HISTORY.md#earlier-external-map-routes).

## Truth ↔ mirror pairs

The [owner's architecture primer](../OblivionRemastered/researches/132_oblivion_primer.md) is rendered with `node tools/komp-instances-reader.cjs --private-reader --primer`. [The specimen gallery](testcases/tools/komp-scene/chameleon227.html) compares actual frozen material settings and an explicitly labelled browser preview. [Generation order](../OblivionRemastered/plans/134_birth_contract.md) supersedes the timing of the earlier pairing trials. [Constructor input test](testcases/reports/2026-12-15_komp040_actor229.md).

The KOMP creature manager lives in the sibling pack under github/mods/KrinikOblivionNPCManager. See [SDK placement and native level](testcases/reports/2026-12-15_komp040_actor217.md), [upper boundaries](testcases/reports/2026-12-15_komp040_actor218.md), [saving before Lua receives the result](testcases/reports/2026-12-15_komp040_actor219.md) and [the observation replay](testcases/tools/komp-scene/actor217/replay.py). These are guarded development runs. Full still has the installed generator.

| Truth | Mirror(s) | Check |
|---|---|---|
| `kumm.mjs` header comment «Команды» (what `help` prints) | the command switch · the README command table · `HOUSE_RULES.md` → Stands, environments and devices | `node test-help-commands.mjs` (header = switch = README; the `HOUSE_RULES.md` stands table — by eye) |
| `package.json` `"files"` | what a user of `npm i -g kumm` actually gets | `npm pack --dry-run` — 5 files: `kumm.mjs`, `Deploy-ModPack.ps1`, `README.md`, `LICENSE`, `package.json` (drift closed 2026-10-10) |
| Active Full installation | Installed receipt, selected release catalogue, actual files and version art | Verify the recipe and profile against the selected catalogue, then hash every installed entry. [Current route](STATUS.md). Use the 0.4.0 private verifier only for its matching historical input. |
| archive naming scheme | `libraryName()` (writer) ↔ `parseArchive()` (reader) in `kumm.mjs` | round-trip one name through both |
| `modpack.json` keys | `kumm.mjs` (`nexusGame`, `library`, `mods[]`) ↔ `Deploy-ModPack.ps1` (`gameExe`, `library`, `mods[]`, `steamEmu`, `packName`, `builtFor`, `guide`, `extras`, `exportConfig`, `shortcut`, `uninstall`, `configPolicy` (2026-11-17), `gameCache` (the game's own copies of installed paks, journaled as `cache` lines; 2026-11-23), per-mod `playerConfig` (2026-11-17), per-mod `export` (false = dev-only, not exported; 2026-10-30), per-mod `engineIni` (a part of Engine.ini merged by section; 2026-11-10)) | grep both halves for each key |

---

> Keep this map honest: when you add, move, or rename a file/directory, update the tree and the table in
> the same change. The *internal* logic (abstractions, data/interaction flows) belongs in
> `PROJECT_ARCHITECTURE_INTERNAL_MAP.md`.

The active Full route is in the [Oblivion installation map](games/OblivionRemastered/GAME_STRUCTURE_EXTERNAL_MAP.md) and the [private pack README](../OblivionRemastered/README.md). Arcana, Menu and paired restoration scripts predate the current installed receipt. Do not run these old wrappers over the owner's test main.
