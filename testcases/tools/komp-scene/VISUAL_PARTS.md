# KOMP saved frame checks

> **Created:** 2026-12-30 by vision47
> **Parent:** [Full d19 visual plan](../../reports/2026-12-30_coord47.md#automation) · [owner requirements](../../../PROJECT_HISTORY.md#30-december-2026--game-automation-by-response)
> **Status:** [TESTED] Offline replay on Full RU d19 on 2026-12-30. No live operation.
> **Outbound:** coord47 for the automation guide and shared results

## Use

Run [visual_parts.py](visual_parts.py) from KUMM, outside the game thread. The examples use the integrated location. For the vision47 worktree prepend `.work/ft_vision47/` to `$src` only. Keep the two archives read-only. Templates are extracted once from trusted frames and kept in memory.

```powershell
$cv = ".work/opencv/Scripts/python.exe"
$src = "testcases/tools/komp-scene"
$frames = "F:/ai_sandbox/KUMM_TEMP/coord34"
$data = "$frames/d19ru47a"
$runs = ".work/coord33/runs"
& $cv -B -I -X utf8 "$src/visual_parts.py" prompt "$data/1111.webp" "$data/2266.webp" "$data/2375.webp"
& $cv -B -I -X utf8 "$src/visual_parts.py" exit "$runs/d19ru46b/menu44_confirm.webp" "$runs/d19ru47a/menu44_confirm.webp"
& $cv -B -I -X utf8 "$src/visual_parts.py" --first exit720 "$frames/d19ru46b/0970.webp" "$data/2477.webp" "$data/2478.webp" "$data/2479.webp"
& $cv -B -I -X utf8 "$src/test_visual_parts.py" --replay -v
# Only with the game lease FREE
& $cv -B -I -X utf8 "$src/test_visual_parts.py" --bench -v
```

[Tests](test_visual_parts.py) without flags exercise synthetic layouts only. Replay needs both archives. The benchmark includes replay and adds the expensive full-frame control. The local environment uses OpenCV 4.14.0 and NumPy 2.6.0.

Each JSON line reports a frame, kind, component scores, runner-up, offsets in pixels, mean absolute grayscale error and timings. In batch mode exit 0 means every input gave a positive observation, 1 means at least one unknown. With `--first`, pass fresh frames in capture order. It stops on the first positive observation and returns 1 if none appeared. Ambiguity, bad input or wrong dimensions stop either mode with code 2. A failed read requires fresh data.

For repeated checks import the module in the worker and keep the screen instance. Given a fresh gray, BGR or BGRA uint8 array, call `screen.inspect(frame)`. Only the small regions of a color frame are converted. Do not write WebP and read it back for this path.

```python
from visual_parts import OpenPrompt, ExitQuestion, read_frame

prompt = OpenPrompt(read_frame(chest_reference))
question = ExitQuestion(read_frame(exit_reference))
result = prompt.inspect(current_bgr)
```

These methods observe pixels only. The caller must establish frame freshness and independently check the live response, actor, text and widgets. A score, observation or exit status never grants permission to interact. There are no clicks, waits, retries of actions or game calls here.

## Decision rules

- `prompt` requires exactly 1280×720. Use 1111.webp from d19ru47a. The lock, E glyph and Open label have (x, y, width, height) of (607,464,15,17), (600,506,17,22) and (621,509,63,18). `locked_open` requires all three in place. `raised_open` requires E and Open both 20 px higher and a lock score below 0.70. This describes the row. It says nothing about ownership, access or object identity. Losing the lock alone yields `unknown`.
- `exit` requires a native 1600×900 menu capture. `exit720` requires its own native 1280×720 recording reference. No resizing. `exit_question` requires both lines of the question, both lines about losing unsaved changes, Yes and No. A reference is checked for geometry, contrast and duplicate peaks. The operator verifies its meaning.
- Search each box with OpenCV TM_CCOEFF_NORMED over offsets ±96 px horizontally and ±44 vertically. The local duplicate check covers that range only. Ignore adjacent samples within two pixels of the peak. A second peak at threshold or above is `ambiguous`. Accepted offsets must lie within ±2 px of the expected positions. Prompt threshold 0.83, maximum mean absolute error 32 gray levels. Exit threshold 0.95, maximum error 12. This extra check rejects fades that retain high correlation. Recalibrate with separate controls for other builds, languages or layouts.

## Offline evidence

Functional run on 2026-12-30 with [coord47's archived game frames](../../reports/2026-12-30_coord47.md#opencv).

- [x] 2266 matched all three chest parts at zero offset and scores above 0.997. Frames 1421, 1563, 1667 and 2375 showed the raised pair at (0,−20), minimum E score 0.878. 0882, 2160 and 2449 were unknown. The observed boundaries were 2199→2200 absent to chest, 2313→2314 chest to crate and 2444→2445 crate to a partly obscured prompt. The last image was rejected.
- [x] d19ru47a/menu44_confirm.webp matched d19ru46b. The load question choice.webp scored 0.979 and 0.978 on its two labels but was rejected, as was menu44_page.webp. Using the separate recording profile, 2477 was the menu, 2478 was a translucent transition and only 2479 matched. The first-response path stopped there.
- [x] Hygiene and replay passed all 11 tests with `-B -I -X utf8 --bench`. Controls cover duplicate glyphs, dropped components, shifted elements, malformed input, bad references, foreign resolutions, a fade, retry and equivalent gray, BGR and BGRA outcomes. No assertion about live frame age, FPS or input latency follows from the replay.
- [x] One OpenCV thread, game lease FREE, one warm-up then nine timed samples per operation. Medians in milliseconds. Read includes WebP decoding. Full uses the same templates and classifier over the entire grayscale frame. The speedup compares searches only.

| Capture | Read | Small gray | Small BGR | Full gray | Speedup |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2266 | 10.179 | 0.794 | 0.817 | 43.478 | 54.8× |
| menu44_confirm | 6.505 | 3.510 | 3.803 | 143.664 | 40.9× |
| 2479 | 5.676 | 3.413 | 3.282 | 88.732 | 26.0× |

After bounding the search, reading the file was the largest remaining cost. Reusing the decoded color frame removes that step. Keep full search for comparison only.
