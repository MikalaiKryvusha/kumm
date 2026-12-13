# [Supreme Magicka](https://www.nexusmods.com/oblivionremastered/mods/1098)

2026-12-13 · [Plan 96](../../../OblivionRemastered/plans/96_mod_queue.md). Research only, not selected. No installation. Review English text for the RU edition, check for a matching Russian translation and reconcile with KrinikOblivionRussianLocalisation.

## [Discussion](https://www.nexusmods.com/oblivionremastered/mods/1098?tab=posts)

[AI] Public discussion review, not a complete transcript. Description covers accumulating spell-hit energy to fill empty gems. No documented individual fractional carry. Comments not retrieved.

## Original Nexus description

Nexus GraphQL mod 1098, version 0.3.4, updated 2025-07-26T14:35:52Z, retrieved 2026-12-13. External text for reference only.

    [quote]This classic mod is currently **BEING PORTED** from Oblivion but had to be re-implemented. We are fairly close now to feature parity.

    The main page lists the features that have been successfully ported. For an overview of what is still missing or in the original mod page see [url=https://www.nexusmods.com/oblivion/mods/12466]https://www.nexusmods.com/oblivion/mods/12466[/url].[/quote]

    [color=#f1c232][center][size=4][b]## General Changes[/b][/size][/center][/color]

    [color=#f1c232]### Circle Spells[/color]
    A selection of new Circle spells has been added. These touch spells (which require no specific target) affect all nearby enemies:
    [list]
    [*]Surrounded? Cast one of the elemental damage circles to blast away your foes.
    [*]Use an Expert Light Circle to both blind enemies and grant you temporary invisibility.
    [*]The Expert Restore Health Circle heals you and nearby allies.
    [*]The Expert Burning Soul Trap Circle applies soul trap while inflicting burning damage.
    [*]The Turn Undead Master Circle scares off all undead in your vicinity up
    [/list]
    [color=#f1c232]### New Pre-made Spells[/color]
    New spells have been added to shops that mimic those you can create yourself—saving you time and effort:
    [list]
    [*]**Holy Fire (Destruction):** Deals both light and fire damage, ideal for vampire hunters.
    [*]**Masterful Bound Armor (Conjuration):** Equips you with a full set of summoned armor in one go.
    [*]**Riot (Illusion):** Simultaneously casts frenzy and rally effects to create mayhem.
    [*]**Upsurge (Restoration):** Grants a high jump boost for 3 seconds.
    [*]**Zenithar’s Hammer (Restoration):** Prevents your repair hammers from ever breaking.
    [*]**Rock Skin (Restoration):** Enhances your resistance to physical and elemental attacks.
    [*]**Shield of Thorns (Mysticism):** Reflects damage back to your attackers.
    [*]**Drain Spells (Mysticism):** Sap the strength, magic, or mobility from your foes.
    [*]**Sickness (Destruction/Restoration)** Apply weakness to disease and a small damage health effect to apply a disease.
    [*]**Sanctuary (Illusion/Restoration)** Resists normal weapons.
    [*]**True Sight (Illusion)** Master level night eye.
    [*]**Superior/Legendary Dispel Other (Mysticism)** Dispel magic from other allies or enemies.
    [*]**Perfect Control (Illusion)** Command creatures or humanoids up to lvl 100.
    [*]**Stillness (Illusion)** Calm up to lvl 100.
    [*]**True Madness (Illusion)** Frenzy up to lvl 100.
    [/list]
    [color=#f1c232]### Shivering Isle Powers[/color]
    [list]
    [*]The **Manipulate Weather** power can now be cast in Tamriel; however, due to lore reasons it only triggers the Oblivion Gate thunderstorm as this is forbidden and grants a temporary fire shield.
    [*]**Sheogorath’s Protection Spell** has been extended for use in Tamriel, on near death will transport you to sheogoraths daedric shrine, and Haskill will show up and offer to return you back to original location.
    [/list]
    [color=#f1c232]### Level based spells[/color][list]
    [*]Remaster completely broke spells that affect a level as the max lvl in the remaster is now 80 and being unarmored no longer lets you affect any enemy. So Novice to Expert spells have been balanced to affect up to lvl 25 (although balanced around original magic effect costs so has variety). This is the original max lvl so covers most enemies and you can create your own spells as well that can go higher if costs allow. For all other enemies that scale forever there are master level versions of all lvl spells that affect up to level 100, you cannot create similar spells yourselves.
    [/list]
    [color=#f1c232]### Magic Sneak Attacks[/color]
    You can now cast spells when sneaking and undetected to add a bonus to the spells effectiveness.
    Casting magic is known to be noisy so the bonus is smaller than standard weapons. Its only a 25% bonus at novice sneak to the spells effect, and 75% bonus for apprentice sneak and above. Note if the target is already in combat the bonus will not apply. Additionally you must stay sneaking when the spells hit for the bonus to apply.
    This bonus will not apply if an enemy is at 100% magic resistant.
    Note the bonus improves all effects of the spell so they also last longer as well as the bonus damage, also adds a bonus to friendly spells if you can stealthily cast those on allies.
    (Optional) There is a Ue4ss plugin available that helps enable UI notifications when magic stealth attacks are successful. Without this you will not be notified when a sneak attack was successful. [center]
    [color=#ffd966][size=4][b]## Destruction[/b][/size][/color][/center][size=4][b]
    [/b][/size][color=#f1c232]### Elemental Effects[/color]
    To improve the effectiveness of standard frost and spark spells/scrolls (not custom spells) they now include additional effects for all apprentice and above level spells.[list]
    [*]Frost spells cause an additional fatigue damage.
    [*]Shock spells cause an additional magicka damage, to help against mages.
    [*]Beware these effects can affect you too from enemies.
    [*]A journeyman of destruction will cause fire, shock spells with a duration to blast enemies with low health away. Shock is the strongest, shock is the weakest.
    [*] While journeyman with frost duration spells will cause paralysis based on there fatigue amount. Less fatigue increases paralysis chance.
    [/list]
    Wizards Fury and Finger of the Mountain spells are the most powerful of these effects, cheaper than making your own, as well as having the way too high magicka costs fixed and the higher level spells actually castable without birthsigns and/or fortify effects.[list]
    [*]lvl20 finger spell will use half magicka at 100 intelligence.
    [*]lvl25 finger spell will use your entire magic pool at 100 intelligence.
    [/list][list]
    [/list][color=#f1c232]### Damage Stat Effects - Diseases and Blight[/color]
    [list]
    [*]All standard Damage stat spells have a chance to inflict a random disease on targets including yourself, making these spells a bit more worth the additional cost while also making diseases spreadable to enemies. Disease resistance will naturally affect disease chance on enemies and yourself, chance is 50% higher than natural spread.
    [*]Additionally there is a 3% chance to contract a severe form of blight disease (from morrowind). These cause a larger change to stats and cannot be removed with the standard cure disease spell. You must use the new "Cure Blight Disease" spell (Master level Restoration) or scrolls.
    [/list]
    [color=#f1c232]### Disintegrate Duration Fix[/color]
    Custom made disintegrate armor and weapon spells with a duration will now work. The additional damage over time is unaffected by spell magnitude but takes about 30 seconds to fully destroy a single items health.


    [color=#f1c232]### Poison Spells[/color]
    These journeyman and expert spells modify all subsequent spells cast at the target during the effect to be classed as a poison. This means weakness to poison/resist poison now effect the spells cast so you can bypass resistance to magic effects on enemies.
    Undead, Redguards and Argonians have strong poison resistance naturally so it is best to avoid using on those npcs as your spells may lose effectiveness instead.

    [center][color=#f1c232][size=4][b]## Conjuration[/b][/size][/color][/center][color=#f1c232]### Multi Summon[/color]
    [list]
    [*]New summons in this mod support being cast as a second summon when you have 100 Conjuration.
    [*]For standard summons see mod recommendation - [url=https://www.nexusmods.com/oblivionremastered/mods/2589]Dynamic multiple summons[/url] use the master perk allows 2 summons.
    [/list]
    [color=#f1c232]### Spell Improvements[/color]
    [list]
    [*]All summons (Yours or enemies) now have a graphical effect to make it clear these are summons and not standard enemies.
    [*]The **Bound Bow** now summons an unlimited supply of arrows for the spell’s duration. You can switch to standard arrows if needed; however, enchanted or modded arrows are not supported (they will automatically revert to the summoned arrows due to port limitations, although a console command is available to disable this effect).
    [*]Added a reanimate spell you can buy from a shady source.
    [*]Fixed the remasters reanimation effect on npcs not working, and still maintaining the visual effect.
    [*]Reanimation effects from standard sources and this mod (not custom spells) additionally work on dead creatures not just npcs.
    [*]Summon Faded Wraith is now a leveled spell and will summon a normal wraith at higher levels, summon existed but was unused in vanilla oblivion (Does not support custom spells)
    [/list]
    [color=#f1c232]### New summons[/color]
    Conjuration is the art of summoning Daedra so it makes sense various shivering isle creatures can be summoned as they all daedric creations of Sheogorath.[list]
    [*]Summon Familiar (Novice) summon - The only novice summon in the game, but this summons a daedra spirit in the shape of a wolf.
    [*]Skinned Hounds (Apprentice) summon - This summon scales with player level to level 10 and is no longer SI specific being its just an undead body with a daedra spirit.
    [*]Skalon (Journeyman) summon
    [*]Gnarl and Elytra (Expert) summons
    [*]Grummite (Master) summon - Summons a random archer, mage or standard warrior. These summons scale with the player level forever.
    [*]All summons have a chance to summon the mania or dementia version of them.
    [*]Note all new summon spells will not replace existing standard summons when cast. They can only be cast when other summons expire. They can be cast to replace themselves though.
    [/list]
    [color=#f1c232]### Longer Lasting spells[/color]
    Conjuration spells never last very long (Many at 15 seconds) so I have tweaked magic effects directly to at least last to be of use.[list]
    [*]In general all standard journeyman or higher summons and bound item spells now last 60 seconds.
    [*]Novice and apprentice spells last a minimum of 30 seconds.
    [*]Note magic effect costs also affect custom spells, but generally for journeyman or higher style spells will be in the region of 60-120 seconds and so better than stock spells.
    [*]Scrolls being one time usages last longer more towards 90s. Rufios ghost now lasts 240 seconds.
    [/list]
    [center][color=#f1c232][size=4][b]## Mysticism[/b][/size][/color][/center][color=#f1c232][size=4][b]
    [/b][/size]### Telekinesis
    [/color][color=#f1c232][color=#ffffff]Telekinesis spells (not custom spells) have been overhauled into really useful utility spells.
    [/color][list]
    [*][color=#ffffff]They can loot chests, open doors, loot dead bodies and pick up items.[/color]
    [*][color=#ffffff]You can only loot dead bodies while crouched, as the remaster has a new feature allowing you to move bodies with telekinesis.[/color]
    [*][color=#ffffff](Assassins Rush) If you cast telekinesis on an alive npc or creature you will quickly position yourself behind [/color][color=#ffffff]their back which is great for pickpocketing or sneak attacks.[/color]
    [*][color=#ffffff]Includes vanilla bug fix to make telekinesis scrolls actually work[/color]
    [/list]
    ### Siphon Pain / Absorb Damage[/color]
    New Siphon Pain spell similar to spell absorption effects has a chance to absorb damage and refill your magicka.

    [color=#f1c232]### Soul Trap[/color]
    Soul trap is a bit tedious to use. So now on every hit of the spell, a little bit of your enemies soul 5% will be saved while you have empty soul gems. Once enough soul energy has been saved this will fill a soul gem for you. This will only fill the soul gem entirely and not partly fill one with a lesser soul. As your mysticism mastery level increases you will save more soul energy allowing you to more quickly fill soul gems. Same rules apply only creatures can fill normal soul gems, while black soul gem can also use npcs.
    [color=#f1c232]
    ### Dispel[/color]
    Standard target Dispel effects and enchantments (not custom spells) now cause high damage to summons. Useful if the dispel is not powerful enough to dispel the summon spell itself from an enemy caster.

    [color=#f1c232]### Longer lasting spells[/color]
    Soul trap spells now last a bit longer to be a minimum of 30 seconds, but you may still want to recast more often to get the latent soul energy.

    [color=#f1c232]### Extrication / Emergency Teleport[/color]
    Teleportation spells were a staple in Morrowind but became less critical with fast travel. The new **Extrication** spell lets you teleport to your last known safe outdoor location:
    [list]
    [*]Quickly return to dungeon entrances or escape from combat (works both indoors and outdoors).
    [*]The spell has a casting delay during which you’re vulnerable as you are paralyzed.
    [*]It cannot be used in certain locations (e.g., jail, arena, or designated quest areas).
    [/list][color=#f1c232]
    ### Mark/Recall (Teleport) (Optional Wild Spell)[/color]
    ﻿The classic Morrowind Mark and Recall spells have been added to vendors for teleporting to custom locations. These spells include a brief casting
    delay similar to Extrication:
    [list]
    [*]Once you mark a location, it leaves a wisp at the location and remains active until you travel to the Shivering Isles (or vice versa) or are taken to jail. In such cases, you’ll need to cast ﻿a new mark. This functionality is especially useful when fast travel is disabled via mods.
    [*]Exercise caution: Remember that recalling into an area with no exit may break ﻿your game.
    [/list]
    [color=#f1c232]### Create/Enchant spell (Optional Wild Spell)[/color]
    [list]
    [*][b]Spell Weave [/b](Mysticism): Allow to create a spell outside the University and without a spell making altar.
    [*][b]Spell Forge [/b](Mysticism): Allow enchanting of items without an enchanting altar.
    [/list]
    [color=#f1c232]### Spellfire (Optional Wild Spell)[/color]
    [list]
    [*] Mystics now have the ability to defeat other mages easily with the Spellfire spells. These damage enemies whenever they cast a spell. Entire guilds of mages can wipe themselves out with ease. There is a single target spell and a very powerful area effect spell.
    [/list]
    [color=#f1c232]### Magic effect Weakness Spell Schools (Optional Plugin)
    [/color]Weakness to magic - is now under the mysticism skill which fits lore that mysticism is around modifying magic.

    [color=#f1c232]### Absorb Mysticism School (Optional Plugin)[/color]
    Mysticism typically lacks offensive spells, which makes leveling it challenging. This changes that back to just like it was in morrowind.

    [color=#f1c232]### Mystic Hands[/color]
    I recommend this mod [url=https://www.nexusmods.com/oblivionremastered/mods/4194]Punch Mage[/url] as a replacement for mystic hands spell

    [center][color=#f1c232][size=4][b]## Alteration[/b][/size][/color][/center]
    [color=#f1c232]### Force Spells[/color]
    This provides more offensive capabilities to alteration mages while still fitting the theme of supporting magic as these cannot kill people unless gravity is involved. The spells alter the air to create a force of wind to blow enemies away.
    Added an expert disorientating force on touch circle spell that knocks enemies down.
    Added a master unrelating force touch circle spell that throws enemies away.
    There is a small chance for enemies to be unaffected based on your willpower and luck skills.[color=#f1c232]

    ### Blink [/color]
    Based on similar techniques to morrowinds levitation, this simpler spell instead makes you travel a distance forwards in a small amount of time. Just look in direction you want to go and cast spell. [color=#f1c232]

    ### Spell Improvements[/color]
    [list]
    [*]Burden spells are pretty much useless for the player. Now when burden spells (not custom spells) are cast on an enemy it will root them to the spot for a few seconds while they deal with the sudden weight increase. It ranges from 1-5 seconds based on alteration skill. This provides slight offensive capability until you can use the force spells.
    [*]Feather effects now protect you against fall damage. Note that this protection is negated if burden effects are active.
    [*]Waterbreathing effects provide a small boost to swimming speed during its effect.
    [*]Elemental shield graphic effect in remastered only showed on cast, i've improved the effect so its obvious shield is active on both yourself and enemies.
    [*]Elemental shield effects including custom spells now cause small amounts of AOE damage per second in melee combat. This affects both yourself and enemies. This damage scales with your resistance to element and alteration skill, although there is a hard cap of 10 per second to avoid it being overpowered.
    [/list]
    [color=#f1c232]### Levitation[/color]
    [url=https://www.nexusmods.com/oblivionremastered/mods/3334]Levitation[/url]﻿ currently proving tricky to port, but this recommended mod is best alternative for the moment.

    [color=#f1c232]### Magic effect Weakness Spell Schools (Optional Plugin)[/color]
    Weakness to normal weapons is now under the alteration skill which fits lore you can weaken armor. Also provides more offensive capability to the school.

    [color=#f1c232][size=4][center][b]## Illusion[/b][/center][/size][/color][color=#f1c232]
    ### Spell Improvements
    [/color][list]
    [*]Invisibility effects now take a toll to maintain and will prevent magicka regen during its effect. This is to prevent abusing very low cost invisibility spells. Buy the higher cost and run away.
    [*]Re-balanced charm custom spells so that magnitude is main driver of cost. So 100 magnitude spells are now classed as master level. Standard spells are the same vanilla price, so much much cheaper but also still fairly useless compared to custom charm spells. You can still bypass speechcraft when your a master, but you can't bypass as a lowly novice anymore.
    [*]Shadow spell reduced chameleon effect but added the rare resist normal weapons effect just like morrowind.
    [*]Paralyse spells are very powerful, so now they have an additional % chance to fail on all enemies based on your illusion skill and luck. At level 1 without mods its 25% resistance, then about 0% at/over 100 skill.
    [/list][color=#f1c232]
    ### Chameleon God Mode Fix[/color][color=#ffffff]
    Chameleon is pretty broken at 100% effect as no one will interact with [/color][color=#ffffff]you in combat so the effect is now capped at 99% to disable god mode.[/color]
    [color=#f1c232][list]
    [*][color=#ffffff]As an alternative if you crouch enemies will [/color][color=#ffffff]completely lose you (similar to 100%) and will eventually end combat.[/color]
    [*][color=#ffffff]Note this only lasts for 10-15 seconds based on sneak skill.[/color]
    [*][color=#ffffff]If you uncrouch effect will be lost.[/color]
    [*][color=#ffffff]After effect has expired there is a number of seconds must pass (based on sneak) and you must be uncrouched. Then you can crouch and use the same tactic again[/color]
    [*][color=#ffffff]You will see messages when its possible to crouch or the effect has ended.[/color]
    [/list]
    ### Night Eye
    [/color]Higher level night eye spells/potions (spells with long durations) dynamically detect daylight and disable the night eye effect until your back in an area which needs it. This reduces the annoyance of the effect. Additionally you are given a"Night eye control" power to manually turn the night eye effect on and off while spell is active. Note when the location lighting changes again this will override your manual toggle.
     This does not affect/apply to lower skill night eye ,custom spells and enchantments where night eye is always maintained.
    Night eye now makes it easier to find items compared to previously and will illuminate corpses.[color=#f1c232]

    ### Magic effect Weakness Spell Schools (Optional Plugin)
    [/color]Resist normal weapons - This magic effect is now under the illusion skill like in morrowinds (sanctuary) rather than restoration, and its commonly present on ghosts which are not anywhere near the restoration spell school.
    Weakness to poison - is now under the illusion skill which fits lore that by confusing the mind or hiding the poisons presence its easier to distribute the poison for maximum effect.

    [color=#f1c232][size=4][b][center]## Restoration[/center][/b][/size][/color]
    [color=#f1c232]### Absorb Spells
    [/color][list]
    [*]Absorb spells range limit is now twice as long, especially as remaster has no visual effect to show this limitation.
    [*]Standard absorb magicka spells include a fortify magicka on the opponent, as unlike other absorb spells this ends or never starts if there is no magicka to absorb which made them useless. They are already very difficult to use as early game they cost more than what you absorb.
    [/list][color=#f1c232]
    ### Turn Undead Restoration School (Optional Plugin)[/color]
    Ever noticed that Turn Undead spells are sold by priests yet classified under Conjuration? This changes that and now provides more offensive capability to this school and also fits its theme better.
    [color=#f1c232]
    ### Magic effect Weakness Spell Schools (Optional Plugin)[/color]
    Weakness to disease is under the restoration skill as modifying the health of someone you could exploit to make them prone to disease. This provides more offensive capability which you can pair with the new disease effect from damage health.

    [b][color=#f1c232][size=4][center]## Optional Settings[/center][/size][/color][/b]
    Activate additional ESPs to enable optional changes. These settings are gamebreaking/unbalanced and are not included in the core ESP.

    [color=#f1c232]### Turn Undead Restoration School[/color]
    Ever noticed that Turn Undead spells are sold by priests yet classified under Conjuration? Enable **SM_TurnUndeadRestoration.esp** to shift Turn Undead spells to the Restoration school.

    [color=#f1c232]### Absorb Mysticism School[/color]
    Mysticism typically lacks offensive spells, which makes leveling it challenging. **SM_absorbMysticism.esp** reassigns absorb spells to the Mysticism school as in Morrowind.

    [color=#f1c232]### Weakness Spell Schools[/color]
    Leveling up destruction spells gives you alot of powerful spells, this plugin **SM_WeaknessSchools.esp** when enabled this will better distribute weakness to magic effects to different spell schools. It also makes it harder to exploit weakness to magic by just leveling destruction.

    [list]
    [/list][color=#f1c232]### Wild Enchanter[/color]
    Activating **SM_EnableWildEnchanter.esp** allows you to craft spells and enchantments for effects normally restricted (e.g., Restore Health enchantments, Invisibility, Paralyze, Damage Magicka, Spell Absorption, Stunted Magicka, Reanimate, Calm, Charm, etc.).

    [color=#f1c232]### Wild Spells[/color]
    Activating **SM_WildSpells.esp** enables buying spells that are deemed too unpredictable or gamebreaking, or didn’t fit the lore:
    [list]
    [*][b]Spell Weave [/b].
    [*][b]Spell Forge [/b].
    [*][b]Spellfire [/b]
    [*][b]Mark/Recall (Teleport)[/b]
    [/list]

    [color=#f1c232]### Console Commands
    [/color]You can type into the oblivion console using the ` key then type one of the following:
    [list]
    [*][code]obvConsole set SMQuest.disableBowEquip to 1[/code]
    ﻿ To disable auto equipping the summoned arrows in game because you do have your own special arrows[*][code]﻿obvConsole set SMQuest.bEnableWildSpells to 1[/code]
     To enable and disable wildspells in game without using the ESP. Note if esp is in use it can override this especially when first activated.[*][code]﻿obvConsole set bSMOEncumbered to 1[/code]
     To disable feather effects preventing fall damage[*][code]﻿obvConsole set SMQuest.bDebugSpells to 1[/code]
     Gives player most of the new spells and or spells with new effects. Used for debugging.[*][code]﻿obvConsole set SMQuest.bDebugItems to 1[/code]
     Gives player various items to test spell effects. Used for debugging.[*][code]﻿obvConsole set SMQuest.bDisableInvisibilityNoMana to 1[/code]
       Disables mana not regenerating under invisibility effect.[*][code]﻿obvConsole set SMQuest.bCureBlight to 1[/code]
       Cheat to cure any blight diseases immediately[*][code]obvConsole set SMQuest.bDisableNightEyeAuto to 1[/code]
     To disable automatically turning off the powerful nighteye spells during the daylight[*][code]obvConsole set SMQuest.bDisableParalysisResist to 1[/code]
     To disable the innate paralysis resistance on enemies[*][code]obvConsole set SMQuest.fMagicDamagePercent to 100[/code]
     To set a general weakness/resistance to magic effect on all enemies. Positive values are a weakness 100=100%, negative values are resistance but note at -100 enemies will be completely immune to magic[*][code]obvConsole set SMQuest.bDisableBlightDisease to 1[/code]
     Disable blight disease mechanic entirely, only normal diseases spread through damage health effects[*][code]obvConsole set SMQuest.bDisableSneakAttacks to 1[/code]
     Disable magic sneak attack mechanic[*][code]obvConsole set SMQuest.bDisableTokens to 1[/code]
     Disable item token to workaround bugs or to aid in uninstalling the mod. This will prevent a large number of spell effects from working once enabled.[*][code]obvConsole set SMQuest.bDisableSummonShader to 1[/code]
     Disable the summon shader effect on all summons[/list]

    [color=#f1c232][size=4][b][center]## Spell Locations[/center][/b][/size][/color]
    [size=4][b]List of vendors for the new spells and scrolls:[/b][/size]

    [code]
    AdrienneBerene01.AddSpell SMPoisonJourneyman
    RaminusPolusRef.AddSpell SMPoisonExpert
    RaminusPolusRef.AddSpell StandardFireDamageCircle4Expert
    RaminusPolusRef.AddSpell StandardFrostDamageCircle4Expert
    RaminusPolusRef.AddSpell StandardShockDamageCircle4Expert
    ItaRienusRef.AddSpell StandardLightCircle4Expert
    IsaRamanRef.AddSpell StandardRestoreHealthCircle4Expert
    RaminusPolusRef.AddSpell StandardSoulTrapCircle4Expert
    IsaRamanRef.AddSpell StandardTurnUndeadCircle4Expert
    BorisseanRef.AddSpell StandardBoundArmorMaster
    GasparStegineRef.AddSpell SMHolyFire
    BorisseanRef.AddSpell SMStandardFortifyJump
    ItaRienusRef.AddSpell SMRiot
    BorisseanRef.AddSpell SMStandardFortifyArmorer
    BorisseanRef.AddSpell SMStandardReflectDamage
    GasparStegineRef.AddSpell SMStandardResistDamage
    BorisseanRef.AddSpell SMStandardAbsorbDamage
    CalindilRef.AddSpell SMExtricate
    EdgarVautrineRef.AddSpell SMExtricate
    ItaRienusRef.AddSpell SMExtricate
    AdrienneBerene01.AddSpell SMDrainMobility
    AdrienneBerene01.AddSpell SMDrainWarrior
    GasparStegineRef.AddSpell SMDrainWizardry
    OrinturRef.AddSpell SMBlink
    OrinturRef.AddSpell SMForceMaster
    OrinturRef.AddSpell SMForceExpert
    RaminusPolusRef.AddSpell SMForceExpert
    MraajDaarRef.AddSpell SMReanimateMaster
    OhtesseRef.AddSpell SMWeaknessDisease
    AvrusAdasRef.AddSpell SMWeaknessDisease
    OragGraBargolRef01.AddSpell SMWeaknessDisease
    TrevaiaRef.AddSpell SMWeaknessDisease
    TumindilRef.AddSpell SMWeaknessDisease
    UravasaOthrelasRef.AddSpell SMWeaknessDisease
    IsaRamanRef.AddSpell SMCureBlight
    TumindilRef.AddSpell SMCureBlight
       ItaRienusRef.AddSpell SMStandardCalmMaster
       AurelinwaeRef.AddSpell SMStandardCalmMaster
       ItaRienusRef.AddSpell SMStandardFrenzyMaster
       AurelinwaeRef.AddSpell SMStandardFrenzyMaster
       SEMiriliUlvenRef.AddSpell SMStandardCommandMaster
    CalindilRef.addItem SMScrollCureBlight 3
        CalindilRef.AddSpell SMSummonSkHound
        AlvesUvenimRef.AddSpell SMSummonSkHound
        DrujaRef.AddSpell SMSummonSkHound
        AlbericLitteRef.AddSpell SMSummonSkHound
        TrayvondtheRedguardRef.AddSpell SMSummonSkHound
        SelenaOraniaRef.AddSpell SMSummonSkHound
        UngarionRef.AddSpell SMSummonSkHound
        ThaurronRef.AddSpell SMSummonSkHound
        SEEarilRef.AddSpell SMSummonSkHound
        SEEarilRef.AddSpell SMSummonElytra
        SEEarilRef.AddSpell SMSummonGnarl
        SEEarilRef.AddSpell SMSummonGrummite
        SEEarilRef.AddSpell SMSummonScalon
        CalindilRef.AddSpell SMSummonFamiliar
        AlvesUvenimRef.AddSpell SMSummonFamiliar
        DrujaRef.AddSpell SMSummonFamiliar
        AlbericLitteRef.AddSpell SMSummonFamiliar
        TrayvondtheRedguardRef.AddSpell SMSummonFamiliar
        SelenaOraniaRef.AddSpell SMSummonFamiliar
        UngarionRef.AddSpell SMSummonFamiliar
        ThaurronRef.AddSpell SMSummonFamiliar
        AvrusAdasRef.AddSpell SMResistNormalJourneyman
        IsaRamanRef.AddSpell SMResistNormalJourneyman
        OhtesseRef.AddSpell SMResistNormalJourneyman
        OragGraBargolRef01.AddSpell SMResistNormalJourneyman
        TrevaiaRef.AddSpell SMResistNormalJourneyman
        TumindilRef.AddSpell SMResistNormalJourneyman
        UravasaOthrelasRef.AddSpell SMResistNormalJourneyman
    GasparStegineRef.addSpell SMNightEye5Master
        RaminusPolusRef.AddSpell StandardDispelTarget4Expert
        BorisseanRef.AddSpell StandardDispelTarget5Master
    ; WILD SPELLS
    RaminusPolusRef.AddSpell SMEnchantingWild
    RaminusPolusRef.AddSpell SMSpellMakingWild
    VolanaroRef.AddSpell SMSpellfireWild
    TrayvondtheRedguardRef.AddSpell SMSpellfireWild
    AgataRef.AddSpell SMSpellfireWild
    BorisseanRef.AddSpell SMSpellfireMasterWild
    CalindilRef.AddSpell SMMark
    CalindilRef.AddSpell SMRecall
    EdgarVautrineRef.AddSpell SMMark
    EdgarVautrineRef.AddSpell SMRecall
    ItaRienusRef.AddSpell SMMark
    ItaRienusRef.AddSpell SMRecall
    AlvesUvenimRef.AddSpell SMMark
    AlvesUvenimRef.AddSpell SMRecall
    [/code]

    [color=#6aa84f][size=4][b][center]## Install[/center][/b][/size][/color]

    [color=#ffffff][size=3]Place the ESP in your Oblivion Remastered directory:
    G:\Program Files (x86)\Steam\steamapps\common\Oblivion Remastered\OblivionRemastered\Content\Dev\ObvData\Data
    (as usual) and add it to your Plugins.txt file as the last entry.

    The SM_***.esp files are optional—if you choose to load them, be sure to add these at the end of Plugins.txt.


    There is an optional [color=#ffffff][size=3]ue4ss[/size][/color] plugin to show UI notifications for stealth magic attacks similar to sargeryong's logic in [url=https://www.nexusmods.com/oblivionremastered/mods/4498]SpellSneak[/url]
    It also includes an ini for use with the [url=https://www.nexusmods.com/oblivionremastered/mods/4166]Silent Notification Framework[/url]﻿ to hide some internal messages to support custom effects. Add to "OblivionRemastered\Binaries\Win64\SkipMessages\suprememagicka.ini"[/size][/color]

    [color=#6aa84f][size=4][b][center]## Recommendations and Compatibility[/center][/b][/size][/color]

    The new spells are currently added ad hoc to vendors to minimize conflicts with other mods.

    This mod includes changes to stock spells/scrolls/magic effects which will conflict with other mods that modify such. Load this after mods in Plugins.txt to avoid losing changes. ( Wrye Bash experts already know what to do ;) )

    This mod does make some edits to summons so will conflict with other mods that also change those. Note this is just so standard summons have the summon graphic.

    Occasionally you may see "Magical Token" added to your inventory. These are harmless and related to some of the new effects, interestingly there is no way to hide these messages anymore. The hack to call Message twice in a row no longer suppresses them in the new engine.

    Originally, this mod was focused on high compatibility with other modifications. Future updates may adjust this focus depending on the progress of OBSE and whether I revert to traditional modding methods.

    I always strive to include fixes from the [url=https://www.nexusmods.com/oblivionremastered/mods/477]Unofficial Patch[/url] where appropriate, so that these improvements aren’t lost with later changes.

    [url=https://www.nexusmods.com/oblivionremastered/mods/2589]Dynamic multiple summons[/url] has solved the problem of specifying different summons per mastery level of conjuration, using unreal engine things.

    [url=https://www.nexusmods.com/oblivionremastered/mods/3334]Levitation[/url] currently proving tricky, but this recommended mod is best alternative for now.

    [url=https://www.nexusmods.com/oblivionremastered/mods/4242]Mad Spell Pack[/url] Most ue4ss style mods like this are fully compatible. This implements closest similarities to Mystic Hands and Rapidfire spells from original oblivion supreme magicka.

    Ascension is very popular but also modifies spells, so either use Descension instead or make sure Supreme Magicka loads after Ascension.

    If you want a spell sorter, its technical but look into wrye bash as its still the best way. Its not remastered compatible but you just need the run its "bashed patch -> Tweak Names" to sort magic, then copy the bashed patch to remastered. [url=https://www.nexusmods.com/oblivionremastered/mods/3288]Magical Item and Spell Sorter[/url] also works for standard spells﻿ but not for this mods added spells.

    [center][color=#6aa84f][size=4][b]## My Mods[/b][/size][/color][/center]
    [center][url=https://www.nexusmods.com/oblivionremastered/mods/3209]Drop Lit Torches
    [/url][url=https://www.nexusmods.com/oblivionremastered/mods/4727]SM Combat Hide[/url]﻿[/center]
