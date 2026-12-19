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

The repository holds the ENGINE only. A mod pack (manifest + config + archive library) is the owner's
private collection, lives in its own folder with its own git, and is reached through `-PackDir` / `--root`.

```
D:\work\ai_sandbox\KUMM/          # the engine repo — shipped, public
├── kumm.mjs                      # Nexus half: CLI, CDP client, version check, downloader (801 lines; since 2026-12-08 a missing library folder counts as an empty library, so `update` re-downloads a whole pack from its manifest)
├── Deploy-ModPack.ps1            # game half: unpack, deploy into game folders, verify (1003 lines)
├── package.json                   # npm bin "kumm"; node>=22; kaif:* handles
├── test-parse-archive.mjs · test-archive-roundtrip.mjs · test-pick-card.mjs   # regression of the pure core (reading archive names; write→read round trip; variant pick + upload-date compare) — run with node, exit 0 = green
├── test-help-commands.mjs         # the command list: kumm.mjs header (what `help` prints) = switch cases = README «Команды» table
├── tools/fixture-pack.mjs         # fake pack in the OS temp + Deploy-ModPack.ps1 runs on it (-ListMods, -Deploy -DryRun, a real -Deploy and -Verify, paks after -Only, a new pak's place by the manifest, a mod re-setting an Engine.ini cvar at runtime, the undo journal and the player's uninstaller, the desktop shortcut from `manifest.shortcut` — 67 checks: + a mod's own Engine.ini part merged by section, 2026-11-10; + the upgrade keeping the player's settings, the display keys stripped, the never-write list, the running-game refusal, 2026-11-17); no network, no game
├── README.md                      # the storefront (Russian) — owner's handwriting
├── GOAL.md · STATUS.md · MASTER_PLAN.md · AGENT_GUIDE.md · PHILOSOPHY.md   # KAIF canon
├── PROJECT_STRUCTURE_EXTERNAL_MAP.md · PROJECT_ARCHITECTURE_INTERNAL_MAP.md
├── REQUIREMENTS_FRAMEWORK.md · TESTING_FRAMEWORK.md · BUG_FIXING_FRAMEWORK.md
├── EXPERIENCE.md · PROJECT_HISTORY.md · KAIF_FRAMEWORK.md
├── HOUSE_RULES.md                 # house rules (KAIF 2.8+): the owner's rules as statements, the most critical routes, the environment dossier — read at entry
├── HOUSE_RULES_REFERENCE.md       # reference, on demand: external systems, stands, routes and recipes, Tools table (§2, §3, §5, §6)
├── plans/ ideas/ bugs/ researches/ interviews/ homeworks/ reports/   # KAIF knowledge dirs
├── testcases/reports/             # run reports, one per executed run: <YYYY-MM-DD>_<work>.md (KAIF 2.7)
├── testcases/tools/komp-editor/   # KOMP character editor stand (2026-12-19): start with backup and machine lock, editor.py route, remote probes, key steps — README
├── tools/                         # project-own tools: farewell-replay.mjs (replays a real chat transcript through the farewell hook stop by stop — bug 103, 2026-11-17), nexus-desc.mjs (a Nexus mod page's description over CDP: open · read · write · save with a stored-text proof · verify · close; 2026-11-16), scrub-identity.mjs + check-claim-before-evidence.mjs (both run by hooks/pre-commit), hooks/*.mjs (Claude Code hooks: no-backslash-heredoc, stamp-gate, style-gate, testcase-gate, voice-reminder, no-permission-question, farewell-capture — the closing message into FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md (git-ignored, read by /resume Step 0), knowledge-hook — the memory hook (since 2026-10-30 also a LOCK: work on a mod waits until its notes games/<Game>/mods/<Mod>.md are read; a study must be written there before Stop), test-after-code — the testing hook from Unliminium: a code edit is a debt until a run of its kind, autonomy-guard — «работай автономно» holds through the current cut and closure, scratch-sweep — SessionStart: scratchpads of sessions idle 24 h are removed file by file, guide-no-raw-voice — PreToolUse + pre-commit: the rulebook (AGENT_GUIDE, HOUSE_RULES, CLAUDE.md) carries no Russian text and no quote under [OWNER], KAIF #196; ru-reply-check — Stop: the turn's Russian text by the owner's stylometric core §8, genre reply, logged to .work/ru-reply-log.jsonl, plan 58; ru-build-text-check — PostToolUse: the build's player text by dash_lint and §8, and since 2026-11-18 the owner's Russian documents (interviews, homeworks, voice, *_ru.md, the core's russian_norms) by genre; contour-page-lock — PreToolUse: no edit of an interview or homework while its contour page holds the lock, 2026-11-18), kaif-update-*.mjs
├── krinik-stylometry/             # git-ignored clone of the owner's private stylometric core (MikalaiKryvusha/krinik-stylometry): .kaif/kaif.json voicePortrait points here; edits committed in its own repo (plan 58)
├── games/                         # per-game dossiers; games/<Game>/mods/<Mod>.md — one notes file per mod of a build (2026-10-30)
│   └── OblivionRemastered/        # first local baseline phase, 2026-12-07
│       ├── GAME_STRUCTURE_EXTERNAL_MAP.md
│       └── GAME_ARCHITECTURE_INTERNAL_MAP.md
├── .kaif/                         # framework core: kaif.json, kaif-core.mjs, spheres/, tools/ (10 lints + contour/), hooks/
├── .kaif/skills-canonical/         # canonical KAIF skills
├── .claude/skills/ .agents/skills/ .grok/skills/ .cline/skills/ .roo/  # five agent systems with generated KAIF skill mirrors
├── .claude/skills/game-hunt/       # KUMM's own: Claude-BugHunter's method for game testing (2026-11-20); six more skills are git-ignored SYMLINKS into D:/work/ai_sandbox/_tools (superpowers ×5, REA) — tools/skill-packs.mjs link | check, researches/agent-skill-packs/
├── CLAUDE.md · AGENTS.md · .clinerules/ · .roo/rules/                 # context pointers
├── .claude/settings.json · .codex/hooks.json      # KAIF lifecycle and context hooks; project-local Claude hooks are also wired in git-ignored .claude/settings.local.json
├── .kaif/hooks/work-area-knowledge.mjs           # work-area index and knowledge checks for entries registered in .kaif/kaif.json
├── .claude/hooks/context-budget.mjs  # Claude notices and closing gate at the thresholds in AGENT_GUIDE.md; self-check: --check
└── mods/                          # gitignored — never in this repo

<pack root>/                       # SEPARATE repo, e.g. D:\Games\Palworld Mods
├── modpack.json                   # nexusGame, gameExe, library, mods[] — the single source of truth
├── targets.json                   # the game folders to deploy into
├── _config/                       # Engine.ini / steam_emu.ini fragments referenced by the manifest
└── mods/                          # the archive library: Nexus-named .zip/.7z + _unpacked/ + OLD/
```

