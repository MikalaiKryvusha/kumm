# Release frame selection

> **Created:** 2026-12-30 by vision47
> **Parent:** [House rule 4](../../../HOUSE_RULES_REFERENCE.md#rule-4) · [series review](VISUAL_SERIES.md)
> **Status:** [TESTED] Local page on d20ru47a and d19ru47a. Diagnostic evidence only
> **Outbound:** coord47 for the run report

## Open a selection

From KUMM, use the [catalog](VISUAL_CATALOG.md) and the coordinator's integrated tools. Prepend `.work/ft_vision47/` to `$src` for the separate worktree. No capture, copying images, publication or external resources.

```powershell
$cv = ".work/opencv/Scripts/python.exe"
$src = "testcases/tools/komp-scene"
& $cv -B -I -X utf8 "$src/release_frames.py" d20ru47a d19ru47a
& $cv -B -I -X utf8 "$src/test_release_frames.py" -v
```

Open `.work/vision/release-frames.html` locally. Select an item and inspect the original. Record why a frame works or what is missing. The button prepares a Media line. Copy the reviewed lines to the run report before closing or regenerating the page. The in-page decisions have no server or persistence. Only the operator can judge visibility, lighting, framing and relevance. The page never authorizes release.

## Two separate lists

- [x] [Selection](release_frames.py) reads `.work/coord45/npc45/release/MATRIX13.md` for the 13 gameplay points. It binds observations of known furniture to the applicable release point. Stock furniture, controls, quest context and temporary placement cannot establish a release change. Read actual Load/New labels and the load question from one session. English d19en46c passed despite engine culture ru.
- [x] [Draft inventory](release_gaps.py) reads `.work/ft_060_d16/github/docs/releases/0.6.0.md` pinned at 0b4e8f5aa087c6ef420b7f3d6b508cd15dca204d. Normalize CRLF for the Markdown only. Check every linked file against the Git blob and the local WebP header. Use the same item parser as [the release gate](../komp_notes_media.py) without any network calls. Ignore commented placeholders. Write `.work/vision/release-gaps.tsv` in UTF-8 with language, exact draft line, title and any requested scene and destination.
- [x] Current count 76 items, 38 per language. Six hidden-state reasons. Missing 14 RU and 19 EN. All 31 linked files match, with no unused WebP in media/0.6.0. The only movement is quick_key.webp from 0.5.1 in both languages. The older active-media.json had five more gaps. The two suburbs items and English Clock, Russian text and folded sheet now have media. See `.work/coord45/quality45/release/NEXT.md`, media45.py and the final handoff.
- [x] The page uses a separate link only when a specific draft item and language match an eligible source. A match remains a candidate. The eight RU diagnostic views for point 36 address none of the 33 missing subjects. In particular a chest cannot show Agni at The Broken Barrel in English.

## Evidence contract

Without an operator declaration, all cards are diagnostic. For subsequent runs a producer can provide `.work/vision/<run>.media.json` with run, exact session and receipt from the reviewed labels, profile full, language ru or en, owner_graphics and diagnostic booleans, and ray_op identifying the successful dual assertion before the frame. Only explicit owner settings, no diagnostic override and both ray flags permit normal-quality review. Never override d20ru47a.

Optional marks bind other scenes to exact evidence. Supply a marks array. Each entry has op (integer), reply_sha256 of the original opNNN.out bytes, title, frame (numbered WebP basename) and point. For an exact open release item add line from the TSV. A line outside the gameplay matrix can omit point. The receipt, language, reply, file time and next operation must agree. Cannot override a built-in observation, use a stale image or cross languages. Keep a single source per mark. Revisit only when the player task requires the scene.

## d20 settings and page verification

Read both pair20 receipts, prefs19/current.zip and both retained owner settings archives through the project's read-only unpacker. Before Play the 51 file bodies matched byte for byte, the seven absences and ownership lists matched and the new recipe agreed with the approved receipt. Op001 and op003 checked both Lumen flags. No recognized graphics override in the recorded requests. start20.log records a camera_distance.txt difference and restoration followed by verification of the archives and 901 hashes. This checks recorded evidence only. Hidden or transient runtime changes cannot be excluded. Retained archives rotate. A later baseline cannot prove the original run.

Five checks passed. The two-run page took 1.15 s including startup. Chromium verified all eight original image links, 13 gameplay rows, 33 draft gaps, a diagnostic note and responsive layout at desktop and phone widths. A synthetic normal-quality control alone verified the eligibility branch. No diagnostic source was promoted.
