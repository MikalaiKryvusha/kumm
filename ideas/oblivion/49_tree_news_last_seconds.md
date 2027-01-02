# Idea 49 · The news of the tree can come three seconds after the season

**Created:** 2 January 2027, 15:50 Minsk, coordinator 77, found by audit83, round fourteen · **Status:** ticket for 0.7.0, S3, no blocker, [the rule](../../PROJECT_HISTORY.md#severity-and-blockers)

A hero who has not heard the news loads under the open sky in the last three seconds of 7 January. The window comes on 8 January and names a present that is no longer there.

**Repair:** `if not season() then return end` at the start of `news()` in mods/KrinikOblivionChristmasTree/Scripts/main.lua, and its case in tools/pack050/tree_test.lua. audit83 has tried it on a copy, one stale call becomes none, .work/audit83/ticket_tree.md.

**Done when:** the case of the clock that passes midnight between the arrival and the look is green.