## What each part is

| Path | What it is | Depends on / references |
|------|-----------|-------------------------|
| `kumm.mjs` | Node CLI that talks to Nexus Mods through a debug-port Chrome (CDP). Commands: `launch`, `login`, `status`, `check`, `update`, `files`, `get`, `changelog`, `eval`, `close`. | `<pack>/modpack.json` (mods, `nexusGame`, `library`); Chrome binary; the CDP profile in `%LOCALAPPDATA%\nexus-cdp\profile` |
| `Deploy-ModPack.ps1` | PowerShell deployer: resolves each mod's source (archive or `_unpacked/`), copies it into every target game folder, writes `Engine.ini` / `steam_emu.ini`, then verifies. Interactive menu with no switches. | `<pack>/modpack.json`, `<pack>/targets.json`, `<pack>/_config/`, `%LOCALAPPDATA%` for `Engine.ini` |
| `package.json` | Declares the `kumm` bin and the `kaif:*` script handles. `files` ships `kumm.mjs`, `Deploy-ModPack.ps1`, `README.md`, `LICENSE` — both halves of the engine (drift closed 2026-10-10). | `kumm.mjs`, `Deploy-ModPack.ps1` |
| `README.md` | The storefront, Russian, owner's voice. Exempt from `[AI]` provenance marks. | the two engine files |
| `.kaif/` | KAIF core: `kaif.json` (marker: version, lang, sphere, mode, origin), `kaif-core.mjs` (backs `kaif:*`), `spheres/`, `tools/`, `hooks/`. | — |
| `tools/scrub-identity.mjs` | The identity gate of a PUBLIC repo: checks every tracked file for what deanonymises the owner or his machine; `tools/hooks/pre-commit` runs it on every commit. | `tools/scrub-local.json` (gitignored vocabulary) |
| `tools/kaif-update-sweep.mjs` | After any `/kaif-update` pass: compares every deployed framework file with the NEW release bundle and names upstream lines that did not reach the disk. Exit 0 clean · 1 lines named · 2 could not read. Born from origin #72. | two `KAIF-CORE-BUNDLE.md` files (old, new) |
| `tools/check-claim-before-evidence.mjs` | Second gate of `tools/hooks/pre-commit`: refuses a today-dated stamp ahead of the clock and a dated `[TESTED:` marker without an existing run report. | `testcases/reports/` |
| `tools/hooks/no-backslash-heredoc.mjs` | Claude Code `PreToolUse` hook on Bash: refuses a heredoc body with a backslash (it is eaten on this machine). Wired in the local, git-ignored `.claude/settings.local.json`. | — |
| `tools/hooks/style-gate.mjs` | Claude Code hook pair: reading `SvarogsDream/translation/STYLE.md` is stamped (`--mark`), writing translation without a fresh reading is refused (`--gate`). Wired in the local `.claude/settings.local.json`. | `SvarogsDream/translation/STYLE.md` |
| `tools/hooks/testcase-gate.mjs` | Claude Code hook: a functional run in the game (`deploy-hot.sh`, `run-game.sh`) only with a fresh `testcases/TC_*.md` holding a case table. Wired in the local `.claude/settings.local.json`. | `testcases/TC_*.md` |
| `tools/test-guards.mjs` | Self-test of the guards above: 329 cases on 2026-12-19 (part J also proves the closing-turn refusal of bug 200; `FAREWELL_HOOK=<file>` runs part J on another hook version for a red proof) (part I — the test-after-code hook, 2026-10-25; part J — the farewell-capture hook, part K — autonomy-guard, part L — scratch-sweep, 2026-10-30; part M — owner-presence with fixture transcripts and a stubbed idle probe `OWNER_PRESENCE_PROBE`, 2026-11-13), throwaway git repos in the OS temp, cleaned file by file. | the guards, `tools/hooks/pre-commit` |
| `tools/laa_flag.py` | `show \| set \| clear <exe>…` — the Large Address Aware flag of a 32-bit exe (4 GB of address space instead of 2) with the PE checksum recomputed and an atomic write; refuses a non-PE, a 64-bit image, a mistyped mode. Born 2026-12-05 (Vivisector, Far Cry 3; EXP-0622). | — |
| `tools/minidump_triage.py` | `[--stack] <dump or pattern>…` — a Windows minidump without a debugger: the exception and the faulting module, the process's virtual size at the crash (the 2 GB / 4 GB marks of 32-bit exes), candidate code pointers on an x86 stack. Born 2026-12-05. | — |
| `testcases/reports/` | One report per EXECUTED run, seven fields; judged by `node .kaif/tools/kaif-testrun-lint.mjs check`. | `.kaif/_testrun-report-template.md` |
| `mods/`, `*.log`, `node_modules/` | Gitignored. The archive library never enters this repo. | — |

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

