# KAIF improvement request: diagnose Windows drive-letter case in Codex hook verification

kaif-fp: .kaif/hooks/README.md Codex installation and update :: windows-drive-letter-hook-trust-diagnostic :: v2.10
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/211
**Autocapture:** KUMM, Windows, KAIF 2.10-rc1, Codex CLI 0.174.0-alpha.17, origin tracking.
**Dedup attestation:** `rg -li 'drive.letter|trusted_hash|uppercase drive|case.sensitive.*(trust|hooks)|hook.*drive' bugs/KAIF reports/KAIF_UPDATES` found the KUMM field report. `gh issue list --state all --search 'drive letter Codex hooks'` returned no issues. A search for `trusted_hash` returned the field report [#210](https://github.com/MikalaiKryvusha/KAIF/issues/210) and no standalone request.

## Gap

The Codex wiring instructions tell the agent to review registrations in Settings and run `--alive`. They give no way to diagnose why a standalone Windows query reports `untrusted` after the owner has approved the registrations and a matching VS Code thread has run them.

## Field evidence

After the owner approved the 16 project registrations in VS Code, send one `hooks/list` request to a fresh Codex app server with two `cwds` for the same project, changing only `d:` to `D:`. KUMM returned:

```json
{"lower":{"trusted":16,"untrusted":0,"modified":0},"upper":{"trusted":0,"untrusted":16,"modified":0},"matchedKeysAndHashes":true,"projectHookCount":16}
```

The saved trust keys used `d:`. Both result sets carried the same hook hashes. A fresh Codex thread opened with the approved path spelling returned 16 trusted registrations and `--alive` exited 0. [Field observation](https://github.com/MikalaiKryvusha/KAIF/issues/210#issuecomment-7441065533)

## Proposed change and acceptance check

Add the same-path, two-spelling check to the KAIF Codex wiring instructions. If both queries describe the same registrations and byte hashes and disagree on trust, tell the agent to repeat the live smoke with the exact path spelling of the approved workspace. Have it cite the app-server result and the live `--alive` result separately. The diagnosis must leave Codex's trust state to Codex.

The KUMM reproduction above should point to the path-spelling check. An actually unapproved registration or a changed hash should still direct the user to Codex Settings → Hooks.
