# [Quickbar MSPR](https://www.nexusmods.com/oblivionremastered/mods/5803)

> **Created:** 2026-12-20 · [Quickbar visibility](../../bugs/204_DONE_komp_quickbar_weapon_switch.md)
> **Status:** Installed in Full RU. [Files](https://www.nexusmods.com/oblivionremastered/mods/5803?tab=files) checked at 14:45 Minsk on 20 December. Latest 1.0.1, file 24364, 27 November 2026. Old 1.0.0, file 24313.
> **Outbound:** None. Local archive in the private pack's `_library/_nexus_notes/5803.md`.

## Description and observations

The Galreonis team draws the eight native slots using MSPRQuickbar.dll. The DLL hash equals the author's published digest, 9f6fb85ff38b6d4dfdea974a35a563ab2d75e87d3cc10dc559d3ef885d5c0f31. The 1.0.1 setting Hide when sheathed defaults to on. With it off the bar stays up even with hands lowered. The installed README names `MSPR/config/mspr.quickbar.ini` and that file was absent on 20 December. Actual live setting not read. No change made.

## [Posts](https://www.nexusmods.com/oblivionremastered/mods/5803?tab=posts)

Retrieved 2026-12-20 14:47 +03:00 via the project browser. Coverage 0/0 visible comments, no author replies, Bugs counter 0. No upstream evidence for a fix. The visible description is archived. Collapsed spoiler content excluded.

[AI] An intermediate sheathed state while swapping may explain the blink. Compare 1→2→1 with the option on and off and with a deliberate sheathe. The permanent visibility tradeoff belongs to Nikolai. MoreQuickKeys is a different mod.

## Verdict of the audit, epic 180, 24 December 2026: keep

Version 1.0.1, sha256 9f6fb85ff38b, read without a source by `komp_dll_read.py`, seat lua046b.

- **In a frame** a few comparisons, FC70. The row itself is gone through when the wheel or the HUD asks for it, and besides **once in 150 ms, changed or not,** 11EF0. Once in two seconds it looks for its classes, EA30.
- **On the thread of the old core** it adds up the time and reads the eight keys once in 150 ms, their full names once a second, 2CC0.
- By the author one pass takes 130 to 250 us, the worst 1.94 ms right after a load. That is one frame in ten at 60 frames a second, not every frame. **Ours,** run r8a of 24 December, 40 s calm and 40 s of a fight: 25 us a frame on average, one pass 190 us, the worst 1.1 ms, [bug 287](../../bugs/287_DONE_komp_mspr_walks.md).
- If the price is seen in the worst frame, the way to repair it is the interval: the row may wait for a change, the events are there already.
- It changes no code of the game, only calls of the HUD and of the wheel through the loader.
