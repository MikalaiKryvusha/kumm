# Mod review · 28 December 2026

[Owner decisions and verbatim comments](../../../PROJECT_HISTORY.md#28-december-2026--decisions-on-the-fifteen-cards). Verified 15 current decisions against the live response and the 21 entries in the private history. Keep replies keyed by the exact card version. No deployment.

| Choice | Nexus IDs | Follow-up |
|---|---|---|
| Wanted | 4854, 2565 | Statues of Cyrodiil, review file 19374 for the applicable build. Dynamic Quiver, see below. |
| Check updates | 5804, 5805, 5886, 5799 | Verify upstream deltas, local adaptations, input and frame cost before a change. |
| Discuss | 4623, 4618, 4256, 3427, 5174, 3894, 1268 | Preserve the player choices. See the eleven-candidate analysis under .work/coord30/nexus30/review11. Explain the carried-book effect of 3894. For 1268 provide a comparable before and after pair, using real evidence. |
| Decline third-party mod | 3037, 2178 | Do not add Core Survival or The Asterisk of Wisdom. The owner wants an original lore-friendly learning-book indicator. Use the 119-book reference per Full variant, owner-qualified keys and the three false-positive pairs. |

## Dynamic Quiver

Dayng, [Nexus 2565](https://www.nexusmods.com/oblivionremastered/mods/2565), MAIN 9500, Hide Quiver 1.1.1, 1916 bytes, 10 May 2025 UTC. Metadata in .work/coord30/nexus30/active11_files.json. The author describes rendering the quiver while a bow is equipped and an optional always-hidden setting. The author warns that the inventory preview can display stale state. This is a reported limitation. The archive has not been installed or executed. Local copies and public repository searches have not yielded the actual author code. No assertion about polling or code quality.

1. Check for an authorized original archive and inspect the actual Lua and config without running them. Verify source, version and hash. If absent, keep the author's code review open and record how to supply the archive. Check the existing Krinik archery and Chameleon behavior first.
2. Check bow, sword, staff, unarmed, no arrows and last arrow, rapid swaps, hotkeys, sheathing, first and third person, inventory preview and return, death, reload and world transition. Preserve ammunition, other actors, stealth and invisibility. Refuse stale actor and widget references. Confirm cleanup and recovery after missing equipment or callbacks.
3. Measure callback count, idle and swap overhead and frame time on the same protected run with the world active. Check cost against house rule 7. Prefer a native event to polling. If the third-party version fails, evaluate an original implementation with these same cases. No integration before the actual checks.

## Separate research

[OOORF](../ooo_5928/README.md) is a separate survey of Nexus 5928 and issue 44. It has no new votes on the fifteen-card page.
