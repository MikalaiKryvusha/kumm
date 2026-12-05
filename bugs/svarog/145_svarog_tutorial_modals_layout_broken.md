# Bug 145 — Svarog: tutorial windows: OK button, checkboxes and glyphs overlap the text

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no — one layout for all tutorial windows
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s27`: «Очередной диалог туториала со сломанный версткой»
- screen `s31`: «плохая вёрстка диалога туториала, кнока ОК вылезла за границу»
- screen `s42`: «проблемы с версткой модального диалога туториала. В который раз замечаю те или ины епроблемы в них.»
- screen `s45`: «туториал_диалог_перекрывает_наш_худ_и_в_нем_иконки_не в скобках»

## Symptom

Tutorial windows break in several ways: «Настройки игры» — checkboxes and «?» on top of the labels, OK on the last row; «Страница Мастерства» — OK past the right border; «Сумка и вещи» — OK over the body text; «Добыча» — the window covers the HUD hero card, and the mouse glyph lands outside its brackets over «мыши». The owner: «В который раз замечаю те или иные проблемы в них».

## Done when (observable)

- Every tutorial window: the title, the body (auto height), the option list (labels and toggles in two columns), the footer row («Советы N/M» and OK) — nothing overlaps; the window stands above the HUD; the key and mouse glyphs sit inside the text. Checked on all tutorial windows (`UI/GamePopUps/GameTips/*`) at four resolutions.

## Evidence

![s27](frames_2026-11-30/s27.webp)
![s31](frames_2026-11-30/s31.webp)
![s42](frames_2026-11-30/s42.webp)
![s45](frames_2026-11-30/s45.webp)

## Cause (code recon 2026-12-05)

`SvarogsDream/src/KrinikUIRework/Tips.cs` restyles `UI/GamePopUps/GameTips/<N-Name>` but keeps the game's absolute positions of the OK button, toggles and glyphs, made for shorter English texts and other fonts.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. One vertical layout (VerticalLayoutGroup + ContentSizeFitter) for all tutorial windows in `Tips.cs`; glyphs as inline TMP sprites; the window centred above the HUD.
2. Close the class by the list: walk every `GameTips` window by the remote (`active UI/GamePopUps/GameTips/<N> 1`) and record each in the case set.

## Decisions made without the owner

— filled at closing.
