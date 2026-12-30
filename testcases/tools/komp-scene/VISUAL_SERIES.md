# Review a closed KOMP run

> **Created:** 2026-12-30 by vision47
> **Parent:** [Plan 91](../../../plans/91_epic88_1_vision.md) · [visual evidence](VISUAL_EVIDENCE.md)
> **Status:** [TESTED] d19ru47a and d20ru47a replays, 2026-12-30
> **Outbound:** coord47 for the run review

## One-command review

Use the [local catalog](VISUAL_CATALOG.md) once installed. Run from the KUMM root with the integrated scene tools or prepend `.work/ft_vision47/` to `$src`. The [reader](visual_series.py) depends on the coordinator's [timing checks](route_timing.py) in the integrated tool directory. Keep both archives closed and their times unchanged.

```powershell
$cv = ".work/opencv/Scripts/python.exe"
$src = "testcases/tools/komp-scene"
& $cv -B -I -X utf8 "$src/visual_series.py" d19ru47a
& $cv -B -I -X utf8 "$src/visual_series.py" d20ru47a
& $cv -B -I -X utf8 "$src/test_visual_series.py" -v
```

Read the JSON and open `.work/vision/d19ru47a.html` locally. Its links point at the original private WebP files. No images are copied or embedded. The report is for the operator only. A successful command can still require human review. A missing match returns 1. Incomplete recovery, crossed identity or unsupported input returns 2. Disregard older output after a failed read.

## Selection

- [x] Validate the contiguous request and response log, identity and recovery in `.work/coord33/runs/<run>`. Classify actual reply content. The menu and exit screenshots must fall within their operations. Check list captures against their five-group observations. For other phases read `F:/ai_sandbox/KUMM_TEMP/coord34/<run>/time.txt` once. Align recorder time with three original file timestamps, then use binary search. Require the candidate file time on or after the reply, before the next request and within 2.5 seconds. File times include capture and encoding delays.
- [x] Compare at most three nearby frames per phase. Select the strongest minimum score across the expected elements. Score the quest header, title and Continue against 0882. Use the independent d19ru46b System page, all six catalog exit parts, the confirmed prompt layout and red reticle. Select the sharpest center area for a corner view and mark it for human review. No movement, clicks, save reads or video scan.
- [x] Eleven regression checks cover both series, missing windows, unrelated controls, invalid clocks, mixed runs, unsupported profile, retry, original links, ticket binding, model state and absence of embedded pixels.

## d19ru47a readback

One local invocation took 0.803 s including interpreter startup, 0.461 s inside the tool. A single OpenCV thread decoded 24 candidates from 2,527 indexed frames, four named menu images and three fixed reference captures. One of the latter is frame 0882 of the same recording. The local sample store supplies the other small templates. Compared with locating each of the 12 phases separately, one batch command replaces 11 separate lookups. No timed manual baseline or live gameplay speedup is claimed.

| Evidence | Selected source | Limit |
| --- | --- | --- |
| Load list, before and after | rows_open_0, rows_expand_1 | Ink and count only |
| op005 quest | 0959 | The engine text was truncated. Checked header, title and Continue visually |
| op009 original chest | 1111 | Also the prompt template. No independent proof from that frame |
| op013, 016 and 018 crate | 1421, 1562, 1669 | op016 has incomplete HUD evidence |
| op020 corner | 1762 | Placement needs review |
| op025 and 029 preview | 2266, 2377 | Distinct visible prompts, no activation proof |
| op033 and 035 | menu44_page, menu44_confirm | Page and exit warning only |

Ten visual observations and two review candidates. The operator still verifies identity, actual interaction, object transfers and the suitability of any media separately.

## Bound operations and incomplete evidence

Read the [game route](GAME_ROUTE.md) alongside each report. The parser consumes the original Lua request and JSON-decoded reply. It validates one ticket per operation, the expected event and the final end marker, then calls the same target and popup parsers as the operator. The target checks apply to the observed references and mounted bases for the two chests and the crate. A different focus, a mismatched hit, a changed HUD or a missing reticle confirmation remains an issue. The native memory checks of the running game are separate.

QuestAdded requires the recorded quest label, heading and Continue button. Bind the continue request to the last observed signature, the submission to that layout and disappearance to the same layout after submission. A missing follow-up never proves closure. The independent fixture exercises these paths without contacting a game. The test command also requires Lua and the operator's test fixtures.

The JSON includes status counts, per-operation candidates and time relative to the reply, response states, issues, the median recording interval and intervals longer than twice that median. A negative offset can occur for a named menu snapshot taken while the operation is still executing. Only files near relevant requests are checked for presence, timing and readability. A gap in recording times does not imply a deleted frame. In d19ru47a the median was 0.5109 s. Nine intervals exceeded twice that duration. The largest was 2.214 s from 0602 to 0603. No file was missing in the sampled windows.

The tool returns 1 for an evidence issue as well as a missing match. This covers repeated tickets, stale signatures, unexpected states and missing candidates. A review candidate remains a human decision. An unsupported profile, a nonmonotone index or a failed recovery check prevents the review.

## d20ru47a readback

The one-command review took 0.494 s including startup and 0.177 s inside the tool. Five candidates from the 430-frame index, four named images and three fixed references produced seven visible phases in one command. This replaces six separate lookups if each phase would have been found individually. The time series had 56 intervals over twice its 0.5888 s median. No evidence file was missing in the selected windows.

Read `.work/vision/d20ru47a.html` and the JSON. Status 1 is expected for this run because op012 explicitly returned console unavailable. The five bound responses preceded it.

- op005 through op007 gave visible, submitted and absent on the same layout. Frame 0217 showed the quest and Continue 256 ms after the read response.
- op009 focused 6F002138 with a matching first hit, a lock and stealing=true. Frame 0225 showed the locked chest and the red reticle at +79 ms. Op011 focused 6F00303A with a matching hit and stealing=true. Frame 0230 showed the raised crate prompt and red reticle at +1143 ms. Confirmed both by eye. The visual lock and theft warning are independent. This evidence does not establish a transfer.
- The two group captions had ink (180,182) then (178,181). The named System page and exit warning passed. An unavailable or incompatible candidate yields «кадр недоступен» without borrowing from the next operation.
