# Visual catalog for Oblivion

> **Created:** 2026-12-30 by vision47
> **Parent:** [Plan 91](../../../plans/91_epic88_1_vision.md) · [owner requirements](../../../PROJECT_HISTORY.md#30-december-2026--game-automation-by-response)
> **Status:** [TESTED] Offline build, registration and region replay on 2026-12-30
> **Outbound:** coord47 for integration

## Find an element

[oblivion.json](oblivion.json) is the source. It holds one Russian description per key and a list of genuinely different samples or rules. [oblivion.tsv](oblivion.tsv) is generated in key order. Its four UTF-8 fields are key, screen, description and applicable profiles. No header. From KUMM, prepend `.work/ft_vision47/` to `$src` for the separate worktree.

```powershell
$cv = ".work/opencv/Scripts/python.exe"
$src = "testcases/tools/komp-scene"
$vc = "$src/visual_catalog.py"
rg -i "замок|заперт" "$src/oblivion.tsv"
& $cv -B -I -X utf8 $vc find "сундук"
& $cv -B -I -X utf8 $vc find container.lock
& $cv -B -I -X utf8 $vc build
& $cv -B -I -X utf8 "$src/test_visual_catalog.py" -v
```

Search is case insensitive, folds ё to е and requires all search terms. No hit returns 1. Run `build` once from the original archives to populate or repair `.work/vision/templates/<pixel-sha256>.webp`. It rechecks source hashes, geometry and independent positive and negative evidence. Never commit the local images. Use `tsv` after editing JSON descriptions by hand.

## Observe a region

Reuse one [Catalog](visual_catalog.py) in a worker. Choose the exact UI version, language, native capture size, UI scale and input mode from the current run. Unknown keys and unverified combinations raise an error. Read the indicated rectangle from the same observation. This example assumes a caller-supplied BGR region reader.

```python
from visual_catalog import Catalog

catalog = Catalog()
lock = catalog.part("container.lock", "d19/ru/1280x720/default/keyboard")
x, y, w, h = lock.region
hit = lock.inspect(read_bgr_region(x, y, w, h))
```

The first lookup validates the local WebP and caches the primitive. Inspection accepts only native uint8 BGR or BGRA arrays of the requested size. It returns match, unknown, ambiguous or invalid_frame. A second peak at threshold outside ±2 px is ambiguous. The best peak must meet the specified threshold, offset tolerance and mean absolute color error. A component by itself never establishes the whole screen or authorizes input. Use [the complete prompt and exit checks](VISUAL_PARTS.md) and [the red reticle and group checks](VISUAL_EVIDENCE.md) for those decisions.

## Register a crop

One writer adds the key, screen, Russian explanation, exact profile, reference, positive control, negative control and rectangle. The command updates the named local JSON and its TSV. Use the same key and explanation when adding a verified profile. Matching pixel and rule data share a variant. For a different allowed offset use `Catalog.add(..., offsets=[(0,0),(0,-20)])`. A conflicting declaration fails. Keep the two indexes together and regenerate the TSV if a write is interrupted.

```powershell
$data = "F:/ai_sandbox/KUMM_TEMP/coord34/d19ru47a"
& $cv -B -I -X utf8 $vc --index .work/vision/try47.json add container.lock HUD "Маленький светлый замок под названием сундука указывает, что сундук заперт. Предупреждение о краже находится у прицела." d19/ru/1280x720/default/keyboard "$data/1111.webp" "$data/2266.webp" "$data/2375.webp" --box 607 464 15 17 --pad 96 44 --threshold 0.83
```

## Verified scope

- [x] The [six checks](test_visual_catalog.py) replay 11 keys, 29 key/profile pairs and 17 unique VP8L samples (48,874 bytes). One right arrow from d1743ruroute45b matched d19ru47a and d19en46c, with different offsets. Each source and control has a file SHA-256. Each sample has a decoded BGR SHA-256 and a pixel-exact readback. The historical WebP captures themselves may be lossy.
- [x] [d20ru47a](VISUAL_SERIES.md#d20ru47a-readback) added 11 verified uses of the same pixels. The controls are 0225 and 0230 for the lock, 0230 and 0220 for the prompt pair and red glyph, the collapsed and expanded group for the arrow, and the 1600×900 exit and load dialogs for six exit elements. The d20 1280×720 exit question and English profiles remain unverified.
- [x] Unknown profile, repeated field, conflicting description or rule, changed evidence, negative control, duplicate peak, wrong size, damaged sample and clean rebuild exercised. TSV regeneration matched exactly as UTF-8 text. The grep command returned one container.lock line.
- [x] On one OpenCV thread with 31 warm inspections after one warm-up, median lookup and search took 0.258 ms on the 207×105 lock region from 2266 and 1.169 ms on the 526×113 warning from menu44_confirm. Disk reads and decoding were explicitly forbidden during the cached lock check. These timings exclude capture and gameplay.
