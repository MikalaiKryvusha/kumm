# KOMP first Windows preview

Basis: [plan 67](../plans/67_epic65_phase1_komp_launcher_development_entry.md). Drive the compiled Windows executable with the visible controls through its local WebView2 test endpoint. The stand uses temporary synthetic trees, a Steam library map and the built preview executable as a fingerprint fixture. The app does not execute any test game.

| Case | Expected observation |
|---|---|
| Startup search | The window finds the one synthetic Steam installation through the library file. A folder with an incomplete Steam manifest is excluded. The candidate path contains spaces and Cyrillic. |
| Manual selection | The selection action identifies an invalid tree, an unknown executable, and a known build separately. Cancel preserves the current selection. |
| Install preview | The modal implements the four profile/language choices. Observe the planned file list, replacement, byte total and plugin order. Russian preview shows the default voice decision separately from the file operations. |
| Removal preview | Full to Fixed retains base and locale payloads and changes the shared plugin file. Full to Clean and Fixed to Clean restore known originals and remove pack-created paths. A missing original blocks the plan. |
| Protection | A foreign plugin is listed without an operation on it. Unknown or modified destination bytes yield a conflict. The stand root inventory and file hashes are identical before and after the cases. |
| Native visual | Capture the actual WebView2 home and modal rendered in the Windows window. Record host DPI, viewport, runtime and startup time, then inspect the selected artwork and controls. |

Run driver: `testcases/tools/komp-native-stand.cjs`. Build the KOMP preview project first. The driver creates reproducible fixtures, a case digest report and the captures in a new directory under `.work/komp-native/`.
