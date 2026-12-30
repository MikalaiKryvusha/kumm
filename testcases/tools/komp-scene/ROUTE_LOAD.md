# Two decisions before loading fru1

The separate test_route_d20.py also reproduces both original decisions from a private copy of d20ru47a, including the complete approved bytes. The live operator used the earlier procedure for that run.

[NOT-TESTED] Live approval through this client. Use the same [protected operator stand](ROUTE_STAND.md), with verified backups, new name and fresh receipt pair. The current host keeps its lease, process, SDK and exact single-load checks. It is the only sender of game input.

Run from the main KUMM root after the reviewed binding. Set the common arguments for this launch only. For other voices or a later build include the corresponding --voice and --catalog-sha options. Use the operator console, Python with -B and the existing profile. The default 240 s timeout is for waiting for a named request. It cannot extend the host deadline. Use --wait 0 for an immediate read or --wait 360 when starting the watcher before Play.

```powershell
$loadTool = 'testcases/tools/komp-scene/route_load.py'
$common = @($run, 'ru', '--copies', $copies, '--sha', $sha)
python -B -I -X utf8 $loadTool labels @common
```

1. The first call watches labels_requested.json. Inspect the returned menu.webp, the actual Load and New captions, PID and session. The client matches both controls to one owner and checks the requested slot, voice, receipt and original F38 response. The language comes from the displayed words. If correct, set $first to this exact decision and run the next command once.

```powershell
python -B -I -X utf8 $loadTool approve-labels @common --decision $first
```

2. This publishes only the title decision, then waits for dialog.txt. An interrupted read can be recovered with the read-only dialog action. Never repeat approve-labels. Inspect choice.webp and the question about loading this game. Check the original Криник slot and the actor. The transcript must have exactly the selected row, actual expansion sequence, matching request ID and the original question bytes, including any trailing space. If correct, set $second to the new decision and submit once.

```powershell
python -B -I -X utf8 $loadTool approve-dialog @common --decision $second
```

3. Wait for the normal single-load record, world hold and proofs. An approval does not prove loading. Review the actor, active HUD and state. No retry on stale, changed, incomplete or ambiguous evidence. A failed publication leaves its exclusive .prepare sibling or the submitted file for investigation. Never delete or replay it to continue.

## Evidence and limits

The title and dialog decisions cover the exact request, observed controls, frame, timestamps, identity and validated prefix. A changed capture invalidates an earlier decision even if the same caption remains. The client checks the live process with the bound menu's Held reader and the existing lease and receipt checks. It writes the verified bytes to an exclusive sibling, flushes, syncs and closes it, repeats validation, then publishes by Windows create-only rename. The waiting host checks the same receiver and SDK again. No approval file is written by a watch action. No image is converted or selected automatically.

Run `python -B -I -X utf8 testcases/tools/komp-scene/test_route_load.py` from KUMM. The original host implementation is in .work/coord45/drinks45/candidates/d19ru47a/manual19.py. Tests use private copies of .work/coord33/runs/d19ru47a and d19en46c, including the English words under ru engine culture. They compare byte-for-byte approvals and cover a swapped image between checks, an old decision, mixed session, repeated or corrupted observations, receipt changes, a missing response, expiry at exactly 240 s and replay refusal. The preserved modification times of labels_approved and approved in d19ru47a equal those of the requests. Do not infer the operator response time from them.
