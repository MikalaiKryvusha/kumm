# KAIF bug: canonical skill migration crashes on a directory link

kaif-fp: .kaif/kaif-core.mjs migrateLegacyCanonical :: directory-link-read-as-file :: v2.10
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/209
**Severity:** S2
**Autocapture:** KUMM, Windows, Node v24.15.0, installed 2.9 to tag v2.10-rc1, bootstrap, ru, origin, Codex.
**Dedup attestation:** `rg -li 'EISDIR|junction|legacyCanonicalFiles|symlink' bugs/KAIF` found no matching ticket. Origin issue searches for `symlink` and `EISDIR` found no matching issue.

## Expected

The canonical move preserves third-party links in `.claude/skills/` and completes migration of the regular KAIF skill files.

## Observed

The sandbox loader exited 1 after `+ wrote .kaif/update-journal.json`.

```text
Error: EISDIR: illegal operation on a directory, read
    at readFileSync (node:fs:471:19)
    at migrateLegacyCanonical (.../.kaif/kaif-core.mjs:1144:19)
```

## Reproduce

1. Copy a KAIF 2.9 project on Windows. Create a temporary directory with a `SKILL.md` and link it into `.claude/skills/` with `New-Item -ItemType Junction -Path .claude/skills/repro-external-skill -Target <absolute-directory>`.
2. Extract the loader from the `KAIF.md` at tag `v2.10-rc1` and run `node KAIF-LOADER.mjs --lang ru --source https://raw.githubusercontent.com/MikalaiKryvusha/KAIF/v2.10-rc1/dist`.
3. Check the exit code and `.kaif/update-journal.json`. The field repro used a local copy of that tag's SHA-256-verified assets plus the matching 2.9 baseline via `--baseline`.

## Cause and field recovery

`legacyCanonicalFiles` recurses into directory entries and adds all other entries to a file list. For a Windows directory link, `Dirent.isDirectory()` is false and `Dirent.isSymbolicLink()` is true. `migrateLegacyCanonical` then tries to read the link target with `readFileSync`.

The live pass temporarily moved the six link entries out of `.claude/skills/`, ran the same verified release, and restored the entries in a `finally` block. `readlinkSync` and `node tools/skill-packs.mjs check` confirmed the original targets. The pinned release core retained the published hash.
