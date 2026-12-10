# KAIF bug: a Node flag lets a stale installed copy clear source test debt

kaif-fp: framework/hooks/test-after-code.mjs :: stale-copy-clears-source-debt :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/231
**Autocapture** (from `.kaif/kaif.json` + update receipt): KAIF 2.11 · KUMM · programming · ru · origin · Codex · Windows · Node v24.15.0.
**Severity:** S2. A false test receipt can hide an untested change.
**Dedup attestation:** `rg -ni 'test-after-code|test debt|basename|identical installed' bugs/KAIF` found the original feature request, #16. `gh issue list --repo MikalaiKryvusha/KAIF --state open --search 'test-after-code basename'` returned no matching issue. The v2.11 field report #230 and requests #223 and #224 describe different behavior.

## Expected per canon

The v2.11 update news credits “a successful direct execution of a byte-identical installed copy at a known framework path.” Changes in the source file still require a test when a different installed copy runs.

## Got in the field

The child printed `stale installed copy` and exited 0. With `node --no-warnings sample.mjs`, the installed hook printed `KAIF testing: a run counted for framework/hooks/sample.mjs; read its result and compare it with the expected; no code is waiting for a run.` It removed the entry. With `node sample.mjs`, the same child output left the debt intact. Both the writer and an independent reviewer reproduced this with the released hook.

## Repro

1. In a scratch root, write `{}` to `.kaif/kaif.json` and `installed/.kaif/kaif.json`. Set `.kaif/test-debt.json` to `{"debt":{"framework/hooks/sample.mjs":{"kind":"code","at":"2026-12-10T10:00:00Z"}},"waivers":[]}`.
2. Put `console.log('changed source')` in `framework/hooks/sample.mjs`. Put `console.log('stale installed copy')` in `installed/.kaif/hooks/sample.mjs`.
3. Use `installed/.kaif/hooks` as the working directory. Execute `node --no-warnings sample.mjs`.
4. Feed the installed v2.11 hook a `PostToolUse` event with `tool_name: "Bash"`, `cwd` set to the absolute scratch root, a nonempty `session_id` and `turn_id`, and `tool_input` carrying `command: "node --no-warnings sample.mjs"` and the absolute `workdir` from step 3. Use the actual exit code and stdout as `tool_response.exit_code` and `tool_response.output`.
5. Read the notification and check the ledger. Repeat with the original ledger and `node sample.mjs` as a control.

## Cost and violated invariant

The source can remain untested while the ledger reports zero debt. The affected invariant is honest-green.

## What in KAIF led to this

The installed-copy matcher skips a command whose first argument is a flag. Accounting then falls back to `runsFile`, which skips the flag and accepts a basename match without comparing the resolved file's identity.

## Local remediation

The KUMM update keeps the released hook. The fixture uses a framework origin source path and neither of the parked KOMP scripts had its debt cleared.
