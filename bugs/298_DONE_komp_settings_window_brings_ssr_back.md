# Bug 298 — The window of the settings brings the trace of the screen back into the water by rays

> ✅ **DONE, pack 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in `feature/water-rays`, KrinikOblivionGraphics 1.1.0 build 30, run w2 passes 32 of 32. In his own game since 24 December 2026 17:15, 32 of 32 there too, [report](../testcases/reports/2026-12-24_komp_own_menu_installed.md), his eye is open
**Severity:** S2: with the water by rays on, the reflection of the finished picture lies in the water again, the trail of the bow with it, and nothing says so
**Version/build:** KrinikOblivionGraphics 1.1.0 build 13, his own 0.4.4 since 23 December 2026 14:26. No published pack has the water by rays · **When/context:** 2026-12-24 16:06 +03:00, run w1, the join of the menu with the water, seat main045h
**Goal:** Maintain. While the row says «Вкл.», all numbers of the water are those of the water by rays.
**Fixing:** done in the same session.

## Symptom

- **Expected:** `r.Lumen.Reflections.ScreenTraces 0`, `DownsampleFactor 2`, `MaxRoughnessToTraceForFoliage 0` as long as the switch is on.
- **Actual:** 1, 1 and 0.4 from the moment the window of the settings opens, until the switch, a level of quality or a new world makes the module write again.

## Repro

`bash .work/m166/run3.sh <run>`, then `python -B -X utf8 .work/m166/probe_water4.py <run folder>` behind `komp_hidden.py --join`: it puts the right numbers in, opens every window of the hero and reads them.

| What | Numbers afterwards |
|---|---|
| map, statistics | 0 · 2 · 0 |
| **settings** | **1 · 1 · 0.4** |
| the window is closed again | what stood there stays |
| `coc` to a shop and to Weye | 0 · 2 · 0 |

The inventory, the magic and the quests did not open by their own actions here. They are pages of the same window as the map.

## Root cause

When the page of the settings is made, the game writes all its saved settings into the engine once more, in native code within that frame, after `r.Color.Grading 0` and before `r.Water.WaterMesh.Enabled 0`, `probe_water3.py`. Among them stand `Altar.GraphicsOptions.ScreenSpaceReflection 1` and `Altar.GraphicsOptions.ReflectionQuality 3`, and they set the three numbers. It is the mechanism of [bug 256](256_DONE_komp_graphics_reapply.md). The module heard only a change the player makes.

## Fix

`main.lua`, `queue()`: two frames after the sliders of the page were made the module calls `water.follow()`, the same answer as to a level of quality. One call a window, the fifteen numbers of the water. With the water off it writes the numbers of the level, as before.

**Guard:** `tools/pack050/test_water_page.lua`, case `the_window_of_the_settings_opens`, red on build 29 with «answers: 0». In the game `komp_menu166.py water`, its first lines compare the page with a fresh switch.
TWINS: searched every number our modules set and the game keeps a setting for. The distance of lights is put back by the slider itself, bug 256. The other sliders are the saved settings of the game, so it writes our own numbers. None other.

## Not explained

Run w1 ended with exit 3, an access violation in the game thread while the game closed, after four probes with hooks of their own. The exit of w2 stands in the report.

## Decisions made without the owner

The water by rays stays out of 0.4.6 by his word of 15:57, so nothing of this goes into the pack.

## ✅ STATUS: DONE (2026-12-27 13:37 +03:00)

- What was done: Two frames after the page of the settings is made the module calls `water.follow()`, the numbers of the water by rays come back at once.
- Where: pack 0.5.0.
- How verified: 32 of 32 in the game and again in his own installation, [report](../testcases/reports/2026-12-24_komp_own_menu_installed.md). The published `main.lua` holds the call, the case of `test_water_page.lua` passes on it.
