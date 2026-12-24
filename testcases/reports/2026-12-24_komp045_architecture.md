# Review of the code and the architecture, pack and launcher · all three parts read

> **Created:** 2026-12-24 02:20 +03:00 Minsk · part 1 seat docs045, session 881dc0a2 · parts 2 and 3 seat arch045, session f00ca80e, 2026-12-24 02:42 +03:00
> **Parent:** [review of the batch](2026-12-24_komp045_review.md) · [OWNER] 24 December 2026 02:19 Minsk · «Еще одно ревью на чистоту кода и грамотное построение архетектуры сборки и лаунчера»
> **Status:** ✅ read and written, findings 1 to 3 go into launcher 0.5.6, findings 4 to 18 want a plan after 0.4.5. Open: finding 11 is not measured
> **Outbound:** [the short Russian summary](../../reports/komp045_architecture_2026_12_24_ru.md) · stand [komp_arch045.py](../tools/komp_arch045.py) · launcher 0.5.6, order `.work/team045c/launcher056.txt`

## Work

All code that reaches the player or composes the pack, for cleanness and architecture: `github/KrinikOblivionLauncher` 0.5.5, the modules of `github/mods`, `tools/pack040` to `pack050`, `editions.py`, `github/pack`. The measure: PHILOSOPHY.md, house rules 7, 24, 41, 50, 53, 55 and the efficient code guide. A finding has a price, taste is none.

## Contour

Working tree `.work/ft_045`, public 733527b and 8d0a39d. The stand runs the published EXE 0.5.5, digest f40bdc15e0cb, in made-up game folders. No game was started, no code of the product was changed.

## Runs

| Moment | Command | Outcome |
|---|---|---|
| 2026-12-24 02:20 +03:00 | `wc -lc` and `grep -rlF` over the tree | part 1 |
| 2026-12-24 02:36 +03:00 | `python -B -X utf8 testcases/tools/komp_arch045.py` | D1 to D4 as described below, exit 0 |
| 2026-12-24 02:36 +03:00 | `.work/arch045/disk.py`, only reading | who holds the bytes in the folder of his game |
| 2026-12-24 02:37 +03:00 | `.work/arch045/layers.py who` | which old layers of the composer are reached |
| 2026-12-24 02:41 +03:00 | `.work/arch045/dead.py`, `keys.py` | sizes of the parts nobody reaches |
| 2026-12-24 02:51 +03:00 | `komp_arch045.py` once more, at the closing | D1 to D4 as before, exit 0 |

## Checks

Hygiene: NONE.
Functional run: the installer inside the real EXE 0.5.5, four cases on throwaway folders, the reasons it gives were read. The window was not opened.

| Case | Status | Seen |
|---|---|---|
| D1 power cut in an update, then one placed file changes | fail | the way back refuses twice with «Файл Small.esp не совпал с образцом сборки», installation and removal refuse too |
| D2 the receipt is damaged | fail | no way on. Without the whole `.komp` it installs, and after a removal every file of the pack is still in the game |
| D3 two updates and a removal | fail | two older folders held 692 MB for nothing, the last one 346 MB after the removal. Deleting the older ones harmed nothing |
| D4 one settings file changed by the player | fail | update and removal refuse, although the update does not touch that file. After «Проверить» both go through |

## Map on one screen

| Part | Owner of | Leans on |
|---|---|---|
| `KrinikOblivionLauncher.cs`, 3 835 lines | the screens (`Launcher`), the window and its picture (`MetalWindow`), **the log and the timing of everybody** | all others |
| `…Widgets.cs`, `…Setup.cs`, `…Snow.cs`, `…Seasons.cs`, `…Text.cs` | what is drawn and said | `MetalWindow` |
| `…Games.cs` | where the game lies, what stands in it, what «Играть» starts | the receipt |
| `…Updates.cs`: `Feed`, `Delivery.cs` | releases on GitHub, which one is offered, where a piece lies | nothing |
| `…Delta.cs` | the plan of the pieces, the folder of the pack | `Feed.Download` |
| `…Install.cs`: `KompPlanner`, `KompInstall` | what changes in the game, writing it, undoing it | the catalogue and the receipt |
| `…Updates.cs`: `BuildUpdate` | the order of the four above: installation, update, change of edition, repair | all of them |
| `…Updates.cs`: `SelfUpdate`, `…Instance.cs` | the change of the launcher itself, one window | `Feed` |
| `github/mods/<name>` | one change of the game each | `mods/common` for the Mainspring modules |
| `tools/pack050/build.py`, `tools/editions.py` | the contents of a version, what the editions share | the published pack before, 13 files of older layers |
| `github/pack/pieces.py` | what a release uploads and what it takes from earlier ones | the live releases |

