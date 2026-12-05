# Bug 134 — Svarog: hover popups stay on screen after alt-tab or the hub

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S2 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s11`: «Иногда поп-апы сами показываются и не исчезают. На сворачиваниях игры, или после работы с хабом»

## Symptom

A hover card (here the mastery card «Меткий Стрелок … Подробно — окно «Мастерство».») shows by itself and does not disappear — after the game was minimised or after working in the hub.

## Done when (observable)

- A hover card disappears when the cursor leaves its element, when the game loses focus, and when another window opens over it; it never reappears without a hover.

## Evidence

![s11](frames_2026-11-30/s11.webp)

## Cause (code recon 2026-12-05)

`SvarogsDream/src/KrinikUIRework/CardTips.cs:307` hides the card only in `OnPointerExit`. When the game loses focus (alt-tab) or the hub opens on top, no exit event arrives — the card stays; on focus regain the EventSystem may re-send an enter.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Hide on `OnApplicationFocus(false)`, on the hub open, on any modal open; on show, verify the element is really under the cursor.
2. Sweep the other hover popups of our mods (`grep -n "OnPointerExit" SvarogsDream/src/KrinikUIRework/*.cs`) for the same single exit path.

## Decisions made without the owner

— filled at closing.
