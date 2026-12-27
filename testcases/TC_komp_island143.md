# Island reflection when blocking · 21 December 2026

[Plan](../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) · [prior capture failure](../bugs/198_komp_renderdoc_gpu_hang.md)

Stand. Full RU development, owner-released session 31640, separate 22:44 backup, new quicksave C9839383. Do not restore the superseded source. Fixed 61.99 yaw, −5.83 pitch, 85 FOV, stationary 30 seconds or longer after positioning. Record water only in foreground with a drawn iron bow. Stop on lost remote or camera change.

- [ ] Control. Block with RMB at same point. Compare uncovered visible water under the island at rest, held block and release. Require geometry and bow motion matching the owner video before interpreting a change.
- [ ] Switch r.SSR.Quality and r.Lumen.Reflections.ScreenTraces independently. Test the combination, restore, and compare different fallback candidates. Compare illumination and detail outside the silhouette to the unblocked control. Loss of the island is failure even if blocking no longer changes it.
- [ ] Separate the well step shadow. Keep camera, time and other settings stable within each pair. A global effect switch is diagnostic only. No profile writes. Measure final candidates independently without recording.

## Component audit

- [ ] Compare the Chameleon status-effect lists with the current pawn's first-person root and attached mesh tree, including a weapon actor. Check held and stowed, third person, a different item, a detached lookalike and rejected missing roots. Guard repetitions and cycles. No item-specific exemptions.
- [ ] Inspect the actual depth and capture flags. Isolate the dedicated depth pass then use capture-only visibility as a diagnostic control. Restore before changing POV or gear. Check final scene and all property readbacks. Do not keep changes on the owner profile.

## Knowledge reminder

Exercise the installed Codex and Claude PostToolUse commands with a real remote read, a repeated observation inside the philosophy cooldown, a shader inspection and a different game. A successful engine observation prompts the agent to check for new knowledge and update the appropriate notes immediately. An unrelated shell command, failed call, Stop, disabled configuration or malformed input must not emit the extra reminder. Never block, rewrite files automatically or suppress the original philosophy reminder.
