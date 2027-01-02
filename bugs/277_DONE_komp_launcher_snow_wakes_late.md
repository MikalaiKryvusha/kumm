# Bug 277 — the snow of launcher 0.5.4 stands still for a moment when its window becomes active

> ✅ **DONE, launcher 0.5.4.** The section at the end says how it was verified, the status lines below are history.

> 🔴 **Open, state of 24 December 2026, 22:20.** Public since launcher 0.5.4, passes on the stand. Left is a word from Nikolai, who had seen it.

**Status:** the repair is public in launcher 0.5.4 since 23 December 18:41, he has not named it yet · 🔧 repaired in 7cd2968, 23 December 17:47, passes on [the stand](../testcases/reports/2026-12-23_launcher054_snow.md), waits for his eye: the snow wakes in `OnActivated`, on the way back from the taskbar and when the chooser closes, the next step comes after 3 ms. A covered window looks four times a second · **Severity:** S3 in weight, but his own finding on a window he likes, so before the publication of 0.5.4
**Version/build:** launcher 0.5.4, a457b63, not published · **When:** 23 December 2026 17:38 Minsk, Nikolai on the living window
**Fixing:** helper5, together with the storm, before 0.5.4 is published

[OWNER] 23 December 2026 17:37 Minsk · «включи запись экрана, показу два бага по лаунчеру» · 17:38 «баг первый - снег подписает в момент, когда окно неактивно и делают активным»

## Symptom
The launcher lies behind another window or in the taskbar. It is brought to the front: the flakes stand for up to a second, then the snow goes on. Expected: it snows from the first frame.

## Repro
Open the launcher, bring the browser over it for more than a second, click the launcher in the taskbar. Record at 60 frames a second.

## Forensics
`.work/launcher_bugs/rec1.mp4`, 21 s, 3840×2160, 30 frames a second, his own demonstration, the window comes to the front at about 2, 6, 13 and 16 s.

## Root cause
`KrinikOblivionSnow.cs`, `Tick`: when `Seen()` says no, `timer.Interval` becomes `LOOK_MS`, 1000 ms. Nothing wakes the timer when the window comes back, so the first step waits for the rest of that second. `Pause(false)` sets `nextLook = 0`, but the interval stays 1000 ms too. Read in the code, not measured yet.

## Fix plan
- [ ] `Wake()`: `nextLook = 0`, `timer.Interval = STEP_MS`, one step at once. Called from `OnActivated` of the window, from `Pause(false)` and when the chooser closes. Before this step the wind and the flakes go on from where they were, no jump.
- [ ] The other way a window gets free without being activated, the browser in front of it is closed or moved: `LOOK_MS` 1000 → 250 while unseen, twelve `WindowFromPoint` four times a second cost nothing to speak of. Measure it.
- [ ] Case on the stand: from hidden to active, the time to the first changed pixel under 50 ms, the build before has to fail.
- [ ] His second bug of the same recording: [bug 278](278_DONE_komp_launcher_buttons_flicker.md).

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 18:57 +03:00)

- What was done: The snow wakes in OnActivated, on the way back from the taskbar and when the chooser closes, the next step comes after 3 ms.
- Where: launcher 0.5.4.
- How verified: by KRINIK in launcher 0.6.0, [his answer of 2 January 2027, 18:53](../PROJECT_HISTORY.md#answers-076), and on the stand [report](../testcases/reports/2026-12-23_launcher054_snow.md)