## Found

**Heavy, a player meets them. All three go into launcher 0.5.6**

1. **A changed settings file locks the update and the removal.** `KrinikOblivionInstall.cs`, `Compare()`: a file that is not the installed one is a conflict, also when the new version has the same file. 18 files `.ini` and `.toml` lie in the pack, the one of the quest markers invites the player to change it. The refusal comes behind the download, `BuildUpdate.Run`: `RunByManifest` first, `InstallChoice` after it. Simplest: the way «Проверить» goes already, a copy into `.komp/repair-backups`.
2. **Folders of older packs stay for good, and the last one after the removal.** `OfferOldBundle` waits for the argument `--old-bundle`, nobody passes it, and for `pack\modpack.json`, a Conan file. In the game of Nikolai no other file of the game shares 13.6 GB of the folders 0.4.0, 0.4.1 and 0.4.2. **Corrected on 24 December 03:13 by the seat launcher056:** deleting them frees 0.36 GB, the rest has more names in our working folders, [bug 284](../../bugs/284_DONE_komp_launcher_old_folders.md), a removed Full in Russian leaves about 14 GB. No text of the launcher says so.
3. **The advice leads into the next refusal.** `u.incomplete` says «Нажмите «Удалить сборку»», the removal refuses on a changed file. A refused removal says «Сборка не установлена». Nobody names «Проверить».

**Middle, after 0.4.5**

4. **No way back when a file changes after a power cut (D1).** `Undo()` asks every byte before it returns the first one. Only deleting `.komp` by hand helps, and that loses the files of the game. Simplest: the changed file goes into `repair-backups`, the rest goes back.
5. **A damaged receipt is the end (D2).** Unlikely, it is written in one step and flushed. The screen offers «Отзыв» or another copy of the game. Simplest: write it anew from the catalogue in the folder of the pack when every file has its digest.
6. **The window of Conan is still inside.** 13 branches `Skin.On`, 8 of `Paper == null`, 15 methods and classes with 426 lines, `collect_report.cmd`, four fonts nobody embeds. The pictures are always there, so the other side is never drawn. Price: `Relayout()` has 164 lines for two windows, every start writes four lines about missing fonts, 1 352 in the log of this machine, and it starts with «шрифт не найден» for whoever reads a report.
7. **The road of a release as one archive.** No live release has parts, v0.4.0 to v0.4.4 have lists. `Unpack`, `Extract`, `ConcatStream`, `HasZipEnd`, `DeleteParts`, the stop marks, `Ready`, `Beside`, four screens. `BuildUpdate.Run` has 175 lines for three roads. The question for the «whole» archive has its texts and is asked by nobody. Format 2 of the list is alive as long as 0.4.4 can be repaired.
8. **Guards nobody arms.** `Children.Track` is called by nobody, so `AnyAlive` is always false and its two refusals, in `BuildUpdate.Run` and in `UpdateAllowed`, never come. Price: a reader believes in a protection. It is not needed, the installer is no console any more.
9. **Names and borders.** `BuildUpdate` installs, updates, changes the edition and repairs. The log and the timing live in the window class, 160 calls out of ten files, so `Delivery.cs`, «no game files or network calls», leans on the window, and a stand cannot load the installer without it. The start and the end of a job are written four times: `RecoverInstall`, `RemovePack`, `RunJob`, `UpdateLauncher`. Simplest: a class `Log`, one method `Work(stage, action, done)`.
10. **Two answers to «is the game running».** `BuildUpdate.GameRunning` by the name of the process, `Komp.GameRunningFrom` by the folder. With a second copy of the game open the window refuses what the installer would allow.
11. **The installer reads each file several times.** By the code a replaced file is hashed three or four times before and after its place, an unchanged one two to four times. The largest edition has 14.3 GB. NOT MEASURED: count the bytes the process reads (`GetProcessIoCounters`) for an update of 4 KB on the stand. On 12 December 61 operations took 42 to 67 s.
12. **Leavings in `.komp/downloads`.** `ForgetOtherStaging` takes folders `*.staging` only. Pieces of a cancelled release, kept under the digest of its list, folders `.previous-<guid>` and marks `.source` stay. By reading.
13. **Comments against the code.** `Delta.cs`: «BuildUpdate goes on with the parts of the archive», three times, the opposite stands in `Unusable()`. The head of `Assemble` ends in half a sentence. `Updates.cs` speaks of `pack\modpack.json`, PowerShell and 13 GB of Conan. Ten texts of `…Text.cs` are named by nobody: `st.game`, `st.mods`, `st.removed`, `v.removing`, `box.uninstall.ask`, `box.update.placed`, `box.installed`, `box.crash.issue`, `u.not.removed`, `u.partial`.
14. **One swallowed error that matters.** `Inspect()` drops the reason why the receipt cannot be read, without a line in the log. Without a catalogue the game then counts as a clean one. The other empty `catch` of the 31 guard a deletion or an old Windows and are right.
15. **Three of our modules have no home.** KrinikCast, KrinikFourRings and KrinikQuestCompatibility live in `tools/pack040` as `cast190.cpp`, `worn117.cpp`, `four_rings.hpp`, `ring116.lua` and `npc_patch.py`, named after the trials they came from. Price: epic 176 moves KrinikCast and has to dig it out first, the public tree does not show them.
16. **The number of a module has three owners.** The ledger `pack041/mod_builds.json` holds 18 modules and counts by itself. KrinikOblivionHUD has a number by hand in `hud.py`, it was forgotten on 24 December. The altars, the gems, the staves and the quest markers have none. Simplest: five rows more in `mod_versions.py`.
17. **Recipes twice and three times.** The build of a Mainspring library stands in `common/mainspring_build.py`, in the `build.py` of the difficulty and of the slow motion. `Costs` and `Measure` stand twice. The build of every OBSE module lives in `poison.py`. `souls.py` is `plugin.py` once more.
18. **The old layers of the composer.** 11 502 lines from `pack030` to `pack044`, 13 files with 1 744 lines are reached from `build.py`, `editions.py` and `github/pack`. A pack grows out of the published one before it, so the rest can run no more. Price: every search meets four dead answers. Simplest: the 13 files move to one folder, the rest leaves, the tags keep it.

