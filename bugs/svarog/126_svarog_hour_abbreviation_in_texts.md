# Bug 126 — Svarog: the abbreviation «ч.» where the full word fits

> **Status:** 🟡 partly — the loading tip «каждые 24 часа» deployed 2026-12-05 13:48; the three sailing lines open · **Kind:** bug · **Severity:** S3 · **Quick win:** yes for the loading tip; the three sailing lines need plural forms
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s20`: «не нужно тут сокращение в подсказке»

## Symptom

A loading-screen tip reads «…Торговцы пополняют товар каждые 24 ч. За…». The owner: «не нужно тут сокращение в подсказке».

## Done when (observable)

- The tip reads «каждые 24 часа»; no player text of ours abbreviates «час».

## Evidence

![s20](frames_2026-11-30/s20.webp)

## Cause (code recon 2026-12-05)

Our own translation: `SvarogsDream/_config/xunity/zz_krinik_tips.txt:29` («каждые {B} ч.»). The same «ч.» in `SvarogsDream/_config/xunity/zz_code.txt:644, 645` (sailing «займёт {B} ч.») and `:674` («Ещё {A} ч.»).

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. The tip's number is a constant of the game's tip array (24) — write «каждые 24 часа».
2. The three lines with a variable number need the plural (час / часа / часов): our `InstantTranslate.cs` substitution or a phrasing that keeps the number before a form-neutral noun; by `translation/STYLE.md`.

## Decisions made without the owner

— filled at closing.
