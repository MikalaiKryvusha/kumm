# Bug 124 — Svarog: the tutorial «Сумка и вещи» reads «удерживать клавишу клавиша Shift»

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — one dictionary key
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s42`: «проблемы с версткой модального диалога туториала. В который раз замечаю те или ины епроблемы в них.»

## Symptom

The tutorial window «Сумка и вещи» shows the old machine translation: «При перетаскивании нескольких элементов можно удерживать клавишу клавиша Shift чтобы разделить их.» — a doubled word, no comma. (Its layout is bug 145.)

## Done when (observable)

- The window shows our text: «…зажмите Shift, чтобы её разделить. Вместо перетаскивания всегда можно щёлкнуть по вещи правой кнопкой мыши…».

## Evidence

![s42](frames_2026-11-30/s42.webp)

## Cause (code recon 2026-12-05)

Our translation exists for the LOADING-TIP variant of this text (`SvarogsDream/_config/xunity/zz_krinik_gametips.txt:40–41`, key «When dragging multiple items, you can hold the <color=#…>Shift key</color> to separate them…»). The tutorial window carries a different English source (another colour or wording), so our key misses it and the translator pack's machine line wins.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Read the window's exact English: `bash tools/h.sh "dump UI/GamePopUps/GameTips"` with the tip open, or grep the translator pack: `grep -rn "клавишу клавиша" "<game>/AutoTranslator/Translation/ru/Text/"`.
2. Add that exact key with our text to `zz_krinik_gametips.txt`; check the other tutorial windows for the same split (tip key ≠ window key).

## Decisions made without the owner

— filled at closing.
