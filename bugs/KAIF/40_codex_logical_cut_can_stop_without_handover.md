# KAIF bug: Codex can stop after its logical cut without starting the handover

kaif-fp: framework/hooks/codex-context.mjs :: logical-cut-stop-without-handover :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/233
**Autocapture** (from `.kaif/kaif.json` + update receipt): KAIF 2.11 stable · KUMM · programming · ru · origin · Codex · Windows · Node v24.15.0.
**Severity:** S2. The owner had to prompt the agent to close after the active work reached a cut.
**Dedup attestation:** `rg -ni 'logical cut|80.?.*85|handover.*stop|premature.*stop' bugs/KAIF` and `gh issue list --repo MikalaiKryvusha/KAIF --state open --search 'Codex context logical cut'` plus `--search 'Codex context closure'` found no matching ticket. #188 concerns premature winding down at the warning in a Claude deployment. #227 concerns the refresh timer.

## Expected outcome from the owner

After the agent reaches a verified logical cut in an interactive Codex thread, it starts the handover itself when continued work is deferred by the context policy. The owner should not have to prompt it to bridge the interval between the logical-cut stage and automatic soft closure. The owner asked «почему чат открыт? 84%. Закрывать пора» and «ты сам это должен делать!» on 2026-12-10 at 19:54–19:55 +03:00.

The current documented Codex thresholds are 75/80/85/90/95, corresponding to warning, logical cut, soft closure, expedited and forced closure. This report concerns the ordinary Stop path after the cut. The documented 85% signal fired in this thread.

`[OWNER]` 2026-12-10 19:59 +03:00: «да, если бот сам останавливается выше 80% контекста, то можно начинать мягкое закрытие чата». The exception applies when the agent would otherwise end the turn on its own at a completed cut. The existing 85% signal continues to act as the automatic threshold.

## Got in the field

After the agent installed and verified the charge patch, committed the mod cards and saved the next-chat priority, it returned an ordinary final response with the chat still open. On the owner's next prompt the manual measurement printed:

```text
KAIF Codex: 697717 / 828400 tokens (84% used); 130683 remaining. Bring the current work to a logical cut.
```

At the next threshold in the same thread the live hook printed:

```text
KAIF Codex: 706079 / 828400 tokens (85% used); 122321 remaining. Start $end-chat-soft now.
```

## Repro

1. Use an ordinary interactive Codex thread with the KAIF hooks working and the autonomous loop disarmed.
2. Bring the context into the logical-cut band below the soft-close threshold, for example around 84%.
3. Finish the current slice, update STATUS and commit. Let the turn reach Stop with neither a recorded closing state nor a begun handover.
4. The hook allows the turn to finish without scheduling a handover. Sending another prompt can eventually raise usage over 85% and cause the normal soft-close signal.

## Cost and violated invariant

The owner had to restart the conversation to ask why it had paused and tell the agent to close. The affected invariant is autonomy at the context handoff boundary.

## What in KAIF led to this

The Codex `Stop` handler sends a continuation at the soft-close threshold, when handover has begun, or when the thread has an armed loop. Otherwise it clears its message and returns `{}`. The current implementation has no way to carry an attained logical cut in an ordinary interactive thread into a pending handover. The separate status guard checks whether the handover document is fresh. It does not own context transitions.

## Local remediation

Opened the field closure after «Закрывать пора». The local KUMM hook now requests and records soft handover when an ordinary interactive Stop would finish above 80%. The manual measurement recognizes that handover. The 85% automatic signal, armed loop behavior and explicit owner stop retain their existing paths.

`node tools/test-codex-logical-cut.mjs` feeds isolated Codex transcripts to the installed hook. Before the fix, a Stop just above 80% returned `{}`. After the fix, the cases for exactly 80%, just above 80%, an armed loop, explicit stop and 85% passed. Codex client observation in a fresh thread remains to verify.
