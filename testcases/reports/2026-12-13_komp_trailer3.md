# Test run report — Oblivion trailer 3 through Sheogorath

**Created:** 2026-12-13 +03:00 · **Run by:** Codex · **Version/build:** KOMP 0.4.0 Full RU

## 1. Work

[Cases](../TC_komp_trailer3.md), [shot notes](../../../OblivionRemastered/plans/94_trailer_3_shots.md) and [the reproducible scene manifest](../../../OblivionRemastered/plans/95_trailer_3_scenes.json). The owner accepted up to frame 1426 exclusive. Resume with the island.

## 2. Contour

Windows, native real-game capture 3840 × 2160 at 24 fps SDR for the editing pass, FSR quality, generation off, game developer remote. Rebuild from KUMM via `python -X utf8 F:/ai_sandbox/KUMM_TEMP/film3/sources/pace/cut17.py RU`. Final target 60 fps remains separate.

## 3. Runs

13 December 03:06–03:23 Minsk. The first lake shot was rejected for an actor entering the camera. The actor list at the lake showed the DLC conjurer and summoned scamps. Hide those temporarily, move the player off the path, wait for the renderer and record lakeStill4K at an observed 75+25 degrees. The lower gate take I faced the fire at too close a distance. Owner chose the later v7 take gateLowerO with 86 degree field of view, 14 to 25.5 degree pitch and delayed Dremora. Replayed in PotPlayer. The island uses the accepted Island_curve_03 path, rematched field of view 96 degrees.

## 4. Checks

Hygiene: film 1, film 2, the master and selected material retained. Later cleanup removed exactly 22 superseded outputs, 7,692,110,771 bytes. Paths recorded in F:/ai_sandbox/KUMM_TEMP/film3/sources/pace/removed-v7.csv.

Functional run: ffprobe reported H.264 3840 × 2160 × 1680 frames and AAC for 70.000 seconds. Stand restored the configuration and rolling saves. Baseline 647 objects verified. The owner's copy in D drive root was left intact. Project copy matched SHA-256 0fb2406d6978dd797ce2bbbf07a50a1d59dd787fdd2b0106e16da6cc37bbf8a8 at copy time.

## 5. Found

[Ground flicker](../../../OblivionRemastered/bugs/07_sewer_exit_ground_flicker.md) remains a separate issue. Streaming counters do not prove full mip residency.

## 6. Traces

The local cut and exact v7 close-up live under F:/ai_sandbox/KUMM_TEMP/film3/films/third. The lower shot spans 201 frames, captions end at 177, last 24 are clear of text. Black transition frames start at 1410, with 18 frames of fade-in from frame 1426 on the quiet phrase.

## 7. Verdict

Partial. Through Kvatch accepted by Nikolai. Island starts at 00:59.417 and is for the next session. No upload or publication.