**From part 1, still true:** the check of the game version stands in five modules · every step of the composer decides by itself what «every Full variant» is · the makers of the release texts lie outside of git · `birth_catalogue.py` and `kill_slow_motion.py` are named by nobody · «all 21 places or none» in the names module. **The old launcher in the public tree** is held by one file, `Komp.Launcher.ico`, named in `pack/build-manager.py:53` and `make_res.py`. Move the icon to `art`, then `launcher/`, `build-fixed.py` and `build-local-full.py` can go.

**The repair of 5886, 733527b, read by somebody who did not write it: right.** The order of the quests, a tracked quest that is over, one single quest with a place, no quest at all give the same choice as before. `QuestNames=0` with `OtherQuests=0` gathers nothing now. One thing to look at in the next run: a press asks one quest after another until one has a place, so with a long journal the sum may be felt. The line «key pressed … asked in … ms» shows it.

**Settings that say «off», EXP-0807.** Every setting of 5886 stops its work now. The FPS counter switched off leaves one look every half a second. A Windows without animations leaves the snow four looks a second, a minimised launcher none. Nothing else in the launcher and the modules can be switched off.

## Built well

- The installer. Everything is prepared beside the game, one record before the first change, two renames instead of a replacement, every state between them known to the way back. The stand kills it at seven points of one update, `komp052_shared.py` L14, and the old pack is whole each time.
- What comes from outside is not believed: digests of GitHub, of the list and of the catalogue have to agree, paths cannot leave the folder of the game, a list of an unknown form is refused whole.
- The self-update. The new launcher proves that it lives, otherwise the old one comes back.
- The snow. One timer, small rectangles, a budget that was measured, and it ends itself on an error.
- The modules. Events instead of polling, a check of the version before the first byte, all places or none, a cost line a minute. Combat and stealth keep their arithmetic in files without the game, so it is tested without the game.
- One row a feature in the composer, a second composition with the same bytes, a written reason for every difference of the editions.

## Traces

`.work/arch045`: `disk.py`, `layers.py`, `dead.py`, `keys.py`, `changed.py`, out when the review closes.

## Verdict

**partial** · read to the end: `KrinikOblivionUpdates`, `Delta`, `Delivery`, `Install`, `Setup`, `Games`, `Instance`, `Version`, `SettingsEdits`, `Seasons`, `Snow`, `KrinikOblivionLauncher.cs` but for the painting of `MetalButton` and `CaptionButton`, every module older than 0.4.5, `mods/common`, all sources of 5886 but for the table `ShortObjectives.h`, `hud.py`, `shaders.py`, `build.py`, `mod_versions.py`, `compare.py`.
Read in part: `KrinikOblivionWidgets.cs` without `StatePanel`, `KrinikOblivionText.cs` by its keys and the refusals. NOT read: the bodies of the old layers `pack030` to `pack044`, only who still calls them, and the other steps of `pack050`, they stand in the first review.
Left: finding 11 to be measured, findings 4 to 18 into one plan.
