# KAIF bug: Codex helper handoff loops on the coordinator's root files

kaif-fp: codex-context :: helper-handoff-requires-project-files :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/246

Delivery attempt on 26 December 2026 failed at the GitHub CLI authentication check. No issue was created by this command.
**Autocapture:** KAIF 2.11 · KUMM · programming · Russian · English skills and Russian contour · origin · Codex on Windows · Node 24.15.0 · 26 December 2026
**Dedup attestation:** rg -li 'helper.*hando(ver|ff)|hando(ver|ff).*helper|private handover' bugs/KAIF returned no matches. gh issue list --repo MikalaiKryvusha/KAIF --state open --search "Codex helper handoff" was network-blocked. GitHub connector search for open issues with helper handoff returned none. Searching helper handover found unrelated #93.

## Expected per canon

"Once the handover is saved, the Stop guards let the current thread finish." — .kaif/hooks/README.md. Separate RemoteLLM helper chats can be independent Codex main threads with a private write scope.

## Got in the field

"This closure still needs to save FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md". The helper saved both files in its private directory. The coordinator's STATUS write advanced the shared timestamp. Stop kept requiring a root farewell. The owner stopped the helper manually. Before the fix a disposable two-thread reproduction returned "This closure still needs to save STATUS.md".

## Repro (deterministic)

1. Two separate main Codex threads share one project. The coordinator owns the project status and farewell. The helper owns only a private folder.
2. Trigger the closing threshold, run codex-context.mjs --begin-handoff and write both nonempty handover files in the helper folder.
3. Run --handoff, then Stop twice. The original validator ignores both files. A write by the coordinator can satisfy one or both timestamp checks. Simply redirecting validation leaves the Stop farewell writer able to overwrite the shared message.

## Cost and violated invariant

Owner-work-safety, autonomy and honest-green. Repeated closing turns consume tokens until someone stops the helper. Crediting another thread's writes can corrupt the next session's starting point.

## What in KAIF led to this

The context validator, expedited tool gate and Stop farewell capture all use the project root. Independent helper chats lack the native subagent marker. The deployment has local changes to the cut threshold. The file-scope issue reproduces at the ordinary forced threshold as well.

## Local remediation

KUMM registers the helper role at creation, binds it to the Codex thread, validates a private pair and keeps the helper out of root farewell capture. No title matching. See testcases/tools/kaif_helper_handoff.mjs for the failing baseline and recovery. No change to the framework origin checkout.