For encounters, [source rules](../OblivionRemastered/tools/pack040/actor_index.py) → [offline catalogue](testcases/tools/komp-scene/actor252/archers.py) → [decisions](../OblivionRemastered/github/mods/KrinikOblivionNPCManager/encounter.hpp) → [MobInit](../OblivionRemastered/github/mods/KrinikOblivionNPCManager/mob_init.hpp) → [numeric conversion](../OblivionRemastered/github/mods/KrinikOblivionNPCManager/numeric_init.hpp). The [live observer](testcases/reports/2026-12-16_komp040_actor262.md) does not enter the release. [Offline engine readers](testcases/tools/komp-scene/actor242/projection.py) and [memory tests](testcases/tools/komp-scene/actor252/sanitize.cmd) do not establish live delivery.

Read in this order: `README.md` (what it does) → `GOAL.md` (why) → `STATUS.md` (where we are) →
`PROJECT_ARCHITECTURE_INTERNAL_MAP.md` (how it thinks) → the header comment of `kumm.mjs` (lines 1–42,
a complete CLI reference) → the `.SYNOPSIS`/`.DESCRIPTION` block of `Deploy-ModPack.ps1` (lines 1–39).

For game work, follow `STATUS.md` to the current game plan and `HOUSE_RULES.md` to the per-mod notes under `games/<Game>/mods/`.
For KAIF work, start at `KAIF_FRAMEWORK.md` and `.kaif/hooks/README.md`. Run `node .kaif/hooks/work-area-knowledge.mjs list` to see any operations registered under `workAreas` in the KAIF marker.

For KOMP runtime work start with [TES, Unreal, generated instances and the MSPR interface](../OblivionRemastered/researches/132_instances.md). Preserve verified observations, original sources, exact versions and negative controls there. [Creation and restoration on 1.512.105.0](../OblivionRemastered/researches/132_birth_paths.md) covers both list branches, the form and process registries, direct references and saves. [Health evidence](testcases/reports/2026-12-15_komp040_actor216.md) and [remote](testcases/tools/komp-scene/REMOTE.md).

