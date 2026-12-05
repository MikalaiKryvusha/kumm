# Bug 139 — Svarog: skill-up and attribute-up plates: cramped, different, over the minimap

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no — a design decision (mock-up first)
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s19`: «Не лучшим образом помещается название атрибута при его повышении»
- screen `s32`: «плохо помещается надпись повышенного навыка»
- screen `s37`: «Повышения навыков и атрибутов выглядят по-разному и в разном месте экрана расположены. Нужно унифицировать и красивыми сделать.»

## Symptom

Attribute up «7 Сила» (cards icon, red strip) and skill up «9 Алхимия», «20 Колющий» (teal strip) look different and appear in different places; the text is jammed at the strip's right end; «20 Колющий» is drawn over the minimap and the compass with a dark rectangle behind.

## Done when (observable)

- One plate look for skills and attributes, in one place that covers no HUD element, the text centred with even padding — accepted by the owner's eye on a KUIPS mock-up (rule 34) and then by frames at 720p, 1080p, 2K, 4K (rule 17).

## Evidence

![s19](frames_2026-11-30/s19.webp)
![s32](frames_2026-11-30/s32.webp)
![s37](frames_2026-11-30/s37.webp)

## Cause (code recon 2026-12-05)

Two game prefabs: the attribute message and `UISkillUp` (skills); our `SvarogsDream/src/KrinikUIRework/PopupLook.cs` gives them one appear animation and `SvarogsDream/src/KrinikUIRework/Popups.cs` moves the «plates on the right» — neither aligns the text or chooses a common place.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Mock-up in KUIPS: two or three variants of one plate (place, size, typography) — the owner picks (taste class).
2. Then one component that restyles both prefabs; a stand case per resolution.

## Decisions made without the owner

— filled at closing.
