# Agni frame plan and replay

> **Created:** 2026-12-30 by vision47
> **Parent:** [Agni route](ROUTE_AGNI.md) · [series review](VISUAL_SERIES.md)
> **Status:** [TESTED] Recorded d19 opening and unrelated d20 rejection. The later stages have offline fixture coverage only.
> **Outbound:** coord47 for the run checklist

## Before the visit

Run from KUMM, prepending `.work/ft_vision47/` to `$src` for the separate worktree. The [planner](agni_frames.py) with no run reads only the text needed to print the list. Use `ru` or `en` for the actual game labels. Keep d20 game controls in the operator's own route.

```powershell
$cv = ".work/opencv/Scripts/python.exe"
$src = "testcases/tools/komp-scene"
& $cv -B -I -X utf8 "$src/agni_frames.py" truth ru
& $cv -B -I -X utf8 "$src/agni_frames.py" opening ru --run d19ru46b
& $cv -B -I -X utf8 "$src/test_agni_frames.py" -v
```

| Branch | What to see | Boundary |
| --- | --- | --- |
| opening | 4EA0, 4EA4, 4EA6 and both 4EA2/4EA3 responses | The original offer only |
| setup | QuestAdded 10, update 30, body | A popup may be absent. No invented screenshot |
| inspect | Body focus and the displayed chapel key | No transfer evidence |
| take | Body, visible key and the same list after removal | Check native counts separately |
| control | Speaker, 55E2, 6A68, 55E0 and 55E1 | Hide neither of the endings to fake a negative |
| truth | Speaker, 55E2, 6A68, 55E4, both 6A67 subtitles, completed journal | Independently restored branch |
| comfort | Speaker, 55E2, 6A68, 55E6, both 55E7 subtitles, completed journal | Independently restored branch |

Use the pinned dialogue.csv under `.work/coord30/world30/settlements`, the approved localized setup text, route_agni.py and the visit and dialogue parsers. The setup text falls back to the routes47 worktree while its reviewed copy is pending integration. No network, UI action, game startup, mutation or new capture. While the scene is active the operator alone assesses clarity and any release view under house rule 4.

## After recovery

Append `--run` and the exact closed d20 RU or EN run to the command for its branch. The exception for the historical opening is d19ru46b RU. Read the JSON and open `.work/vision/<run>-<branch>.html` locally. Code 1 flags unavailable evidence, 2 an invalid input. Do not mix branches or reuse an earlier page on error. Source links are private.

- [x] Require complete operation history and verified recovery. Check live menu text and the approved session, pinned build, actor and mapped base, exact ticket, dialogue identity, response choices and subtitle order. The per-branch operator proof still owns native state, key counts, actual sound and independent seeds.
- [x] Use up to three recorded candidates after the reply and before the next request, at most 2.5 seconds. Sharpness only ranks candidates. The original opening also allows an existing full-size view between identical speaker replies with at most the recorded passive action-list observation between them. The operator reads the original. No other frame fills an empty window.
- [x] Six [tests](test_agni_frames.py) passed. The two 3840×2160 stills op028 and op040 and two indexed frames 0625 and 0690 in d19ru46b showed the expected four Russian options by eye. The unrelated diary popup in d20ru47a gave three missing observations and zero candidate decodes. Controls included a different language, actor and obstacle, wrong response, repeated ticket, a changed reply on either side of the still, body visit, branch-specific dialogue and journal fixtures.
- [x] The open English release item at line 164 needs the matching English opening scene. The Russian opening, Reman's body and the ending spoilers do not fill it. The Chapel of Arkay and the Forgotten Chapel outside Chorrol in item 37 are different locations.