KOMP 0.4.0 uses [release_cut.py](../OblivionRemastered/tools/pack040/release_cut.py) and [releases/0.4.0-rc1](../OblivionRemastered/releases/0.4.0-rc1/). The 12 December export is a build input. [Release evidence](testcases/reports/2026-12-16_komp040_rc1.md) · [Before/After comparison](testcases/tools/komp-scene/COMPARE.md). For 0.5.0 use branch `0.5.0` in both Oblivion repositories. [Birth handoff](../OblivionRemastered/github/mods/KrinikOblivionNPCManager/birth_handoff.hpp) consumes prepared groups and checks the owner on retry. [Numeric reads](testcases/reports/2026-12-16_komp050_actor265.md) run in isolated TES memory. The development stand uses testcases/tools/komp-scene for live inspection, capture and editing.

## Truth ↔ mirror pairs

The [owner's architecture primer](../OblivionRemastered/researches/132_oblivion_primer.md) is rendered with `node tools/komp-instances-reader.cjs --private-reader --primer`. [The specimen gallery](testcases/tools/komp-scene/chameleon227.html) compares actual frozen material settings and an explicitly labelled browser preview. [Generation order](../OblivionRemastered/plans/134_birth_contract.md) supersedes the timing of the earlier pairing trials. [Constructor input test](testcases/reports/2026-12-15_komp040_actor229.md).

The KOMP creature manager lives in the sibling pack under github/mods/KrinikOblivionNPCManager. See [SDK placement and native level](testcases/reports/2026-12-15_komp040_actor217.md), [upper boundaries](testcases/reports/2026-12-15_komp040_actor218.md), [saving before Lua receives the result](testcases/reports/2026-12-15_komp040_actor219.md) and [the observation replay](testcases/tools/komp-scene/actor217/replay.py). These are guarded development runs. Full still has the installed generator.

| Truth | Mirror(s) | Check |
|---|---|---|
| `kumm.mjs` header comment «Команды» (what `help` prints) | the command switch · the README command table · `HOUSE_RULES.md` → Stands, environments and devices | `node test-help-commands.mjs` (header = switch = README; the `HOUSE_RULES.md` stands table — by eye) |
| `package.json` `"files"` | what a user of `npm i -g kumm` actually gets | `npm pack --dry-run` — 5 files: `kumm.mjs`, `Deploy-ModPack.ps1`, `README.md`, `LICENSE`, `package.json` (drift closed 2026-10-10) |
| KOMP 0.4.0 private Full catalogue | Owner test main receipt, actual files and version art | `python -B -I -X utf8 testcases/tools/komp040_main131.py` on this Windows machine |
| archive naming scheme | `libraryName()` (writer) ↔ `parseArchive()` (reader) in `kumm.mjs` | round-trip one name through both |
| `modpack.json` keys | `kumm.mjs` (`nexusGame`, `library`, `mods[]`) ↔ `Deploy-ModPack.ps1` (`gameExe`, `library`, `mods[]`, `steamEmu`, `packName`, `builtFor`, `guide`, `extras`, `exportConfig`, `shortcut`, `uninstall`, `configPolicy` (2026-11-17), `gameCache` (the game's own copies of installed paks, journaled as `cache` lines; 2026-11-23), per-mod `playerConfig` (2026-11-17), per-mod `export` (false = dev-only, not exported; 2026-10-30), per-mod `engineIni` (a part of Engine.ini merged by section; 2026-11-10)) | grep both halves for each key |

---

> Keep this map honest: when you add, move, or rename a file/directory, update the tree and the table in
> the same change. The *internal* logic (abstractions, data/interaction flows) belongs in
> `PROJECT_ARCHITECTURE_INTERNAL_MAP.md`.

KOMP review build — rebuilt on demand by tools/pack040/build_plan96.py --npc-manager shrine --lived-in --review (the old _work/review106 copy was deleted 2026-12-19 under HOUSE_RULES rule 54). Use the launcher planner's Review / EndReview modes. [Approved editor sheet](../OblivionRemastered/_work/character-saver-kuips/design/flow-map.html). The private UE4SS mods folder contains KrinikOblivionCharacterSaver/Presets. Player JSON files stay outside the catalog.

The active Full route is in the [Oblivion installation map](games/OblivionRemastered/GAME_STRUCTURE_EXTERNAL_MAP.md) and the [private pack README](../OblivionRemastered/README.md). Arcana, Menu and paired restoration scripts predate the current installed receipt. Do not run these old wrappers over the owner's test main.
