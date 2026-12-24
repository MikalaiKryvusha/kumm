# KOMP · Personal settings and interview voice

**Created:** 2026-12-20 15:50 +03:00 · [Quickbar test](../TC_komp_quickbar204.md) · [Hair and DLSS](2026-12-20_komp_hair041.md).

## 1. Work

Check weapon swap visibility and the requested personal DLSS Quality setting. Confirm the saved mode after restart. Check the separate interview voice fault in the same session.

## 2. Contour

REAL WORLD: installed Windows Full RU development build, desktop Play, the owner's configuration and own save choice. The game used 3840 × 2160. The setting is local to this PC.

## 3. Runs

- 2026-12-20 15:09–15:21 +03:00 · `powershell -NoProfile -File testcases/tools/komp-editor/start.ps1 -Backup backup74` then backup75. First load crashed, see [205](../../bugs/205_DONE_komp_load_1509.md). PID 31368 loaded successfully after the owner selected a save. `python -B -I -X utf8 testcases/tools/komp-editor/call.py quickvisibility read`, `quickvisibility off` via temporary probes60 and the Mainspring settings API. Captured the 1680 × 300 HUD region using ffmpeg, tagged clips before and after, checked digit visibility per recorded frame and compared frame sheets.
- 15:21–15:23 +03:00 · `node tools/test-contour-voice.mjs`, `node .kaif/hooks/kimi-permission-call.mjs --selftest`, `node .kaif/tools/contour/review.mjs --selftest`, real call through callDoor. First full check process ended unexpectedly with -1073740791. The repeat suite passed 193 checks.
- 15:45–15:49 +03:00 · Same guarded start with backup77. `call.py titleclick`, `call.py mainsettings`, physical menu selection and Apply using the input tool with game focus verified. `call.py qualityread`, `call.py quit`. Repeat with backup78 to verify saved value. No character loaded.

## 4. Checks

Hygiene: voice missing-engine and quiet cases passed without fallback audio. Verified old environment location absent and local file-based engine present.
Functional run: Quickbar initially hid on a bow-to-sword swap for 23 recorded frames at 2.000–2.467 s. After changing only bHideSheathed, the same switch kept the bar visible. The menu still hid it. The SDK saved bHideSheathed=0. [OWNER] 15:14 «да, сейчас не мигает, починил». Manual reverse check and party-wide rollout remain separate.

In the 15:45 run the saved key Altar.DLSS.Quality was 5 (Balanced in the menu), despite the initial library query returning 4. After selecting Quality and pressing Apply, the stored value became 4. On both runs DLSS enabled=1, frame generation=0, r.ScreenPercentage=66.699996948242. The last process exited normally at 15:49:18. Quickbar override remained 0. Voice: stale path, valid direct Silero render 1,102,278 bytes, exit 0. A live call through the repaired path produced a soft voice line and exit 0. Hearing is not inferred.

## 5. Found

- The public setting differs from the in-game DLSS helper enum on initial load. Use menu, stored key and actual percentage together.
- Windows fallback had been triggered by the superseded tool location in a parent process. [207](../../bugs/207_kumm_contour_voice.md).

## 6. Traces

KUMM .work/quick204/before.mp4 and after.mp4, .work/killprobe/quick_status.txt, .work/quick204/mode77c.webp, apply77.webp and contour-check2.log. [Settings migration decision B](../../interviews/interview_058_komp_quickbar.md).

## 7. Verdict

Partial. Local requested settings and voice path confirmed. The pack's one-time Quickbar migration still needs implementation and testing.
