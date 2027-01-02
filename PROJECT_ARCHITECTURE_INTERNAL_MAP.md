# KUMM — Internal architecture map

[Coordinator succession](AGENT_GUIDE.md#the-coordinators-shift) · tools/open_chat.mjs accepts same, claude or codex for a shift. It and the automatic relay use .claude/auto-relay/next-chat.mjs to select the parent engine by default, apply the exact profile and check active settings before one message. Helper launches retain their own policy. [Cases](testcases/TC_auto_relay_2026-11-17.md#shift-engine).

For [KRINIK's commissioned build](GOAL.md#who-komp-is-for), trace launcher selection through the installed receipt, actual files and live game. Record delivery and publication independently under [rule 62](HOUSE_RULES_REFERENCE.md#rule-62).

## KrinikOblivionIcons in Full

The [collection front end](tools/icon_collection.mjs) joins all ten review rounds by number. Routes with colliding old keys retain separate writer identities. [Restart, controls and status](testcases/reports/2026-12-26_komp050_collection.md#private-service-restart).

The [appearance audit](testcases/tools/komp_shared_icons.py) resolves record identity separately from a borrowed form. [The staging tool](testcases/tools/komp_distinct_art.py) binds selections to exact card images before generating a route list and the new sources for the private pack. Its item_art.py consumes final winning records and uses the existing ring texture shell writer. No runtime polling. [Trial and checks](testcases/reports/2026-12-26_komp050_distinct_art.md).

The [combined phone page](tools/icon_gallery.mjs) selects the newest card per inventory path from the six private rounds and shows previous pictures separately. Round identities stay distinct. [The shared writer](tools/icon_round.mjs) checks the source, digest and revision. Two active servers still own the last two files. See [production route and checks](testcases/reports/2026-12-26_komp050_gallery.md).

The [owner gallery](plans/komp050_icons.md#full-gallery-review-25-december-2026) reads the trial's two icon archives and translations with tools/icon_review.py. The private template and local decision server are tools/icon_review.html and tools/icon_review.mjs. [Public export](tools/public_icon_gallery.py) uses a separate [static template](tools/public_icon_gallery.html). It resolves the labelled images by text language from a reviewed Full release, compares voices, preserves the other reviewed cards and restores local choices by picture digest. [Evidence](testcases/reports/2026-12-30_coord46.md#static-gallery).

The [inventory reader](testcases/tools/komp_item_icons.py) resolves winning plugin records and blueprint references. The [capture tool](testcases/tools/komp_items_shoot.py) uses the developer desktop and the existing item camera. The reviewed assets and path index in the pack's tools/pack050 are the inputs of krinik_icons.py. Only cooked textures enter the new triplet. The separate ring overrides and their 21 images remain necessary. [Plan and decisions](plans/komp050_icons.md) · [archive and installation checks](testcases/reports/2026-12-25_komp050_icons.md).

The second shoot of 25 December works in `.work/redo050`, outside of git, over the raw shots in `.work/rings050/runs/sh1/icons`. `again.py` finds the frame of the accepted picture in a new shot, `rings3.py`, `finals.py`, `near.py` and `glass3.py` cut the families with a rule of their own, `light.py` measures the light, `darker.py` names every new picture that is worse lit than the accepted one, `fix.py` takes those once more and keeps the step nearest to it, `page.py` lays out the page for Nikolai, `put.py` carries the accepted pictures into the branch of the pack. A picture of `new/` goes before one of `again/`.

The stage of a film, since 27 December 2026. [stage.py](testcases/tools/komp-film4/stage.py) turns a shot of `shots.json` into one row for each frame, the lens and the speed of the world among them, and a Lua that drives camera, hero, his blows, lamps and marching people and writes down the frame at which one of them dies, while `shoot` holds every frame and copies it in 4K. `people.py` places who and what a shot names. `ready` owns place, hour and weather, `mix.py` the sounds, `master.py` the cut. [Its files](testcases/tools/komp-film4/README.md).

Water by rays and what a save remembers, since 23 December 2026. [rays.py](testcases/tools/komp-water/rays.py) holds the variants of the reflections as sets of console variables, measures each forward and back and refuses a moved view or a wrong stock state, [bow_turn.py](testcases/tools/komp-water/bow_turn.py) films one turn per variant, [who_reflects.py](testcases/tools/komp-water/who_reflects.py) lists the models at one pixel of the water, hidden ones too, and switches each of them for the screen or for the rays, [flight.py](testcases/tools/komp-water/flight.py) flies the hero around the lake once per variant and reports frame rate, long frames and memory, [page.py](testcases/tools/komp-water/page.py) builds the comparison page. [komp_cvar_help.py](testcases/tools/komp_cvar_help.py) reads console variables with their help from the executable. [komp_save_changes.py](testcases/tools/komp_save_changes.py) unpacks a save, lists the records it has changed and can take the essential mark out, [komp_essential.py](testcases/tools/komp_essential.py) lists the same mark over the load order. `true_meshes cut=40` gives the rays the true trees in a coarse form, the values change only while the rays are off, and a comparison of two values needs a fresh game for each. [page.py](testcases/tools/komp-water/page.py) shows two or three variants.

Runs that end in an unusual way, since 23 December 2026. The guard inside komp_run.ps1 gives the saves of the owner back after the game. When a task is stopped the guard goes with it, then [komp_saves_back.py](testcases/tools/komp_saves_back.py) does its steps from the same copy and clears the stale lock of that very run. [komp_loads.py](testcases/tools/komp_loads.py) starts the game again and again and counts the loads that hang, it leaves a hanging game open for `tools/hang_dump.py`. The teleport of the engine answers false inside a slope and leaves the hero where he is, so the steps of [cases.py](testcases/tools/komp-combat/cases.py) and [souls.py](testcases/tools/komp-souls/souls.py) try higher places and other sides. `komp_run.ps1` finds the launcher by the one shortcut «Krinik Oblivion …» on the desktop, whatever its number is. [komp_enter.py](testcases/tools/komp_enter.py) goes from the title screen into the world, with `menu` as third word from the main menu, after an entry that broke off. [komp_live.py](testcases/tools/komp_live.py) takes its reads of the living game from `komp_live_read.lua` beside it.

KOMP launcher 0.6.0 and pack 0.4.7 · [Contract and verification](testcases/reports/2026-12-24_launcher060_manifest.md). Pack tools/pack050/instructions.json feeds build.py and the eight catalogue variants. pack/cumulative.py derives required operations. SettingsEdit and StageSettings stage one mutable file per group. KompLaunch keeps the profile switches in the receipt. Games.PlayStart constructs the process with those switches, and Verify can migrate a matching legacy receipt. The owner plays the [personal ray build](testcases/reports/2026-12-24_komp_owner_rays.md).

KOMP launcher 0.6.0, the start of the game · `KrinikOblivionLauncher.cs` holds the window and the screens (`RefreshNow` chooses one from the facts, `Relayout` places it), `KrinikOblivionUpdates.cs` the list of releases, the downloads and `Job`, the work in progress, `KrinikOblivionWidgets.cs` the parts that paint themselves and the paper sheets, `KrinikOblivionText.cs` every word in both languages. `KrinikOblivionStart.cs`, new: `GameStart.Look` says what processes and windows of the folder tell about a start (nothing, loading, failed, shown), `StartPlate` is the plate with the ring and «Отмена», `Cyrodiil` takes a line out of `Cyrodiil.txt`. `BeginStart` to `EndStart` in the window drive it by the timer, a worker does the looking. `Komp.Running` in `KrinikOblivionInstall.cs` is the one list of living processes of a game folder, by the real path of the file. The mockup is `design/start.html`, `start.js` holds the lines and the four states, `start.css` the measures.

KOMP launcher 0.5.1 · [Compare and ApplyCore](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/blob/launcher-v0.5.1/KrinikOblivionLauncher/KrinikOblivionInstall.cs) replace first-install destinations by exact relative path. The receipt retains catalog original and optional preinstalled digest separately. RestoreHash selects the actual backup at .komp/originals through upgrades, verification and removal. Preserve both fields in tooling that writes receipts. [Tests](testcases/reports/2026-12-22_launcher051.md).

KOMP from 0.4.5 on: `tools/pack050/build.py` of the private Oblivion repository composes a pack from the published one before it. One row of `FEATURES` is one step with the complete list of files it adds, replaces and removes in Full, `tools/editions.py` brings what both editions share into Fixed Vanilla. `test_build.py` beside it breaks packs on purpose and holds the guard against Lua on a second thread. It needs the game with a Full edition installed, the address table of OBSE64 is read there. `one_thread.py` is the step that makes the Lua of our manager and character saver for each language.

`testcases/tools/komp_session.py` is one guarded game session for a runner of cases: lock, start through Play, the world or only the title, quit, saves back. `komp-mods045/turn.py` is the turn around it: his build out, the candidate in, his build back. `komp-mods045/run.py` leaves one game open and does its cases as single steps, the points of the pairs stand in `shots.json`. `komp-mods045/film.py` films in that open game: a clip whose motion is counted in held frames needs no screen, the clips with the pointer do.

KOMP 0.4.2 on the 0.4.2 branches. tools/pack042/build.py applies the chosen steps to the published 0.4.1 catalogue and refuses any other difference. tools/pack041/mod_versions.py keeps one build counter per own mod in mod_builds.json. The number advances when the hash of the code changes, and a component such as KrinikOblivionChameleon counts apart from its host mod.

KOMP 0.4.1 on the 0.4.1 worktrees. [Selective delivery](researches/oblivion/KOMP_SELECTIVE_DELIVERY.md) goes through tools/pack041/assemble.py, language_probe.add_variants, github/pack/make_manifest.py and release_body.py. In github/KrinikOblivionLauncher, SetupInstall / ApplySettings → BuildUpdate → KompPlanner.Payload → Delta → KompInstall. The same catalogue assigns each localized destination to the text language across voice variants. [End-to-end check](testcases/tools/komp110_extension.py).

Scripts of our plugins, two compilers of one text. [obscript.py](testcases/tools/obscript/obscript.py) is ours and makes the record, [cs_compile.py](testcases/tools/obscript/cs_compile.py) calls the compile function of the running Construction Set and reads the form back, `plugin PATH.esp` holds one against the other before a plugin goes to the stand. [Report](testcases/reports/2026-12-30_coord063.md).

A KOMP game run: [route_stand.py](testcases/tools/komp-scene/route_stand.py) binds an installed build to a protected stand, it generates the host manual19.py and gives a client the checked camera. [play.py](testcases/tools/komp-scene/play.py) sends its lines as requests opNNN.json through that camera, the host passes them to the receiver in the game, [screen.lua](testcases/tools/komp-scene/screen.lua) answers with the whole screen as JSON. [komp_evidence.py](testcases/tools/komp_evidence.py) keeps the passes by the digests of the files. The host closes the game 2100 s after the world is there and takes 500 requests.

The Christmas tree: [verts.py](testcases/tools/komp-tree/verts.py) takes the vertices out of a cooked mesh, [dress_make.py](testcases/tools/komp-tree/dress_make.py) lays 200 things, candles and lights evenly over the outline of the tree with no like neighbours and writes table.lua, dress.lua, gifts.lua and star.lua put them into the open game, [tour.py](testcases/tools/komp-tree/tour.py) films eleven 4K views by one operation, page.py makes the page of the phone. The mod KrinikOblivionChristmasTree takes the same tables.

The generator's probe [native272.cpp](testcases/tools/komp-scene/actor272/native272.cpp) redirects six calls of the game: it gives a creature a record of its own before the factory, its items inside the factory and its looks in Unreal. It is no part of the pack. The remote's channel ([channel_guard.py](testcases/tools/komp-scene/channel_guard.py)) sends one request per game process through a file inbox and holds a `.work/komp_remote/<pid>-<start>.pending` lock until the reply: an `ERROR` reply (an action that started) keeps the lock, so a later call is refused until the game process ends or the agent, having read that the action did nothing, removes the lock (EXP-0707: a refusal is information about the game's state). KOMP visual tests use the [local remote](testcases/tools/komp-scene/actions.lua). [The lake stand](testcases/reports/komp040_chameleon79.md) uses KOMP Test at the sewer gate, first person yaw −45° across the lake or a third-person camera looking at the grille. ReadyItem changes pose. Read the actual socket and camera through gear and verify the image. StatusEffectFix handles the pawn and held actors separately. Temporary diagnostic actions stay out of distribution.

KrinikOblivionCombat (`mods/KrinikOblivionCombat` in branch `feature/combat-mods` of the public Oblivion repository): `combat.cpp` holds the handlers on both threads of the game and the four places it takes by address, two for an arrow and since build 5 two for the quick key of a worn weapon ([bug 206](bugs/206_DONE_komp_quickkey_weapon_stow.md)), `rules.hpp` the arithmetic and the two hand-overs between the threads, `ArrowsInHeads` and `WaitingHits`, without game or SDK, so the offline tests of `tools/pack050/test_combat*.py` can run them. Stand: `testcases/tools/komp-combat`, [run.py](testcases/tools/komp-combat/run.py) is the one command, `cases.py` drives the hero and [more.py](testcases/tools/komp-combat/more.py) holds the steps of the open cases: attacks from hiding, the line on the screen as films, an observer far away, the clips of the release notes. Its steps `lake` and `field` choose the ground, [komp_open_ground.py](testcases/tools/komp_open_ground.py) finds such ground in Oblivion.esm. For reading the executable, beside `komp_exe_read.py`: [komp_exe_virtual.py](testcases/tools/komp_exe_virtual.py) lists the calls through one slot of a vtable, [komp_exe_whole.py](testcases/tools/komp_exe_whole.py) names the start of the function around an address and its direct callers.

The other three native modules of 0.4.3, branch `0.4.3-build` of the public Oblivion repository, read on 23 December 2026. `mods/KrinikOblivionSmartSoulGems/main.cpp` is an OBSE plugin: it replaces the game's function for the charge of an item and keeps charge and wear of a gem in one native float of that gem, wear × 4096 + charge, the size of the soul follows the charge. `mods/KrinikOblivionStealth` took detection, attacks and spells from hiding over from Combat, its `rules.hpp` holds the one curve of the skill. `mods/KrinikOblivionDifficultySettings` writes one value into the game's two damage tables whenever the setting changes, its Lua half shows the stored 0 to 5 as −100 to 100. All three leave the game alone on another build. [Review](testcases/reports/2026-12-23_komp043_review.md).

The sheets with graphs of the notes, README and guide are drawn by `testcases/tools/komp-souls/magic_sheet.cjs`: soul_sheet, how the gems work, and magic_sheet, the altars, both languages, its formulas are those of the two modules and CHECKED holds them against the game. `docs/guide/render.cjs` of the public repository prints the guide of the player out of chapters.json and mods.json, the height of a picture goes by its name in `figureClass`, a soul_sheet takes the page.

Texts of the Full editions, since 22 December 2026, branch `0.4.3-ru-texts` of the private pack: `tools/pack043/texts.py` walks the load order of every Full variant and gives a lost key or text back, also inside compiled messages, `table.py` reads what a player sees from the string tables and translations of MagicLoader, `test_texts.py` runs both on the published pack. [Bug 275](bugs/275_DONE_komp_lost_texts.md).

Voices of the people, since 22 December 2026. [voices.py](testcases/tools/komp-voices/voices.py) puts people down, starts a talk, records the sound of the game alone and names the sound file that was played, [king.py](testcases/tools/komp-voices/king.py) plays the prison of a new game with every line to its end. Both borrow aim and placing from komp-combat/cases.py and the guarded start from komp_run.ps1. In the private pack, branch `feature/voices`: plugin_file.py reads and rewrites a plugin with nested groups, bashed_voices.py and bashed_remaster.py repair the Bashed Patch with it, bashed_audit.py lists what the patch takes back from other plugins ([bug 273](bugs/273_DONE_komp_ru_alt_voice.md)). The open lip sync format is described in the [voice notes](ideas/oblivion/russian-voice-coverage.md). The build of the whole voice pack lies in branch `0.4.3-voices` of the private pack, `tools/pack043/voices/README.md`: lips.py makes the containers, voices.py the sound with every recording once, archives.py gives the old archives the right length for every line, table.py compares the four lengths of all lines, step.py puts everything into the catalogue.

A single 0.5.0 file goes into the owner's installed KOMP build through [komp_install_swap.py](testcases/tools/komp_install_swap.py). The launcher keeps «Играть» only while catalogue, payload, receipt and file agree, so the swap changes all four together. A restore swaps the same file back and leaves other installs alone. Users: [komp_logo_install.py](testcases/tools/komp_logo_install.py), [komp_kill_install.py](testcases/tools/komp_kill_install.py); stand test [komp_install_swap_stand.py](testcases/tools/komp_install_swap_stand.py) (copy of the live files, restores in both orders, drift refused).

> **The INTERNAL map: the project's logical architecture** — the abstraction objects the project's sphere
> works in, their essence, and how they interact. Where `PROJECT_STRUCTURE_EXTERNAL_MAP.md` says *where
> things live*, this says *how the system thinks*. A fresh session reads this to understand the model, not
> just the file layout.
>
> **Adapt the abstractions to the sphere:**
> - *Programming* — modules, interfaces, objects, data structures, data flows, state, protocols.
> - *Science* — hypotheses, variables, models, datasets, methods, inference chains.
> - *Sociology* — subjects, objects, institutions, roles, the relations between them.
> - *Business* — actors, processes, value flows, resources, constraints.
> - …and so on for any sphere. If unsure, describe the domain's nouns and the verbs that connect them.
>
> **Living reference — never DONE-tagged.**

---

## Mods of KOMP written as script text

In the private pack tools/pack050: krinik_gates.txt with krinik_gates.py makes KrinikOblivionGates.esp, krinik_ai.txt with krinik_ai.py makes KrinikOblivionAI.esp, gates_update.py and ai_update.py put them into the four Full variants in place of Nexus 4040 and 2228. testcases/tools/komp_gates50.py on the interpreter komp_gates108.py and testcases/tools/komp_ai53.py run the compiled bytes without the game. [Shift report](testcases/reports/2026-12-31_coord53.md).

The record reader .work/audit65/claude/lib.py unpacks every plugin of a pack in its load order, the last record wins, and keeps the result beside itself under the digest of the catalogue. Until 2 January 2027 that name said only «new» for d45 and «old» for everything else, so check46.py on any other pack answered out of a strange one.

## The core abstractions

| Abstraction | What it *is* (essence) | Responsibility |
|-------------|------------------------|----------------|
| **Pack** | A game build with mods, as a folder: manifest + config + archive library. Somebody's private collection; the engine only visits it. | Owns ALL state. `--root` / `-PackDir` name it. |
| **Manifest** (`modpack.json`) | The pack's declaration: `nexusGame`, `gameExe`, `library`, `mods[]`, optional `engineIni`, `steamEmu`, `packName`, `builtFor`, and for `-Export` `guide`, `extras` (files/folders copied to the bundle root, e.g. wallpapers), `exportConfig`, `shortcut {name, target, icon}` (the bundle's `install.ps1` puts a desktop shortcut to a bundle-root program, the uninstaller removes it; 2026-11-01); per mod `"export": false` — installed by the deploy, left out of `-Export` (dev-only instruments, 2026-10-30); per mod `"engineIni": "<file in its source.folder>"` — the mod's own part of Engine.ini, merged section by section into `engineIni.file` on `-WithEngineIni`, checked line by line by `-Verify`, written alone by `-EngineIniOut <file>` (2026-11-10); `configPolicy {managed[], strip{rel:[keys]}, never[]}` and per mod `playerConfig: true` (the bundle's 'Game config') — the player's settings across an upgrade (2026-11-17, epic 55); `gameCache {dir, names[] with {pak}}` — the copies the GAME makes of every installed pak (Conan: `Saved/ExtractedMods/<pak>-Windows.{pak,ucas,utoc}`): the install journals them as `cache` lines for every NEW pak, `-Restore` deletes them, `-Upgrade` keeps them and deletes only the dropped paks' copies (2026-11-23, issue #16). | Single source of truth for both halves. |
| **Library** | The folder of downloaded archives (`library` key; may be an absolute path outside the pack) plus `_unpacked/` and `OLD/`. | Holds *what is installed*, encoded in the file names. |
| **Archive** | One Nexus file on disk. Its NAME is a record: `<name> <ver> <modId> <ver> <ISO-date> <token>.<ext>`. | Carries mod identity + upload date without any database. |
| **Card** | One file row on a Nexus mod page, read from `dt[data-id][data-name][data-version][data-date]`. | The remote counterpart of an Archive. |
| **Target** | One game installation folder (`targets.json`), validated by `gameExe`. | The deploy destination; several may coexist across game versions. |
| **Mod source** | Either an archive to unpack or a ready folder under `_unpacked/`. Resolved once per action, reused across targets. | Decouples "where it came from" from "where it goes". |
| **CDP session** | One WebSocket to a dedicated debug-port Chrome, tabs as flat sessions. | The only channel to Nexus — it is what defeats Cloudflare. |
| **Oblivion patch builders** (`tools/build-oblivion-charge-patch.py`, `tools/build-oblivion-clutter-patch.py`) | Small TES4 plugin writers for the Krinik Oblivion pack. They read the effective records of named plugins and write one compatibility ESP (`KOMP_ChargeX2.esp`: weapon charges ×2; `KOMP_ValuableClutter_UORP.esp`: Valuable Clutter values on UORP's versions of the 7 shared items), then read it back to verify. The clutter builder reuses the charge builder's reader and writer. | Keep two mods' changes to the same records instead of letting one overwrite the other. |

## How they interact

Game work uses the pack manifest for deploy inputs and [per-mod notes](HOUSE_RULES.md) for verified behavior, run evidence, and reusable commands. The project requires the mod's notes to be read before work on that mod. For areas registered in `.kaif/kaif.json`, the KAIF work-area hook ties each operation to its notes and tracks the open check through handover. The [external map](PROJECT_STRUCTURE_EXTERNAL_MAP.md#entry-points) points to the entry commands and notes.

Two halves, one contract. Neither calls the other; both read the Manifest.

```
Nexus page ──listFiles──▶ Card ──┐
                                 ├──sameFile(upload date)──▶ stale? ──update──▶ Archive in Library
Library file ──parseArchive──▶ Archive ──┘                                            │
                                                                                      │
Manifest.mods ─────────────────────────────────────────────────────────────────┐      │
                                                                               ▼      ▼
                                                        Deploy-ModPack.ps1: Resolve-ModSource
                                                                               │
                                                        ┌──────────────────────┼───────────────┐
                                                        ▼                      ▼               ▼
                                                    Target 1.0.2          Target 1.0.3    %LOCALAPPDATA%
                                                   (copy + verify)       (copy + verify)   (Engine.ini,
                                                                                          written once)
```

**Download path (the whole reason KUMM exists).** `kumm` drives a real logged-in Chrome and issues the
same request the site's own button issues —
`POST /Core/Libs/Common/Managers/Downloads?GenerateDownloadUrl` with `fid` + `game_id` — which returns a
signed CDN URL that a plain `fetch` then pulls. No click emulation, no premium API endpoint.

**Staleness is decided by upload DATE, not version string** (`sameFile` → `stamp`, both sides rounded to
the minute). Authors re-upload files without touching the number, and a mod's header version routinely
differs from its file's version.

**Variant selection** (`pickCard`) picks among several main files (Steam/Gamepass, Capped/plain, presets)
by longest common prefix with the name already in the library, tie-broken by closeness in length;
`--variant` overrides; an empty library falls back to the newest upload.

## Invariants & rules of the model

Framework skill source lives in `.kaif/skills-canonical/`. Use `node .kaif/kaif-core.mjs sync` to regenerate the agent mirrors.

1. **The engine is stateless.** No database, no cache, no config of its own. Everything is re-derived
   from the manifest and the library file names on every run. Adding hidden state breaks the model.
2. **The archive name is the record.** `libraryName()` writes it, `parseArchive()` reads it; the pair must
   round-trip. A renamed archive is an unknown mod.
3. **A download never silently replaces a library file.** `update` writes into `_incoming` and says so —
   swapping a version in the library is the owner's deliberate act.
4. **A target is only a target if `gameExe` exists in it.** Never write into an unvalidated folder.
5. **`Engine.ini` is per-machine (`%LOCALAPPDATA%`), written once per action; `steam_emu.ini` is
   per-target, written on every deploy.** Confusing the two corrupts one install or all of them.
6. **The game is data.** Any hard-coded "Palworld" outside a documented default is a defect — Oblivion
   Remastered must need only a new manifest.
7. **A deploy verifies itself** unless `-NoVerify`; a failed batch action exits 1.
8. **A deploy never writes over a running game and never writes the player's own data.** Deploy and `-Restore` refuse while a process runs from the target folder
   (a build bundle unpacked inside it excepted); `configPolicy.never` paths are refused at the one write door (`Save-Original`). `-Upgrade` (the bundle's
   `install.ps1`) keeps every settings file the player changed since the install (dpkg conffiles rule: `_kumm_backupshipped.json` = what the build wrote;
   aside in `_kumm_player` across the restore of the old build; the build's new version beside as `.krinik-new`; `managed` files — the build wins, the player's beside as `.player-<time>`).

## The graphics module of Krinik Oblivion, who does what

- `tools/pack050/graphics_sliders.py` of the pack repository builds the settings page of the game with our rows, `WAITING` holds back a row nobody has seen work.
- `tools/pack050/graphics_menu.py` puts main.lua, every script it asks for and that page into the catalogue, and `stamp` gives the module its build number.
- `testcases/tools/komp_graphics_models.sh <Scripts>` runs the seven Lua models of the module, whole and with broken copies, no game.

## Alchemy without an end, who does what

- `github/mods/KrinikOblivionHeroLeveling/main.cpp` of the pack repository changes fifteen calls and 26 bytes of the game: the law of a potion, the chain of bottles, the points, the price of a level. `tools/pack050/leveling.py` builds it and lifts the limit in Simple Uncapped Skills.
- `testcases/tools/komp_alchemy_dll.py <folder>` runs the built module beside the code of the game in Unicorn, no game needed. Its cases are those of `komp_alchemy_wrappers.py`, the numbers those of `komp_alchemy_model.py`.
- `testcases/tools/komp_common047.py` is the common run of a release in short starts, `list` names them. It stands on Run of `komp-mods045/run.py`, asks 0.4.6 for the old numbers and every other pack for the new ones, and keeps saves for a later start in `.work/common047/saves`. `komp_common047_fake.py` is its double: one fault for each play, the parser of Lua, names that would hide those of run.py. `komp_travel047.py` and `komp_film047.py` have doubles of their own. Exit 0 green, 1 red, 2 no result.
- `testcases/tools/komp_lost_repairs.py` asks what a plugin that left the pack gave to the mods that stayed, `komp_styles.py` whom a mod of combat styles touches. Both read plugins alone.
- **Four rings, KrinikOblivionFourRings,** `.work/ft_rings/github/mods`, branch `feature/native-rings`, merged into `0.4.7`, works in the game since 25 December 2026, build 4 since 19:52, [first report](testcases/reports/2026-12-25_komp050_four_rings.md), [the composed pack and build 4](testcases/reports/2026-12-25_komp050_t9.md). `rules.hpp` holds the rules without the game, `test_rules.cpp` walks them. `testcases/tools/komp_rings.py` is its stand, it opens one game, does single steps in it and photographs a hand. `komp_rings.py pack on` makes the installed pack what it will be, Redux and its scripts out and the module in, `pack off` brings every file back. The step of the composer is `tools/pack050/four_rings.py` of the pack, before `rings`, tested on the published 0.4.4. `komp_rings_places.py` compares the nine hooked places with the game file. Steps of the stand since then: `keyed` and `quick` for the quick keys, `casts`, `con`, `mark` and `flag` for the achievements, `console` types into the console of the game. TesSyncMapInjector leaves by the row `sync_map`, `tools/pack050/sync_map.py`, MSPR reads Data/SyncMap alone. `quiet` of the stand starts the game without one command of the console, for the achievements. `komp_exe_full.py` prints a whole function with its chained parts. [Plan 83](plans/83_epic82_phase1_native_slots.md).
- `testcases/tools/komp_brew_module.py` and `komp_brew_rest.py` brew in the running game on the hidden desktop, both stand on `komp_brew201.py`, whose double is `komp_brew201_fake.py`.
- `testcases/tools/komp_look047.py` makes the stills of the roads, inns, wayshrines and wells of 0.4.7, seven starts.

## Key decisions embedded in the architecture

- **Chrome over an HTTP client.** Nexus is behind Cloudflare and its `download_link` API is premium-only.
  A real browser on a debug port is the only path that works on a free account without emulating clicks.
  Cost: Chrome must be installed and logged in once. Chrome 136+ ignores the debug port on the default
  profile, hence the dedicated profile in `%LOCALAPPDATA%\nexus-cdp\profile`.
- **Two languages, on purpose.** Node for the network half (zero deps, `fetch` + `WebSocket` built in);
  PowerShell for the filesystem half (native archive handling, ACLs, Windows paths).
- **Engine and pack live apart.** The engine ships publicly; the pack is a private collection with its
  own git. `-PackDir` is the seam; without it the script falls back to its own directory, which is how a
  self-contained pack still works.
- **Zero dependencies, Node ≥22.** No supply chain, no lockfile, no install step.

---

> Keep this in sync with the real logic as it evolves. When you introduce or retire an abstraction, or
> change how they interact, update this map in the same change. File/directory placement belongs in
> `PROJECT_STRUCTURE_EXTERNAL_MAP.md`.

### KOMP review 106

[Actor generation](../OblivionRemastered/plans/132_EPIC_actor_levels.md) owns the full creature and all consequences of its lifetime level. The NPC manager selects populations. The generator assigns a level and must verify every dependent property, including native calculations, gear, loot and consumers in other mods. [Wolf regression](bugs/188_komp_creature_stats.md) shows why the UI and GetLevel alone cannot accept generation. Current Full copies CREA DATA verbatim across levels. Enemy Threat 3.0 reads the target level in the diamond and shows health separately. [Measurements](../OblivionRemastered/researches/132_actor_levels.md).

[Build](../OblivionRemastered/tools/pack040/review106.py) → [LevelingSystem](../OblivionRemastered/github/mods/KrinikOblivionLevelingSystem/build.py) compiles spawn-time fixed variants and linked item lists, preserving the NPC manager's group selection. [CharacterSaver](../OblivionRemastered/github/mods/KrinikOblivionCharacterSaver/main.lua) uses the editor header, PageSwitcher and a separate modal overlay. KCS saves the appearance, date, game origin and a second-camera portrait. [RussianNames](../OblivionRemastered/github/mods/KrinikOblivionRussianNames/main.lua) extends VAltarEditableTextViewModel.ValidCharactersStrings only on the editor name field. [Checks](testcases/TC_komp_character_saver.md).

**The Christmas tree of Bruma.** [Tools](testcases/tools/komp-tree/README.md): depth.lua takes depth pictures of the bare tree → crown.py finds the middles of the branches, seats.npy → dress_make.py seats the candles and hangs the rest, table.lua → ground.lua, under.lua, room.py and grid.py choose a place → gifts_make.py lays its presents → mod_make.py writes all of it into the module. The plugin krinik_tree.py of the private pack takes the same places in the same order.
