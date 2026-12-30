# Load group captions and the red reticle

> **Created:** 2026-12-30 by vision47
> **Parent:** [Response-driven automation](../../../PROJECT_HISTORY.md#30-december-2026--game-automation-by-response) · [visual checks](VISUAL_PARTS.md)
> **Status:** [TESTED] Offline replay on 2026-12-30. Live reticle correlation remains open.
> **Outbound:** coord47 for issue 49 and the operator guide

## Reproduce

Run from KUMM. For the separate worktree prepend `.work/ft_vision47/` to `$src`. The [observer](visual_evidence.py) and [checks](test_visual_evidence.py) read the closed archives only.

```powershell
$cv = ".work/opencv/Scripts/python.exe"
$src = "testcases/tools/komp-scene"
$runs = ".work/coord33/runs"
$data = "F:/ai_sandbox/KUMM_TEMP/coord34/d19ru47a"
& $cv -B -I -X utf8 "$src/test_visual_evidence.py" -v
& $cv -B -I -X utf8 "$src/visual_evidence.py" groups "$runs/d1743ruroute45b/rows_expand_1.webp" "$runs/d1743ruroute45b/rows_open_0.webp" "$runs/d1743enroute45d/rows_expand_1.webp" "$runs/d19en46c/rows_open_0.webp" "$runs/d19ru47a/rows_expand_1.webp"
& $cv -B -I -X utf8 "$src/visual_evidence.py" marker "$data/1111.webp" "$data/2266.webp" "$data/2375.webp" "$data/2199.webp"
```

The two inspection commands deliberately include negative examples and return 1. Read the JSON for each frame. Code 0 requires all visible pairs or all red markers. Code 2 stops on invalid or ambiguous input. Pass BGR or BGRA uint8 arrays directly to `inspect` for repeated checks. There are no game, save, input or capture operations.

## Issue 49

- [x] Reproduced the five per-row and child counts for both captures in all four historical runs in `.work/coord45/quality45/release/heading49.json`. Read `HEADING49.md` and `observe49.lua` there for exact model and slot checks. Also verified 47a independently. Each runs folder contains `rows_open_0.webp`, `rows_expand_1.webp` and matching `list_*.txt`. The latter reported five headers and zero then one exact child. The English second blank is identified only by position.
- [x] Cross-checked the 1600×900 layout against the Load icon at full brightness, group arrows, child and three Latin controls. A dimmed list under `choice.webp` still matched the icon shape at 0.996, but had zero bright icon pixels versus 360–368 when visible. Missing controls and a dim overlay return `unknown`. `no_rows` requires the active icon with no visible row evidence, tested by masking the list in memory. An actual empty save history was unavailable.

| Run | First two before | First two after | Observed ink |
| --- | --- | --- | --- |
| d1743ruroute45b | 181, 186 | 179, 181 | both |
| d1743enroute45d | 0, 0 | 0, 0 | neither |
| d19ru46a | 179, 184 | 179, 182 | both |
| d19en46c | 0, 0 | 0, 0 | neither |
| d19ru47a | 178, 183 | 179, 181 | both |

Construct `LoadGroups` once with the approved expanded RU reference. On this fixed unscrolled layout count pixels with RGB at least (200,185,145) at x 420…456, y ±12 about the row centers. Rows start at 201, then 260, 318, 376 and 434. Expansion inserts the child at 260 and adds a row at 492. A zero sample is blank. Require more than 30 pixels, a minimum 6×6 extent and at most 80% fill to reject narrow stripes and solid overlays. Each heading is independent. A single blank gives `mixed`, uncertainty gives `unknown`. Ink cannot establish spelling, font identity or a fix. Check the visible names and bind the actual list and child separately.

## Red reticle

- [x] `RedMarker` takes the 1111 BGR reference. Match the 16×16 glyph at (632,352) in a 72×72 center region on 1280×720. Require normalized correlation ≥0.90, no second peak at that threshold, ±2 px alignment and at least 85 pixels with red exceeding both green and blue by more than 70. This check is independent of the title color, lock and row position.
- [x] Matched 2200, 2266, 2313 (locked) and 1421, 1563, 1667, 2314, 2375, 2444 (raised). Scores 0.973–0.983, 110–119 red pixels. Rejected 0882, 2160, 2199, 2445, 2449 and 2478. In-memory controls include duplicate, neutral, dark, displaced or missing parts, mismatched layout, invalid sizes and clean retry. No neutral-item ownership claim.

```python
from visual_parts import OpenPrompt
from visual_evidence import RedMarker, compare_target, read_color

ref = read_color(chest_reference)
prompt, marker = OpenPrompt(ref), RedMarker(ref)
comparison = compare_target(current_bgr, prompt, marker,
                            expected_prompt="raised_open", stealing=reply["stealing"])
```

The operator must bind the current actor, request, capture and actual UI text together. Compare with the stable `VHUDReticleViewModel:GetIsStealing()` reading. Tests supply simulated strings because the old captures predate that probe. A red marker plus a different positive prompt or a false model flag yields `mismatch`. Missing signs or missing confirmation leave `unknown`. A matching prompt with a red marker and true flag gives `consistent`. No observation implies access or permits an action.

## Cost and scope

- [x] Ten tests passed with isolated Python. One OpenCV thread, one warm-up and 31 timed inspections, median 0.800 ms for the 47a expanded list, 0.752 ms for 46c collapsed and 0.173 ms for the 2266 reticle. Excludes decoding and live capture. The CLI reports file read and decode time separately.
- [x] Historical sources include lossy VP8 WebP. The counts measure decoded archive pixels. Preserve new crops as lossless WebP and compare decoded pixels exactly. The test verifies VP8L and round-trip equality in memory on a real heading and reticle.
