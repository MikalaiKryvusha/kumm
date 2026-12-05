# Bug 137 — Svarog: the compass «?» and the quest arrow are oversized and cover the letters

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s14`: «Когда неизвестно направление по квесту, в компасе слишком огромный вопросительный знак. Нужно меньше и строгим шрифтом»
- screen `s44`: «Стрелка направления на квест слишком большая и некрасивой формы, перекрывает буквы направлений света»

## Symptom

When the quest direction is unknown the compass shows a huge «?» over the letters С and Ю; when it is known, a big crude black arrow covers them too.

## Done when (observable)

- A smaller «?» in our strict font and a slim neat arrow that leave the cardinal letters readable; the owner accepts the look.

## Evidence

![s14](frames_2026-11-30/s14.webp)
![s44](frames_2026-11-30/s44.webp)

## Cause (code recon 2026-12-05)

The compass under the minimap is the game's; the «?» and the arrow are its sprite / glyph. Our `MiniMapArrow.cs` already replaced the hero arrow on the minimap — the same approach fits.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Replace the arrow sprite and the «?» glyph (size, font Manrope) the way `MiniMapArrow.cs` did; mock-up first.

## Decisions made without the owner

— filled at closing.
