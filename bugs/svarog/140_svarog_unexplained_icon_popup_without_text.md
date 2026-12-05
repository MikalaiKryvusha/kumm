# Bug 140 — Svarog: a popup with a picture and two stripes but no text

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no — research first
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s22`: «не понятно, что это появляется, просто картинки, но нет текста. Полагаю, может быть оповещение захода в область, но не уверен»

## Symptom

At night in a forest a blue circle with a picture (a feather or an arrow) and two long translucent stripes appear and fade — there is no text at all. The owner guesses an area-entry notice.

## Done when (observable)

- The notice shows its text (or does not appear if it carries none); the owner can tell what it announces.

## Evidence

![s22](frames_2026-11-30/s22.webp)

## Cause (code recon 2026-12-05)

Hypothesis: one of `UIInfoMessages`' messages with an image (`NewCustomUISuggestionWithImage` — talent, curse, virtue; or the area/city message), restyled by our `SvarogsDream/src/KrinikUIRework/MessageStack.cs`; the text child is empty or hidden by the restyle. Not reproduced yet.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Reproduce: walk at night into a new area; when it shows, `bash tools/h.sh "dump UI/ActionBar/InfoMessages"` — the clone's name and its Text children.
2. Then the fix is in `MessageStack.cs` (keep the text child visible) or a translation key if the text is an empty translation.

## Decisions made without the owner

— filled at closing.
