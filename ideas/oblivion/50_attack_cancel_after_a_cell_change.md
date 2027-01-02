# Idea 50 · Does a block still cancel the first swing behind a change of the world

**Created:** 2027-01-02 16:34 +03:00, coordinator 78, found by audit83 in the files of d70 · **Status:** question to the game for the next version, no player fault seen, the same script is in 0.5.0 · **Severity if it shows itself:** S2, no blocker of 0.6.0

AttackCancelling/Scripts/main.lua keeps the time of the last stagger and of the last two attacks in the module and compares them with GetTimeSeconds of the present world. Would that clock begin anew behind a door while the module lives on, the difference would be negative, and a block would cancel no swing until the clock has passed the old time by two seconds. In a model of the script, stagger at 300 s and a new clock at 5 s, the block works again at 302.1 s, .work/audit83/model70.log. Bug 300 is another fault, a swing in one world.

**To ask in the game:** read GetTimeSeconds outside and behind a loading door with the module alive, then stagger, door, swing, block.

**Repair if it is true:** the three times go back to zero when the clock runs backwards. The exception for the bow and the cooldowns in a fight stay.

**Done when:** the clock is read on both sides of a door, and the first swing behind it can be cancelled.
