# Review of the code and the architecture, pack and launcher · part 1, the launcher is NOT READ

> **Created:** 2026-12-24 02:20 +03:00 Minsk · seat docs045, session 881dc0a2
> **Parent:** [review of the batch](2026-12-24_komp045_review.md) · [OWNER] 24 December 2026 02:19 Minsk · «Еще одно ревью на чистоту кода и грамотное построение архетектуры сборки и лаунчера»
> **Outbound:** the rest goes to a fresh chat, assignment `.work/team045c/architecture.txt`

## Work

All code that reaches the player or composes the pack, for cleanness and architecture. This part covers the native modules of 0.4.5 and the steps of the composer that were read whole for the review of the batch, and counts over the rest. About 1.6 MB of source remain, more than one worn chat can read.

## Contour

Working tree `.work/ft_045`, public ad00b12. Reading and searches only.

## Runs

| Moment | Command | Outcome |
|---|---|---|
| 2026-12-24 02:20 +03:00 | `wc -lc` over both launchers, `mods`, `pack`, `tools/pack040` to `pack050` | the sizes below |
| 2026-12-24 02:20 +03:00 | `grep -rlF` for the pieces named in finding 2, 3 and 5 | the lists below |

## Checks

Hygiene: NONE, nothing was compiled.
Functional run: NONE, a review by reading.

## Map, as far as it is known

| Part | Owner of | Leans on |
|---|---|---|
| `github/KrinikOblivionLauncher`, 11 601 lines | **the launcher the player has**, 0.5.5 in its BuildInfo | the lists of `github/pack/pieces.py` |
| `github/launcher`, 2 894 lines | an earlier launcher, last commit 11 December, d31f0ed | named by `pack/build-*.py` and `tools/pack030` |
| `github/mods/<name>` | one change of the game each | `mods/common` for the Mainspring modules only |
| `tools/pack050/build.py` | the contents of a version, one row a feature, the check of the whole | the steps beside it, `editions.py`, `pack041/compare.py`, `pack041/mod_versions.py`, `pack043/strings.py` |
| `tools/editions.py` | which differences between Full and Fixed Vanilla are allowed | the finished catalogue |
| `github/pack/pieces.py` | what a release uploads and what it takes from earlier ones | the live releases |

## Found

All of these are «after 0.4.5». None of them threatens a player now.

1. **Two launchers lie side by side in the public tree.** Price: the assignment of this very review named the old one, a reader of the repository does the same. Simplest: read what `pack/build-fixed.py`, `build-local-full.py` and `build-manager.py` still need from it, then take the old folder out.
2. **The OBSE modules repeat their foundation.** The check of the game version stands in 5 modules, the print over bytes in 4, `struct VersionData` in 3, `put()` and `openLog()` in 2 (altars, gems). `mods/common` serves the Mainspring modules only. Price: the next version of the game is a change in five places, and the altars and gems already undo a failed start by two different texts. Simplest: one header `mods/common/krinik_obse.hpp` with version, compare, write, undo and log.
3. **Every step of the composer decides by itself what «every Full variant» is.** 16 steps have an `add` or `apply` of their own, 15 of them ask for the edition themselves. Price: the class of bug 279, a step that forgets an edition, is caught only behind them by `editions.py`. Simplest: one function that places files into the named editions, the steps only give bytes and paths.
4. **The makers of the release texts lie outside of git.** The table of versions, the README and the notes of 0.4.5 come from `.work/main045b/builds.py` and `.work/docs045/*.py`, while `pack041/version_docs.py` and `pack042/notes.py` hold older forms of the same rule. Price: the next release writes them a third time. Simplest: move the working ones to `tools/release_texts`, delete the old two.
5. **Two steps of `pack050` are named by nobody:** `birth_catalogue.py`, `kill_slow_motion.py`. The first belongs to the generator of 0.5.0. Price: small. To be asked before anything goes.
6. **«All 21 places or none» is not quite true.** `KrinikOblivionRussianNames/main.cpp`, `letters()`: when Windows refuses one write in the middle, the places before it stay changed. Harmless, each byte is a repair of its own. The comment has to say so.

**Built well**

- One row a feature with its complete list of files, and a second composition that has to give the same bytes.
- The native modules compare all their places before the first write and stand aside whole on another version of the game. The clock trusts a field only when the function of the game agrees.
- `editions.py` wants a written reason for every difference and refuses a reason nobody needs any more.
- `pieces.py` checks its own list by the rules of the launcher before anything goes up.

## Traces

None beside this file.

## Verdict

**partial** · one third. Not read: the whole launcher, the modules older than 0.4.5, the older layers of the composer. Counts that call for reading there, no verdict yet: 17 empty `catch` in five files of the launcher, 138 marks `[NOT-TESTED]`, `KrinikOblivionLauncher.cs` alone has 3 835 lines. The short version for Nikolai is written when the launcher has been read, half a picture would mislead him.
