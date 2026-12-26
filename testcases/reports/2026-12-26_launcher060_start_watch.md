# Launcher 0.6.0 · when the game window has a picture

26 December 2026 Minsk, Full RU combined25 bf1faf29d40e, launcher 7bc6d983. Three guarded starts on the hidden Windows desktop. No reboot or cache eviction. The first cache state is unknown, the next two launches are repeats. No visible desktop comparison, as agreed with coordinator 15.

Seconds from dispatch of the Play button click. Widget means the remote found Continue in the tree. Picture is the completion of the first successful non-black client capture, an upper bound on the actual first frame.

| Run | Loader exit 0 | Visible input helper | UnrealWindow | Black sample | First picture | Widget | Max poll gap |
|---|---:|---:|---:|---:|---:|---:|---:|
| sw15a | 10.876 | 22.492 | 30.069 | 30.121 | 39.021 | 40.669 | 59.41 ms |
| sw15b | 10.017 | 18.724 | 26.024 | 26.132 | 32.780 | 34.431 | 48.43 ms |
| sw15c | 10.639 | 19.519 | 25.862 | 25.977 | 30.914 | 32.454 | 45.78 ms |
| lineB15 | 16.481 | 31.477 | 41.851 | 42.002 | 49.044 | 50.646 | 71.56 ms |

**Visible menu correction.** On inspection the first three menu.webp frames still showed the title prompt even after Continue was present in the widget tree. These runs establish the first picture and the widget event. They cannot establish the exact time at which the whole menu became visible. The additional lineB15 run on the same launcher and installation shows all buttons on a second capture saved by +53.028 s and then loaded the save. See .work/coord15/start_watch/menu-check.jpg and the original .work/sliders8/runs/lineB15/menu.webp. The upper bound from the file write includes encoding time.

The earliest visible helper class was UAC_InputIndicatorOverlayWnd, initially zero-sized. It and UAC Input Indicator became 150 × 150. The game created one visible UnrealWindow with title “The Elder Scrolls IV: Oblivion Remastered” followed by two spaces. Rectangle (0,0)–(3840,2160). It remained present to the menu. No separate visible splash, console or UE4SS top-level window was observed in the game-folder processes. EpicWebHelper processes appeared later. Foreground was NULL on the private desktop. No visible desktop or occlusion inference follows.

For window creation, match the shipping PID, class UnrealWindow, visible, no owner, positive client size, neither minimized nor cloaked. IsHungAppWindow was false even during black frames. The loader exit and main thread state are earlier signals. For picture readiness, test actual pixels off the UI thread after that window check. Here a successful PrintWindow client capture with over 1% of sampled interior green values above 12 separated black from the title image. Inspected all three first frames, each showing the armored figure in front of fire. This threshold is specific to these takes. A blocked or unsupported capture is unknown. A hidden desktop cannot prove that a player sees an unobscured window.

## Reproduction and limits

Use [komp060_start_watch.py](../tools/komp060_start_watch.py) from a hidden guard. The driver in .work/coord15/start_watch/run.py stages the pinned launcher beside the game, records UTC ticks immediately before BM_CLICK and uses the existing 64-file save guard. For example, from the project root with the game closed, correct environment and machine lock, use a fresh name with `python -B -u -X utf8 .work/coord15/start_watch/run.py NAME`. Inspect `python -B -X utf8 testcases/tools/komp060_start_watch.py report .work/coord15/start_watch/NAME`. Per-run evidence includes events.jsonl, click.txt, marks.jsonl, driver.log, guard.log, black and picture PNGs. The menu captures and save receipts are under .work/sliders8/runs/NAME. The x64 sampler uses QueryFullProcessImageNameW with limited query rights. It logs changes and the maximum interval. Pixel reads are independent of polling and can block longer. A poll cannot exclude windows shorter than its interval. The first observer stopped at menu, the two repeats captured exit as well. All three game exits returned 0 and verified 64.

