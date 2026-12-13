# [Bow Headshot UE4SS (fix 1x sneak damage WIP)](https://www.nexusmods.com/oblivionremastered/mods/2745)

[AI] 2026-12-13 · [Decisions](../../../OblivionRemastered/plans/96_mod_queue.md). Approved 13 December 13:25. Watch hit callbacks with SpellSneak, hidden attack values and Magic Skill Leveling Fixed. [Discussion](https://www.nexusmods.com/oblivionremastered/mods/2745?tab=posts). Comment coverage is partial, no complete transcript.

## Original Nexus description

Nexus API 1.2.0, retrieved 2026-12-13. External material, local reference only.

    This mod increases the damage dealt by headshots when using a bow by applying extra damage when a bow headshot is detected. The goal is to make precision shots more rewarding.

    It also includes a workaround for the common “1x sneak attack” bug when using bows. Based on testing, this issue appears to be a race condition where sneak damage is calculated before the game determines the hit location. While the notification may still display "1x", the mod reliably applies extra damage (need further testing)


    [b]main.lua config:

    [/b][code]---------------------------------------------------------------------------------------------------------------------------
    -- CONFIGURATION: Bow Damage Multipliers & Experimental Effects
    ---------------------------------------------------------------------------------------------------------------------------

    -- Base extra damage multiplier.
    -- Default is 2 because the extra damage is roughly half the normal bow damage (depending on the bow).
    -- This value serves as a baseline so that the "_1x_bug_multiplier" and the "extra_headshot_sneak_multiplier"
    -- are applied relative to your bow base damage — making damage scaling more consistent (still not perfect tho).
    -- This value is used only for both headshots and the "1x sneak bug" extra damage.
    local default_multiplier = 2

    -- Additional multiplier applied on top of `default_multiplier` during headshot sneak attacks.
    -- Only affects extra damage from sneak headshots.
    -- Does NOT affect the base 3x sneak attack multiplier.
    -- Does NOT apply during the "1x sneak bug".
    local extra_headshot_sneak_multiplier = 3

    -- Set to true to disable all headshot extra damage.
    local disable_headshot_damage = false

    -- Multiplier for extra damage applied during the "1x sneak bug" scenario.
    -- Default is 2 to mimic the correct intended damage:
    --   1x normal damage + 2x extra damage ≈ proper 3x output
    -- on my testing it deals a little bit more damage than a normal 3x attack (8 - 10 difference)
    local _1x_bug_multiplier = 2

    ---------------------------------------------------------------------------------------------------------------------------
    -- CROSSHAIR ON HEADSHOT AND 1X BUG
    ---------------------------------------------------------------------------------------------------------------------------

    -- change this to true to disable crosshair color change
    local disable_crosshair_color_change = false

    --------------------------------------------------
    --- some colors:
    local red = { R = 1.0, G = 0.0, B = 0.0 }
    local green = {R = 0.0, G = 1.0, B = 0.0}
    local blue = {R = 0.0, G = 0.0, B = 1.0}
    local yellow = {R = 1.0, G = 1.0, B = 0.0}
    local light_blue = { R = 0.2, G = 0.2, B = 1.0 }
    --------------------------------------------------

    --- color that the crosshair will change to when headshot is detected
    local headshot_color = red

    --- color that the crosshair will change to when 1x bug is detected
    local _1x_bug_color = yellow

    --- color that the crosshair will change to when leg shot is detected, only changes if experimental_slow_on_leg_shot is true
    local leg_shot_color = light_blue


    --- duration in ms that the crosshair will be the new color
    local crosshair_duration_in_ms = 250


    --- this is the vanilla crosshair.
    --- if you have a crosshair mod it could conflict
    local default_crosshair =  { X = 170.00, Y = 85.00, R = 1.00, G = 1.00, B = 1.00 }

    -- this changes the size of the crosshair.
    -- 0.5 == half the crosshair size, for me its the best, default is 1
    local crosshair_size_multiplier = 1

    ---------------------------------------------------------------------------------------------------------------------------
    -- EXPERIMENTAL FEATURES (Feedback welcome!)
    ---------------------------------------------------------------------------------------------------------------------------


    -- Enables slowing effect on leg shots.
    -- When enabled, enemies hit in the legs will move slower based on `speed_leg_shot_multiplier`.
    local experimental_slow_on_leg_shot = false

    -- Controls the amount of movement speed reduction for enemies hit in the legs.
    -- Default is 0.5 (i.e., enemies move at half speed).
    local speed_leg_shot_multiplier = 0.5

    -- min speed that the enemy will get from leg shots
    local min_speed = 0.3

    -- timer to revert the enemy speed after legshot.
    -- change to 0 to disable this, making the slow effect forever on target
    local timer_in_ms_to_revert_speed = 5000


    -- Enables staggering effect on headshot
    local experimental_stagger_on_headshot = false

    --- Chance to stagger on headshot
    --- default is 0.25 == 25%
    local chance_stagger_on_headshot = 0.25
    ---------------------------------------------------------------------------------------------------------------------------
    -- END CONFIG
    ---------------------------------------------------------------------------------------------------------------------------
    [/code]
    [b]Installation[/b]
    Install [url=https://www.nexusmods.com/oblivionremastered/mods/32]UE4SS[/url]﻿

    Download this mod and move the extracted BowHeadshotDamage folder into UE4SS's mods folder:
    [code]﻿Oblivion Remastered/OblivionRemastered/Binaries/Win64/ue4ss/Mods/[/code]


    [b]Recommended
    [/b][url=https://www.nexusmods.com/oblivionremastered/mods/4010?tab=posts&BH=0]Glory Holes of Oblivion (GHO)[/url]
    For better audio feedback, consider using [url=https://www.nexusmods.com/oblivionremastered/mods/2143]Bow Sound Redesigned[/url].
    For faster bow shoots, you could use my other mod: [url=https://www.nexusmods.com/oblivionremastered/mods/2340]Bow Release Animation Cancel (faster bow)[/url]
