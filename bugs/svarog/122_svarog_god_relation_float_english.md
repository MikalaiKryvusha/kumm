# Bug 122 — Svarog: the god-relation change shows «Morana -1» in English

> **Status:** 🔧 fix deployed 2026-12-05 13:48 (dictionary, SvarogsDream `_config/xunity`), waits for the owner's play · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — eight dictionary rules
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s18`: «не локализована строка изменения отношений с богом»

## Symptom

When the relation with a god changes, a floating line over the hero reads «Morana -1» (red) or «Perun +1» (white): the god's name is English and the minus is a hyphen.

## Done when (observable)

- The line reads «Морана −1» / «Перун +1» (Russian name, a real minus) for all eight gods.

## Evidence

![s18](frames_2026-11-30/s18.webp)

## Cause (code recon 2026-12-05)

`KUMM/.work/svarog_decomp/full/DevotionManager.cs:318–322` (`ShowDevotionTextAfter`) calls `popUpSpawner.ShowText($"{god} +{amount}")` / `$"{god} {amount}"` with the enum `CharacterDevotion` (`Perun, Morana, Dajbog, Belobog, OneGod, Mokosh, Svetovid, Veles`). `UIPopUpSpawner.ShowText` (`GameUI/UIPopUpSpawner.cs:309`) writes a `TextMeshPro` — the translator sees it, it only lacks the rules.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Rules per god in `zz_krinik.txt`, e.g. `r:"^Morana \+(…)$"=Морана +$1`, `r:"^Morana -(…)$"=Морана −$1` — numbers by the letter template `[{][{][A-Z][}][}]` (our `InstantTranslate.cs` replaces digits before matching; external map §4); the names from the glossary (`translation/glossary.tsv`), «OneGod» = «Единый Бог».
2. Neighbours: `DevotionManager.cs:251` «+10 god's favors» (same popup) — check it reads Russian.

## Decisions made without the owner

— filled at closing.
